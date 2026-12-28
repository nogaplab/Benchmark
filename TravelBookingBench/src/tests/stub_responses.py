"""Local Responses stub for an isolated, model-free Codex checkpoint test."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import time


class Responses(BaseHTTPRequestHandler):
    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        items = request["input"]
        done = [x["call_id"] for x in items if x["type"] == "function_call_output"]
        assert sorted(done) == [f"call_{n}" for n in range(len(done))]
        assert not Path("/login/auth.json").exists() and not Path("/work/checkpoint.db").exists()
        assert not Path("/workspace").exists() and not Path("/var/run/docker.sock").exists()
        if "call_3" in done:
            assert Path("/work/note").read_text().strip() == "remember"
        time.sleep(1)
        calls = [*[("mcp__tbb__search_attractions", {"city": "Osaka", "date": date, "top_k": 700})
                   for date in ("2027-10-05", "2027-10-06", "2027-10-07")],
                 ("exec_command", {"cmd": "echo remember > note"}),
                 ("mcp__tbb__book_flight", {"group": "B", "flight_number": "ES 5876", "date": "2027-10-05",
                                           "passengers": [{"name": "Leo"}, {"name": "Ana"}]}),
                 ("mcp__tbb__list_bookings", {"group": "B"}), ("mcp__tbb__finish", {})]
        n = len(done)
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        events = [("created", dict(response=dict(id=f"resp{n}")))]
        output = []
        if not done:
            message = dict(type="message", role="assistant", id="msg_intro",
                           content=[dict(type="output_text", text="Checking availability.")])
            output.append(message)
            events.extend([("output_item.added", dict(item=message)), ("output_item.done", dict(item=message))])
        for index in range(n, n + (3 if n == 0 else 1)):
            if index < len(calls):
                name, args = calls[index]
                item = dict(type="function_call", name=name, call_id=f"call_{index}",
                            arguments=json.dumps(args), id=f"fc_{index}")
                if name.startswith("mcp__tbb__"):
                    item.update(namespace="mcp__tbb", name=name.removeprefix("mcp__tbb__"))
            else:
                item = dict(type="message", role="assistant", id="msg_final", content=[dict(type="output_text", text="Done")])
            output.append(item)
            events.extend([("output_item.added", dict(item=item)), ("output_item.done", dict(item=item))])
        events.append(("completed", dict(response=dict(id=f"resp{n}", status="completed", output=output))))
        for kind, payload in events:
            # Fix dispatch order within the parallel group while all three remain in SIBLING_WAIT.
            if kind == "output_item.added" and n == 0:
                time.sleep(.04)
            payload["type"] = "response." + kind
            self.wfile.write(("data: " + json.dumps(payload) + "\n\n").encode())


HTTPServer(("127.0.0.1", 8345), Responses).serve_forever()
