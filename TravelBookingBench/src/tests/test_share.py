"""
Checks --share (share.py) on both pages that use it: the play page (human_play.py, on its task demo_001) and
the task viewer (task_viewer.py, on task_004). A request from another computer is made by connecting to this
computer's network address, which the server sees as a different computer.
- not shared: the server answers this computer only;
- shared: no key or a wrong key is refused (page, data and POST); the link with the key sets the cookie and
  sends the browser to the plain address; the cookie then opens everything; this computer needs no key;
- the viewer's checks run only for this computer;
- --tunnel: the key is asked from this computer too.
Run: python src/tests/test_share.py
"""

import http.cookiejar
import os
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import human_play as H
import share
import task_viewer as V
from knowledge_base import KnowledgeBase

ROOT = os.path.dirname(HERE)
DEMO = os.path.join(ROOT, "manual_tasks", "demo_001", "demo_001.json")
T004 = os.path.join(ROOT, "manual_tasks", "task_004", "task_004.json")
KEY = "test-key"
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what)
    fails += not cond


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def get(url, method="GET", jar=None, follow=True):
    handlers = [urllib.request.HTTPCookieProcessor(jar)] if jar is not None else []
    if not follow:
        handlers.append(NoRedirect())
    req = urllib.request.Request(url, data=b"{}" if method == "POST" else None, method=method,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(*handlers).open(req, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace"), r.headers
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace"), e.headers


def serve(handler, host):
    s = ThreadingHTTPServer((host, 0), handler)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, s.server_address[1]


ips = share.lan_addresses()
if not ips:
    print("no network address on this computer: only the checks from this computer run")
ip = ips[0] if ips else None

kb = KnowledgeBase()
servers = {
    "play": lambda g: H.make_handler(H.App(DEMO, tempfile.mkdtemp(), kb=kb), g),
    "viewer": lambda g: V.make_handler(T004, kb, V.Names(kb), V.Runner(), g),
}
data_path = {"play": "/api/state", "viewer": "/api/stamp"}
post_path = {"play": "/api/send", "viewer": "/api/run?id=no-such-check"}

for name, make in servers.items():
    # not shared: this computer only
    gate = share.Gate(None)
    s, port = serve(make(gate), gate.host)
    ok(get(f"http://127.0.0.1:{port}/")[0] == 200, f"{name}, not shared: open on this computer")
    if ip:
        try:
            get(f"http://{ip}:{port}/")
            ok(False, f"{name}, not shared: closed to the network")
        except (urllib.error.URLError, OSError):
            ok(True, f"{name}, not shared: closed to the network")
    s.shutdown()

    # shared
    gate = share.Gate(KEY)
    s, port = serve(make(gate), gate.host)
    ok(get(f"http://127.0.0.1:{port}{data_path[name]}")[0] == 200, f"{name}, shared: this computer needs no key")
    if ip:
        base = f"http://{ip}:{port}"
        ok(get(base + "/")[0] == 403, f"{name}, shared: the page is refused without the key")
        ok(get(base + data_path[name])[0] == 403, f"{name}, shared: the data is refused without the key")
        ok(get(base + post_path[name], "POST")[0] == 403, f"{name}, shared: a POST is refused without the key")
        ok(get(base + "/?key=wrong")[0] == 403, f"{name}, shared: a wrong key is refused")
        jar = http.cookiejar.CookieJar()
        code, _, hd = get(base + f"/?key={KEY}", jar=jar, follow=False)
        ok(code == 303 and hd["Location"] == "/" and "HttpOnly" in (hd["Set-Cookie"] or ""),
           f"{name}, shared: the link sets the cookie and goes to the plain address")
        code, body, _ = get(base + f"/?key={KEY}", jar=jar)
        ok(code == 200 and "<html" in body.lower(), f"{name}, shared: the link opens the page")
        ok(get(base + data_path[name], jar=jar)[0] == 200, f"{name}, shared: the cookie opens the data")
        if name == "viewer":
            code, body, _ = get(base + post_path[name], "POST", jar=jar)
            ok(code == 403 and "only on the computer" in body, "viewer, shared: another computer cannot run checks")
            code, body, _ = get(f"http://127.0.0.1:{port}{post_path[name]}", "POST")
            ok(code == 404 and "no such check" in body, "viewer, shared: this computer can (the gate lets it through)")
    s.shutdown()

    # --tunnel: the key from this computer too
    gate = share.Gate(KEY, local_free=False)
    s, port = serve(make(gate), gate.host)
    ok(get(f"http://127.0.0.1:{port}/")[0] == 403, f"{name}, --tunnel: this computer needs the key too")
    jar = http.cookiejar.CookieJar()
    ok(get(f"http://127.0.0.1:{port}/?key={KEY}", jar=jar)[0] == 200, f"{name}, --tunnel: the link opens it")
    if name == "viewer":
        ok(get(f"http://127.0.0.1:{port}{post_path[name]}", "POST", jar=jar)[0] == 403,
           "viewer, --tunnel: checks are not run through the tunnel")
    s.shutdown()

print("\nall passed" if not fails else f"\n{fails} failed")
sys.exit(1 if fails else 0)
