"""Bounded, dependency-free checks of official academy reference pages."""
from __future__ import annotations

import json
import os
import ssl
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ACADEMY = "coding-interview-academy"
SOURCE_METADATA = (
    {
        "id": "openjdk",
        "title": "OpenJDK",
        "url": "https://openjdk.org/",
        "why": "Java interviews increasingly test current language, runtime, and concurrency behavior.",
        "learn_next": "Compare the installed JDK with the current general-availability release notes and JEPS.",
    },
    {
        "id": "java-docs",
        "title": "Java API documentation",
        "url": "https://docs.oracle.com/en/java/javase/index.html",
        "why": "API contracts and version-specific examples prevent outdated interview answers.",
        "learn_next": "Review collections, concurrency, virtual threads, and API deprecations for the target JDK.",
    },
    {
        "id": "python-whats-new",
        "title": "Python What's New",
        "url": "https://docs.python.org/3/whatsnew/",
        "why": "Current syntax, typing, asyncio, and performance changes affect Python interview expectations.",
        "learn_next": "Read the newest What's New page, then test one new feature on the target interpreter.",
    },
    {
        "id": "spring-boot",
        "title": "Spring Boot documentation",
        "url": "https://spring.io/projects/spring-boot",
        "why": "Spring Boot upgrades can change framework baselines, configuration, and production behavior.",
        "learn_next": "Trace dependency changes through the official reference and migration notes before upgrading.",
    },
    {
        "id": "fastapi",
        "title": "FastAPI release notes",
        "url": "https://fastapi.tiangolo.com/release-notes/",
        "why": "Web-framework interviews should distinguish stable behavior from version-specific release notes.",
        "learn_next": "Review dependency, validation, OpenAPI, and lifespan changes relevant to the target application.",
    },
)
MAX_SOURCES = 5
MAX_BYTES = 128 * 1024
USER_AGENT = "LatestUpdatesAcademy/1.0 (+local learning tool)"


class _PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._capture: str | None = None
        self._buffer: list[str] = []
        self.title = ""
        self.description = ""
        self.heading = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag in {"title", "h1"}:
            self._capture = tag
            self._buffer = []
        elif tag == "meta":
            name = (attributes.get("name") or attributes.get("property") or "").lower()
            if name in {"description", "og:description"} and not self.description:
                self.description = _clean(attributes.get("content") or "")

    def handle_data(self, data: str) -> None:
        if self._capture:
            self._buffer.append(data)

    def handle_endtag(self, tag: str) -> None:
        if self._capture == tag:
            value = _clean(" ".join(self._buffer))
            if tag == "title" and value and not self.title:
                self.title = value
            elif tag == "h1" and value and not self.heading:
                self.heading = value
            self._capture = None
            self._buffer = []


def _clean(value: str, limit: int = 320) -> str:
    return " ".join(value.split())[:limit]


def _checked_at() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _cache_file(cache_path: str | Path | None = None) -> Path:
    if cache_path is not None:
        return Path(cache_path)
    override = os.environ.get("LATEST_UPDATES_CACHE")
    if override:
        return Path(override)
    base = (
        Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        if os.name == "nt"
        else Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
    )
    return base / ACADEMY / "latest-updates.json"


def _load_cache(path: Path) -> dict[str, dict[str, Any]]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and isinstance(payload.get("updates"), list):
            return {
                str(item["id"]): item
                for item in payload["updates"]
                if isinstance(item, dict) and item.get("id")
            }
    except (OSError, ValueError, TypeError):
        pass
    return {}


def _save_cache(path: Path, payload: dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    except OSError:
        pass


def _fetch(source: dict[str, str], timeout: float) -> tuple[str, str]:
    request = Request(source["url"], headers={"User-Agent": USER_AGENT})
    context = ssl.create_default_context()
    with urlopen(request, timeout=timeout, context=context) as response:
        final_url = response.geturl()
        content_type = response.headers.get_content_type()
        if content_type not in {"text/html", "application/xhtml+xml"}:
            raise ValueError(f"unexpected content type: {content_type}")
        body = response.read(MAX_BYTES + 1)
        if len(body) > MAX_BYTES:
            raise ValueError("official page exceeded the bounded response limit")
        charset = response.headers.get_content_charset() or "utf-8"
    parser = _PageParser()
    parser.feed(body.decode(charset, errors="replace"))
    title = parser.title or parser.heading or source["title"]
    detail = parser.description or f"Official page title: {title}"
    return _clean(detail, 500), final_url


def check_latest_updates(
    *,
    cache_path: str | Path | None = None,
    timeout: float = 4.0,
    offline: bool = False,
    fetcher: Callable[[dict[str, str], float], tuple[str, str]] | None = None,
) -> dict[str, Any]:
    checked_at = _checked_at()
    path = _cache_file(cache_path)
    cached = _load_cache(path)
    updates: list[dict[str, Any]] = []
    for source in SOURCE_METADATA[:MAX_SOURCES]:
        base = {
            **source,
            "checked_at": checked_at,
            "what_changed": "Not verified online; no release or feature claim is being made.",
        }
        previous = cached.get(source["id"])
        if offline:
            error = "Network check disabled."
        else:
            try:
                detail, final_url = (fetcher or _fetch)(source, timeout)
                online = {
                    **base,
                    "url": final_url,
                    "status": "online",
                    "fetched_at": checked_at,
                    "evidence": detail,
                    "what_changed": f"Official page is reachable: {detail}",
                }
                updates.append(online)
                continue
            except (
                HTTPError,
                URLError,
                TimeoutError,
                OSError,
                ValueError,
                LookupError,
                UnicodeError,
                ssl.SSLError,
            ) as exc:
                error = f"{type(exc).__name__}: {exc}"
        if previous and previous.get("fetched_at"):
            updates.append(
                {
                    **base,
                    "url": previous.get("url", source["url"]),
                    "status": "cached",
                    "fetched_at": previous["fetched_at"],
                    "evidence": previous.get("evidence", "Previously fetched official page."),
                    "what_changed": "Using the last successfully fetched official-page metadata; live changes were not rechecked.",
                    "fallback_reason": error,
                }
            )
        else:
            updates.append(
                {
                    **base,
                    "status": "local",
                    "fetched_at": None,
                    "evidence": "Local academy metadata references this official source, but does not claim a current release or feature.",
                    "fallback_reason": error,
                }
            )
    all_online = all(item["status"] == "online" for item in updates)
    result = {
        "academy": ACADEMY,
        "checked_at": checked_at,
        "status": "online" if all_online else "fallback",
        "label": "Online check" if all_online else "Fallback: cached/local metadata",
        "sources_checked": len(updates),
        "cache_file": str(path),
        "updates": updates,
    }
    _save_cache(path, result)
    return result


def format_latest_updates(result: dict[str, Any]) -> str:
    lines = [
        "",
        "LATEST UPDATES",
        f"{result['label']} — checked {result['checked_at']}",
        "These checks report official-page metadata only; verify exact target versions before use.",
    ]
    for item in result["updates"]:
        lines.extend(
            [
                "",
                f"[{item['status'].upper()}] {item['title']}",
                f"What changed: {item['what_changed']}",
                f"Why it matters: {item['why']}",
                f"Learn next: {item['learn_next']}",
                f"Source: {item['url']}",
            ]
        )
    return "\n".join(lines)
