#!/usr/bin/env python3
"""Interactive coding-interview manual for Java and Python."""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path
from typing import Any, Sequence

from catalog import DOMAINS, Topic, by_id, groups, topics, validate_catalog
from latest_updates import check_latest_updates, format_latest_updates

BACK = "__back__"
EXIT = "__exit__"


def menu(title: str, choices: list[tuple[str, Any]], *, back: bool = True) -> Any:
    print(f"\n{'=' * 92}\n{title}\n{'=' * 92}")
    for index, (label, value) in enumerate(choices, 1):
        print(f"{index}. {label}")
    if back:
        print("b. Back")
    print("0. Exit")
    while True:
        try:
            selected = input("Select: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return EXIT
        if selected == "0":
            return EXIT
        if back and selected in {"b", "back"}:
            return BACK
        if selected.isdigit() and 1 <= int(selected) <= len(choices):
            return choices[int(selected) - 1][1]
        print("Choose a number, b for Back, or 0 to exit.")


def copy_code(text: str) -> tuple[bool, str]:
    if os.name == "nt" and shutil.which("powershell.exe"):
        completed = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", "$input | Set-Clipboard"],
            input=text,
            text=True,
            capture_output=True,
            check=False,
        )
        if completed.returncode == 0:
            return True, "Windows clipboard"
    for executable, arguments in (
        (shutil.which("pbcopy"), []),
        (shutil.which("wl-copy"), []),
        (shutil.which("xclip"), ["-selection", "clipboard"]),
        (shutil.which("xsel"), ["--clipboard", "--input"]),
    ):
        if executable:
            completed = subprocess.run(
                [executable, *arguments],
                input=text,
                text=True,
                capture_output=True,
                check=False,
            )
            if completed.returncode == 0:
                return True, executable
    cache = (
        Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        if os.name == "nt"
        else Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
    )
    destination = cache / "coding-interview-manual" / "last-snippet.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return False, f"No clipboard utility; saved code to {destination}"


def wrapped(text: str) -> str:
    return "\n".join(
        textwrap.fill(line, width=94) if line.strip() else ""
        for line in text.splitlines()
    )


def print_topic(item: Topic) -> None:
    print(f"\n{'=' * 92}\n[{item.domain} / {item.group}] {item.title}")
    print(f"ID: {item.topic_id}\n{'=' * 92}")
    print("\nInterview question:\n" + wrapped(item.question))
    print("\nHow to answer verbally:\n" + wrapped(item.verbal_answer))
    print("\nReasoning / approach:")
    for number, step in enumerate(item.approach, 1):
        print(f"{number}. {step}")
    print("\nComplexity:\n" + wrapped(item.complexity))
    print("\nTricky points:")
    for point in item.pitfalls:
        print(f"- {point}")
    print("\nFollow-up questions:")
    for point in item.follow_ups:
        print(f"- {point}")
    print(f"\nCode ({item.language}):\n{item.code}")


def explanation_for_line(line: str) -> str:
    lowered = line.strip().lower()
    if not lowered:
        return "Blank line separates independent steps."
    if lowered.startswith(("//", "#")):
        return "Comment or placeholder; verify the production value before use."
    if lowered.startswith(("import ", "from ")):
        return "Load a language/library capability used by the example."
    if lowered.startswith(("class ", "def ", "static ", "public ", "record ")):
        return "Define an API/type or reusable behavior; inspect the public contract first."
    if "while " in lowered:
        return "Loop while an invariant is true; verify progress and termination."
    if "for " in lowered:
        return "Visit each element or candidate once; state the ordering/side-effect contract."
    if "if " in lowered:
        return "Handle a condition that preserves or advances the invariant."
    if ".push(" in lowered or ".append(" in lowered or ".add(" in lowered:
        return "Add state/candidate; make sure it is later removed, copied, or committed correctly."
    if ".pop(" in lowered or ".poll(" in lowered:
        return "Remove the next candidate/state and account for an empty collection."
    if "return " in lowered:
        return "Return the answer or sentinel defined by the problem contract."
    if "print(" in lowered:
        return "Show a small observation or local result."
    return "Apply the displayed data/language step; validate values and edge cases."


