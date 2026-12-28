"""Standalone in-container relay. Forward Codex stdout plus cumulative session counters."""
import json
from pathlib import Path
import queue
import subprocess
import sys
import threading
import time
import re


class Usage:
    def __init__(self):
        self.path = None
        self.offset = 0
        self.last = None

    def read(self, session):
        if not re.fullmatch(r"[a-zA-Z0-9-]+", session):
            raise ValueError("Invalid session id")
        if self.path is None:
            root = Path.home() / ".codex/sessions"
            self.path = next(root.glob(f"**/*-{session}.jsonl"), None)
            if not self.path:
                return
        latest = None
        with self.path.open("rb") as f:
            f.seek(self.offset)
            for line in f:
                if not line.endswith(b"\n"):
                    break
                self.offset += len(line)
                if b'token_count' not in line:
                    continue
                event = json.loads(line)
                p = event.get("payload", {})
                if event.get("type") == "event_msg" and p.get("type") == "token_count":
                    u = (p.get("info") or {}).get("total_token_usage")
                    if u:
                        latest = dict(input=u["input_tokens"], output=u["output_tokens"],
                                      cached=u.get("cached_input_tokens", 0),
                                      reasoning=u.get("reasoning_output_tokens", 0))
        if latest and latest != self.last:
            self.last = latest
            return latest


def relay():
    proc = subprocess.Popen(sys.argv[1:], stdout=subprocess.PIPE)
    lines = queue.Queue()

    def reader():
        for line in proc.stdout:
            lines.put(line)
        lines.put(None)

    threading.Thread(target=reader, daemon=True).start()
    usage = Usage()
    session = None
    pending = None
    try:
        while True:
            try:
                line = lines.get(timeout=0.25)
            except queue.Empty:
                line = b""
            if line:
                e = json.loads(line)
                if e.get("type") == "thread.started":
                    session = e["thread_id"]
                if e.get("type") in ("item.started", "item.completed") and pending is None:
                    pending = time.monotonic()
            totals = usage.read(session) if session else None
            if totals:
                print(json.dumps(dict(type="tbb.usage", totals=totals)), flush=True)
                pending = None
            if pending is not None and usage.last is None and time.monotonic() - pending > 60:
                raise RuntimeError("No Codex token accounting available")
            if line is None:
                return proc.wait()
            if line:
                sys.stdout.buffer.write(line)
                sys.stdout.buffer.flush()
    finally:
        if proc.poll() is None:
            proc.terminate()


if __name__ == "__main__":
    sys.exit(relay())
