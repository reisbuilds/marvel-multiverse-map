#!/usr/bin/env python3
"""Serves the map for the design gate: python3 design/serve.py [port]
/?state=NAME opens the page in one state, by clicking what a visitor would click."""
import http.server, sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs

ROOT = Path(__file__).resolve().parent.parent
CLICK = "document.getElementById('%s').click();"
# Rides crossing 0 (Tobey Maguire's, to No Way Home) from the folded map, by the button a keyboard would use
RIDE = "document.querySelector('.fcx[data-r=\"%d\"]').click();document.activeElement.blur();"
STATES = {
    "home": "",
    "stop": "location.hash = 'loki';",
    "universe": "document.querySelector('#tags button').click();",
    "heroes": CLICK % "track",
    "tracking": CLICK % "track" + "document.querySelector('#res [data-trk]').click();",
    "seen": CLICK % "seen",
    "guide": CLICK % "help",
    "search": CLICK % "find" + "q.value = 'spider'; q.dispatchEvent(new Event('input'));",
    "nomatch": CLICK % "find" + "q.value = 'batman'; q.dispatchEvent(new Event('input'));",
    "everything": CLICK % "fit",
    "full": CLICK % "swap",
    "full-stop": CLICK % "swap" + "location.hash = 'spider-man-no-way-home';",
    # Lists a line's folded titles: a fold on desktop, the line's own tag on a phone
    "fold-open": "(document.querySelector('[data-fo=m-4]') || document.querySelector('.fch[data-id=m]')).click();",
    "yard": CLICK % "yard",
    "ride": RIDE % 0,
    "ride-full": RIDE % 0 + CLICK % "swap",
    "ride-end": RIDE % 15,
}

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def log_message(self, *a): pass
    def do_GET(self):
        url = urlparse(self.path); q = parse_qs(url.query)
        if url.path != "/" or "state" not in q: return super().do_GET()
        state, theme = q["state"][0], q.get("theme", ["light"])[0]
        if state not in STATES or theme not in ("light", "dark"): return self.send_error(404)
        html = (ROOT / "index.html").read_text()
        head = f"<script>document.documentElement.dataset.theme='{theme}';localStorage.clear()</script>"
        tail = f"<script>addEventListener('load', () => setTimeout(() => {{ {STATES[state]} }}, 50))</script>"
        body = html.replace("<style>", head + "<style>", 1).replace("</body>", tail + "</body>", 1).encode()
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 5220), Handler).serve_forever()