def walkthrough(item: Topic) -> None:
    print(f"\n=== Safe walkthrough: {item.title} ===")
    print("The runner displays and explains code; it does not execute the framework or cloud example.")
    print("\nSuggested verbal flow:")
    for number, step in enumerate(item.approach, 1):
        print(f"{number}. {step}")
    lines = item.code.splitlines()
    for number, line in enumerate(lines, 1):
        print(f"\n[{number}/{len(lines)}] {line}")
        print("Why: " + explanation_for_line(line))
        try:
            action = input("Enter=next  a=show rest  b=back: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return
        if action == "b":
            return
        if action == "a":
            for rest_index, rest_line in enumerate(lines[number:], number + 1):
                print(f"\n[{rest_index}/{len(lines)}] {rest_line}")
                print("Why: " + explanation_for_line(rest_line))
            return
    print("\nComplexity: " + item.complexity)


def show_topic(item: Topic) -> Any:
    while True:
        print_topic(item)
        try:
            action = input("\nc. Copy code  |  w. Walkthrough  |  b. Back  |  0. Exit: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return EXIT
        if action in {"", "b", "back"}:
            return BACK
        if action == "0":
            return EXIT
        if action == "c":
            copied, target = copy_code(item.code)
            print(f"Copied to {target}." if copied else target)
        elif action == "w":
            walkthrough(item)
        else:
            print("Choose c, w, b, or 0.")


def show_group(domain: str, group: str) -> Any:
    while True:
        selected = menu(
            f"{domain} / {group}",
            [(item.title, item) for item in topics(domain, group)],
        )
        if selected in {BACK, EXIT}:
            return selected
        result = show_topic(selected)
        if result == EXIT:
            return EXIT


def show_domain(domain: str) -> Any:
    while True:
        selected = menu(
            f"{domain} Interview Academy",
            [(f"{group} ({len(topics(domain, group))})", group) for group in groups(domain)],
        )
        if selected in {BACK, EXIT}:
            return selected
        result = show_group(domain, selected)
        if result == EXIT:
            return EXIT


def list_catalog() -> None:
    print(f"Coding Interview Academy: {len(DOMAINS)} domains / {sum(len(topics(d)) for d in DOMAINS)} topics")
    for domain in DOMAINS:
        print(f"\n[{domain.lower()}] {domain} ({len(topics(domain))} topics)")
        for group in groups(domain):
            print(f"\n  {group} ({len(topics(domain, group))})")
            for item in topics(domain, group):
                print(f"    {item.topic_id:<34} {item.title}")


def run_direct(args: argparse.Namespace) -> int:
    if args.latest:
        print(format_latest_updates(check_latest_updates()))
        return 0
    if args.list_only:
        list_catalog()
        return 0
    if args.topic_id:
        try:
            item = by_id(args.topic_id)
        except KeyError:
            print(f"Unknown topic: {args.topic_id}", file=sys.stderr)
            return 2
        if args.domain and args.domain != item.domain:
            print(f"Topic belongs to {item.domain}, not {args.domain}.", file=sys.stderr)
            return 2
        if args.group and args.group != item.group:
            print(f"Topic belongs to {item.group}, not {args.group}.", file=sys.stderr)
            return 2
        if args.copy:
            copied, target = copy_code(item.code)
            print(f"Copied to {target}." if copied else target)
        elif args.walkthrough:
            walkthrough(item)
        else:
            print_topic(item)
        return 0
    if args.group and not args.domain:
        print("--group requires --domain Java|Python.", file=sys.stderr)
        return 2
    if args.domain:
        if args.domain not in DOMAINS:
            print(f"Unknown domain: {args.domain}", file=sys.stderr)
            return 2
        if args.group:
            if args.group not in groups(args.domain):
                print(f"Unknown group: {args.group}", file=sys.stderr)
                return 2
            result = show_group(args.domain, args.group)
        else:
            result = show_domain(args.domain)
        return 0 if result in {BACK, EXIT} else 0
    return run_interactive()


def run_interactive() -> int:
    while True:
        selected = menu(
            "Coding Interview Academy",
            [
                ("Latest Updates — official Java and Python references", "latest"),
                *[(f"{domain} track ({len(topics(domain))} topics)", domain) for domain in DOMAINS],
            ],
            back=False,
        )
        if selected == EXIT:
            return 0
        if selected == "latest":
            print(format_latest_updates(check_latest_updates()))
            continue
        if show_domain(selected) == EXIT:
            return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", dest="list_only", action="store_true")
    parser.add_argument("--domain", choices=DOMAINS)
    parser.add_argument("--group")
    parser.add_argument("--topic", dest="topic_id")
    parser.add_argument("--copy", action="store_true")
    parser.add_argument("--walkthrough", action="store_true")
    parser.add_argument("--latest", action="store_true", help="Check bounded official release and documentation sources.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    try:
        validate_catalog()
    except Exception as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        return 2
    args = build_parser().parse_args(argv)
    if args.copy and not args.topic_id:
        print("--copy requires --topic.", file=sys.stderr)
        return 2
    if args.walkthrough and not args.topic_id:
        print("--walkthrough requires --topic.", file=sys.stderr)
        return 2
    if args.copy and args.walkthrough:
        print("Choose only one of --copy or --walkthrough.", file=sys.stderr)
        return 2
    return run_direct(args)


if __name__ == "__main__":
    raise SystemExit(main())
