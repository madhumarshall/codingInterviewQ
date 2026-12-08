#!/usr/bin/env python3
"""Local browser UI for the complete Java/Python interview academy."""
from __future__ import annotations

import argparse
import json
import threading
import webbrowser
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Sequence
from urllib.parse import urlparse

from catalog import DOMAINS, groups, topics, validate_catalog
from latest_updates import check_latest_updates

TITLE = "Coding Interview Academy"

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Coding Interview Academy</title>
<style>
:root{color-scheme:dark;--bg:#08111f;--panel:#111d30;--line:#2b415f;--text:#eaf0fa;--muted:#9fb1c9;--accent:#6bb8ff;--warn:#ffc66d}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,sans-serif}
header{position:sticky;top:0;z-index:4;background:#08111ff2;border-bottom:1px solid var(--line);padding:.75rem max(1rem,4vw)}
.bar,.actions,.chips{display:flex;gap:.65rem;align-items:center;flex-wrap:wrap}.bar{justify-content:space-between}
button,input,select{font:inherit;color:var(--text);background:var(--panel);border:1px solid var(--line);border-radius:.5rem;padding:.5rem .7rem}
button{cursor:pointer}button:hover,button:focus{border-color:var(--accent)}main{max-width:1200px;margin:auto;padding:1.25rem}
.notice{color:var(--muted);margin:.1rem 0 1.2rem}.controls{display:grid;grid-template-columns:1.5fr .75fr .75fr;gap:.7rem;margin-bottom:1rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1rem}.card{background:var(--panel);border:1px solid var(--line);border-radius:.7rem;padding:1rem;cursor:pointer}
.card:hover{border-color:var(--accent)}.card h3{margin:.3rem 0}.muted{color:var(--muted)}.pill{border:1px solid var(--line);border-radius:999px;padding:.1rem .5rem;color:var(--muted);font-size:.8rem}
.detail{max-width:920px}.field{margin:1.1rem 0}.field h2,.field h3{margin:0 0 .35rem;color:var(--accent);font-size:1rem}.field p{margin:0;white-space:pre-wrap}
ol,ul{margin:.35rem 0;padding-left:1.3rem}pre{overflow:auto;white-space:pre;background:#050b14;border:1px solid var(--line);border-radius:.55rem;padding:1rem}
.code-head{display:flex;align-items:center;justify-content:space-between;gap:1rem}.hidden{display:none}.danger{border-color:#8f4751}#status{min-height:1.5rem;color:var(--muted)}
@media(max-width:720px){.controls{grid-template-columns:1fr}.bar{align-items:flex-start}.actions{width:100%}}
</style>
</head>
<body>
<header><div class="bar"><strong id="title">Coding Interview Academy</strong><div class="actions"><button id="latest">Latest Updates</button><button id="back">Back</button><button id="home">Home</button><button id="quit" class="danger">Quit server</button></div></div></header>
<main>
<p class="notice">Choose Java or Python, then a topic. Every page includes the verbal interview answer, reasoning, pitfalls, follow-ups, complexity, and copyable code. Examples are displayed only.</p>
<section id="catalog">
  <div class="controls">
    <input id="search" type="search" placeholder="Search question, group, concept, pitfall, or topic…">
    <select id="domain"><option value="">Java + Python</option><option>Java</option><option>Python</option></select>
    <select id="group"><option value="">All groups</option></select>
  </div>
  <div id="results" class="grid"></div>
</section>
<section id="detail" class="detail hidden"></section>
<div id="status" role="status"></div>
<dialog id="latest-dialog"><div class="field"><h2>Latest Updates</h2><p id="latest-summary" class="muted"></p><div id="latest-results"></div><button id="latest-close">Close</button></div></dialog>
</main>
<script>
let data={domains:[]};
const esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const norm=v=>String(v??"").toLowerCase();
const list=values=>`<ol>${(values||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ol>`;
const bullets=values=>`<ul>${(values||[]).map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`;
function hash(id){return `#topic=${encodeURIComponent(id)}`}
function allTopics(){return data.domains.flatMap(d=>d.groups.flatMap(g=>g.topics))}
function renderHome(){
  document.querySelector("#catalog").classList.remove("hidden");
  document.querySelector("#detail").classList.add("hidden");
  document.querySelector("#title").textContent="Coding Interview Academy";
  const q=norm(document.querySelector("#search").value), domain=document.querySelector("#domain").value, group=document.querySelector("#group").value;
  const shown=allTopics().filter(t=>(!domain||t.domain===domain)&&(!group||t.group===group)&&(!q||norm(JSON.stringify(t)).includes(q)));
  document.querySelector("#results").innerHTML=shown.length?shown.map(t=>`<article class="card topic" data-id="${esc(t.topic_id)}" tabindex="0"><div class="chips"><span class="pill">${esc(t.domain)}</span><span class="pill">${esc(t.group)}</span><span class="pill">${esc(t.language)}</span></div><h3>${esc(t.title)}</h3><p class="muted">${esc(t.question)}</p></article>`).join(""):"<p>No topics match this filter.</p>";
  document.querySelectorAll(".topic").forEach(el=>{const open=()=>location.hash=hash(el.dataset.id).slice(1);el.onclick=open;el.onkeydown=e=>{if(e.key==="Enter")open()}});
}
async function copy(text,button){
  try{await navigator.clipboard.writeText(text);button.textContent="Copied"}
  catch(_){const area=document.createElement("textarea");area.value=text;document.body.append(area);area.select();document.execCommand("copy");area.remove();button.textContent="Copied"}
  setTimeout(()=>button.textContent="Copy code",1200);
}
function renderTopic(topic){
  document.querySelector("#catalog").classList.add("hidden");const view=document.querySelector("#detail");view.classList.remove("hidden");
  document.querySelector("#title").textContent=`${topic.domain} / ${topic.title}`;
  view.innerHTML=`
    <button onclick="location.hash=''">← All topics</button>
    <div class="chips"><span class="pill">${esc(topic.domain)}</span><span class="pill">${esc(topic.group)}</span><span class="pill">${esc(topic.language)}</span></div>
    <h1>${esc(topic.title)}</h1><p class="muted">${esc(topic.topic_id)}</p>
    <div class="field"><h3>Interview question</h3><p>${esc(topic.question)}</p></div>
    <div class="field"><h3>How to answer verbally</h3><p>${esc(topic.verbal_answer)}</p></div>
    <div class="field"><h3>Reasoning / approach</h3>${list(topic.approach)}</div>
    <div class="field"><h3>Complexity</h3><p>${esc(topic.complexity)}</p></div>
    <div class="field"><h3>Tricky interview points</h3>${bullets(topic.pitfalls)}</div>
    <div class="field"><h3>Follow-up questions</h3>${bullets(topic.follow_ups)}</div>
    <div class="field"><div class="code-head"><h3>Copyable ${esc(topic.language)} code</h3><button id="copy">Copy code</button></div><pre><code>${esc(topic.code)}</code></pre></div>`;
  document.querySelector("#copy").onclick=e=>copy(topic.code,e.currentTarget);
}
function route(){
  const id=new URLSearchParams(location.hash.slice(1)).get("topic");
  const topic=allTopics().find(t=>t.topic_id===id);
  topic?renderTopic(topic):renderHome();
}
function updateGroups(){
  const domain=document.querySelector("#domain").value;
  const names=[...new Set(allTopics().filter(t=>!domain||t.domain===domain).map(t=>t.group))].sort();
  document.querySelector("#group").innerHTML=`<option value="">All groups</option>${names.map(n=>`<option>${esc(n)}</option>`).join("")}`;
  renderHome();
}
["search","group"].forEach(id=>document.querySelector("#"+id).addEventListener("input",renderHome));
document.querySelector("#domain").onchange=updateGroups;
document.querySelector("#home").onclick=()=>location.hash="";
document.querySelector("#back").onclick=()=>history.length>1?history.back():location.hash="";
document.querySelector("#quit").onclick=async()=>{const response=await fetch("/quit",{method:"POST"});document.querySelector("#status").textContent=response.ok?"Server stopping; close this tab.":"Could not stop server."};
document.querySelector("#latest-close").onclick=()=>document.querySelector("#latest-dialog").close();
document.querySelector("#latest").onclick=async()=>{
  const dialog=document.querySelector("#latest-dialog"), summary=document.querySelector("#latest-summary"), results=document.querySelector("#latest-results");
  summary.textContent="Checking a bounded set of official sources…";results.textContent="";dialog.showModal();
  try{
    const r=await fetch("/api/latest");const value=await r.json();
    summary.textContent=`${value.label} — checked ${value.checked_at}. No release or feature claim is inferred from a failed check.`;
    results.innerHTML=value.updates.map(item=>`<article class="field"><h3>${esc(item.title)} · ${esc(item.status)}</h3><p><strong>What changed:</strong> ${esc(item.what_changed)}</p><p><strong>Why it matters:</strong> ${esc(item.why)}</p><p><strong>Learn next:</strong> ${esc(item.learn_next)}</p><p><a href="${esc(item.url)}" target="_blank" rel="noreferrer">${esc(item.url)}</a></p></article>`).join("");
  }catch(e){summary.textContent=`Latest updates unavailable: ${e.message}`}
};
window.addEventListener("hashchange",route);
fetch("/api/catalog").then(r=>r.json()).then(value=>{data=value;updateGroups();route()}).catch(e=>document.querySelector("#status").textContent=e.message);
</script>
</body></html>"""


def catalog_payload() -> dict[str, Any]:
    validate_catalog()
    return {
        "domains": [
            {
                "name": domain,
                "groups": [
                    {
                        "name": group,
                        "topics": [asdict(item) for item in topics(domain, group)],
                    }
                    for group in groups(domain)
                ],
            }
            for domain in DOMAINS
        ]
    }


class InterviewUiHandler(BaseHTTPRequestHandler):
    server: "InterviewUiServer"

    def _send(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path in {"", "/", "/index.html"}:
            self._send(200, "text/html; charset=utf-8", PAGE.encode())
        elif path == "/api/catalog":
            self._send(
                200,
                "application/json; charset=utf-8",
                json.dumps(self.server.catalog, ensure_ascii=False).encode(),
            )
        elif path == "/api/latest":
            self._send(
                200,
                "application/json; charset=utf-8",
                json.dumps(check_latest_updates(), ensure_ascii=False).encode(),
            )
        else:
            self._send(404, "application/json; charset=utf-8", b'{"error":"not found"}')

    def do_POST(self) -> None:  # noqa: N802
        if urlparse(self.path).path != "/quit":
            self._send(404, "application/json; charset=utf-8", b'{"error":"not found"}')
            return
        self._send(200, "application/json; charset=utf-8", b'{"status":"stopping"}')
        threading.Thread(target=self.server.shutdown, daemon=True).start()

    def log_message(self, format: str, *args: object) -> None:
        return


class InterviewUiServer(ThreadingHTTPServer):
    def __init__(self, address: tuple[str, int]) -> None:
        super().__init__(address, InterviewUiHandler)
        self.catalog = catalog_payload()


def create_server(host: str = "127.0.0.1", port: int = 0) -> InterviewUiServer:
    return InterviewUiServer((host, port))


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args(argv)
    server = create_server(args.host, args.port)
    url = f"http://{server.server_address[0]}:{server.server_address[1]}/"
    print(f"{TITLE}: {url}")
    print("Use Ctrl+C or the Quit server button to stop.")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
