"""
share.py — opening a local page (human_play.py, task_viewer.py) to other computers with a link.

With --share, a server listens on the network instead of this computer only, and every request from another
computer must carry an access key: once in the link it prints (http://<address>:<port>/?key=...), after which
a cookie holds it and the address bar shows the plain page. Requests from this computer need no key.

The link works on the local network (same Wi-Fi or LAN). For computers elsewhere, run a tunnel to the port
(e.g. `cloudflared tunnel --url http://127.0.0.1:8766`) and give the tunnel's address with ?key=... added.
A tunnel forwards the requests from this computer, so the key is then the only guard: pass --tunnel to make
the server ask for the key from every request, this computer's included.
"""

import hmac
import secrets
import socket
from http.cookies import SimpleCookie
from urllib.parse import parse_qs, urlparse

LOCAL = ("127.0.0.1", "::1")
COOKIE = "share_key"

REFUSED = ("<!doctype html><meta charset=utf-8><title>No access</title><body style='font:16px sans-serif;margin:60px'>"
           "<h2>This page needs its access key</h2><p>Open the full link you were given (it ends with "
           "<code>?key=...</code>).</p>")


def add_arguments(ap):
    ap.add_argument("--share", action="store_true",
                    help="also open the page to other computers, with a link that carries an access key")
    ap.add_argument("--key", help="with --share: the access key (default: a new random one each start)")
    ap.add_argument("--tunnel", action="store_true",
                    help="with --share: ask for the key from this computer too (for a tunnel, which connects from here)")


def lan_addresses():
    """This computer's addresses on the local network, the likeliest first. Connecting a UDP socket sends
    nothing; it only asks the system which address it would use."""
    found = []
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            found.append(s.getsockname()[0])
    except OSError:
        pass
    try:
        found += socket.gethostbyname_ex(socket.gethostname())[2]
    except OSError:
        pass
    return [a for i, a in enumerate(found) if a not in found[:i] and not a.startswith("127.")]


class Gate:
    """The access rule of one server. Gate(None) lets everything through (not shared)."""

    def __init__(self, key=None, local_free=True):
        self.key = key
        self.local_free = local_free

    @classmethod
    def from_args(cls, a):
        if not a.share:
            return cls(None)
        return cls(a.key or secrets.token_urlsafe(9), local_free=not a.tunnel)

    @property
    def host(self):
        return "0.0.0.0" if self.key else "127.0.0.1"

    def is_local(self, handler):
        return handler.client_address[0] in LOCAL and self.local_free

    def allowed(self, handler):
        if self.key is None or self.is_local(handler):
            return True
        given = parse_qs(urlparse(handler.path).query).get("key", [""])[0]
        jar = SimpleCookie(handler.headers.get("Cookie") or "")
        held = jar[COOKIE].value if COOKIE in jar else ""
        return hmac.compare_digest(given, self.key) or hmac.compare_digest(held, self.key)

    def owner(self, handler):
        """Whether the request may do what only the person running the server may (e.g. run scripts):
        not shared, or from this computer (and not through a tunnel)."""
        return self.key is None or self.is_local(handler)

    def gate_get(self, handler):
        """Call first in do_GET. Answers the request itself and returns True when it was refused, or when the
        link carried the key (it is kept in a cookie, and the browser is sent to the plain address)."""
        if not self.allowed(handler):
            body = REFUSED.encode("utf-8")
            handler.send_response(403)
            handler.send_header("Content-Type", "text/html; charset=utf-8")
            handler.send_header("Content-Length", str(len(body)))
            handler.end_headers()
            handler.wfile.write(body)
            return True
        u = urlparse(handler.path)
        if self.key is not None and "key" in parse_qs(u.query):
            handler.send_response(303)
            handler.send_header("Set-Cookie", f"{COOKIE}={self.key}; Path=/; HttpOnly; SameSite=Lax; Max-Age=2592000")
            handler.send_header("Location", u.path or "/")
            handler.send_header("Content-Length", "0")
            handler.end_headers()
            return True
        return False

    def print_links(self, port, what="the page"):
        if self.key is None:
            return
        addrs = lan_addresses()
        if addrs:
            print(f"To open {what} from another computer on the same network, share:", flush=True)
            for ip in addrs:
                print(f"    http://{ip}:{port}/?key={self.key}", flush=True)
        else:
            print(f"Could not find this computer's network address; share http://<its IP>:{port}/?key={self.key}", flush=True)
        print(f"From outside the network: run a tunnel to port {port} (see src/share.py) and add ?key={self.key} "
              "to its address. If another computer can't connect, allow Python through Windows Firewall on "
              "private networks.", flush=True)
