"""
mcp_http.py — the benchmark's tools as an MCP server over HTTP, for agents that run in a harness
(Claude Code, Codex, Gemini CLI; harness_agent.py, user 2026-12-03).

A small server of the MCP "streamable HTTP" transport, standard library only. It answers only what a
harness needs: initialize, ping, tools/list and tools/call, each as one JSON reply (no event stream);
notifications get 202. Every request must carry the access key (Authorization: Bearer KEY), since the
server listens on the network when the harness runs in a container.

The server knows nothing of the benchmark: it lists the tools it is given (OpenAI-format definitions, as
tools_for() makes them) and passes every call to handler(name, arguments, meta), which returns
(text, is_error). Several calls can be waiting at once (one thread per request); the handler decides
their order.
"""

import hmac
import json
import threading
import os
import socketserver
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SERVER_NAME = "tbb"
SUPPORTED_VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")


def mcp_tools(tools):
    """OpenAI-format tool definitions -> MCP ones."""
    return [{"name": t["function"]["name"], "description": t["function"].get("description", ""),
             "inputSchema": t["function"].get("parameters") or {"type": "object", "properties": {}}}
            for t in tools]


class _Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        import sys
        if not isinstance(sys.exc_info()[1], (ConnectionError, TimeoutError)):    # a client that went away: not news
            super().handle_error(request, client_address)


class ToolServer:
    def __init__(self, tools, handler, key, host="127.0.0.1", port=0, path="/mcp"):
        self.tools, self.handler, self.key, self.path = mcp_tools(tools), handler, key, path
        self.requests = []          # (method, name or None), for checks
        server = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *a):          # quiet
                pass

            def _send(self, code, body=None, headers=None):
                data = json.dumps(body).encode("utf-8") if body is not None else b""
                self.send_response(code)
                if body is not None:
                    self.send_header("Content-Type", "application/json")
                for k, v in (headers or {}).items():
                    self.send_header(k, v)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def _allowed(self):
                given = (self.headers.get("Authorization") or "").removeprefix("Bearer ").strip()
                return self.path.split("?")[0] == server.path and hmac.compare_digest(given, server.key)

            def do_GET(self):                   # no server-to-client event stream
                self._send(405 if self._allowed() else 401)

            def do_DELETE(self):
                self._send(405 if self._allowed() else 401)

            def do_POST(self):
                if not self._allowed():
                    self.rfile.read(int(self.headers.get("Content-Length") or 0))
                    return self._send(401)
                try:
                    msg = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"null")
                except json.JSONDecodeError:
                    return self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}})
                if isinstance(msg, list):       # a batch (2025-03-26)
                    replies = [r for r in (server.answer(m) for m in msg) if r is not None]
                    return self._send(200, replies) if replies else self._send(202)
                reply = server.answer(msg)
                if reply is None:
                    return self._send(202)
                headers = {"Mcp-Session-Id": "tbb"} if msg.get("method") == "initialize" else None
                self._send(200, reply, headers)

        self.socket_dir = None
        if host == "unix":
            # Only the socket is mounted in the gate. Its host parent stays private (0700).
            self.socket_dir = tempfile.TemporaryDirectory()
            self.port = os.path.join(self.socket_dir.name, "mcp.sock")
            self.httpd = socketserver.ThreadingUnixStreamServer(self.port, Handler)
            os.chmod(self.port, 0o666)  # the rootless gate runs under a different uid
        else:
            self.httpd = _Server((host, port), Handler)
            self.port = self.httpd.server_address[1]
        self.httpd.daemon_threads = True
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def start(self):
        self.thread.start()
        return self

    def stop(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        if self.socket_dir:
            self.socket_dir.cleanup()

    def answer(self, msg):
        """The JSON-RPC reply to one message, or None for a notification."""
        if not isinstance(msg, dict) or "method" not in msg:
            return None                         # a reply from the client: nothing was asked of it
        method, rid, params = msg["method"], msg.get("id"), msg.get("params") or {}
        if rid is None:
            return None
        ok = lambda result: {"jsonrpc": "2.0", "id": rid, "result": result}
        if method == "initialize":
            asked = params.get("protocolVersion")
            self.requests.append((method, None))
            return ok({"protocolVersion": asked if asked in SUPPORTED_VERSIONS else SUPPORTED_VERSIONS[1],
                       "capabilities": {"tools": {"listChanged": False}},
                       "serverInfo": {"name": SERVER_NAME, "version": "1.0"}})
        if method == "ping":
            return ok({})
        if method == "tools/list":
            self.requests.append((method, None))
            return ok({"tools": self.tools})
        if method == "tools/call":
            name = params.get("name")
            self.requests.append((method, name))
            try:
                text, is_error = self.handler(name, params.get("arguments") or {}, params.get("_meta") or {})
            except Exception as e:              # the episode's error is logged by the runner; the harness gets a short one
                text, is_error = f"Tool error: {type(e).__name__}", True
            return ok({"content": [{"type": "text", "text": text}], "isError": bool(is_error)})
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"unknown method {method}"}}
