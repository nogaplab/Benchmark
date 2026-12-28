"""Check the dedicated subscription with Codex metadata requests only. No turns or tasks."""
import json
import secrets
import subprocess

import harness_agent as ha
import models
from mcp_http import ToolServer


def request(proc, number, method, params):
    msg = {"id": number, "method": method, "params": params}
    proc.stdin.write(json.dumps(msg) + "\n")
    proc.stdin.flush()
    for line in proc.stdout:
        response = json.loads(line)
        if response.get("id") == number:
            if "error" in response:
                raise SystemExit(f"{method} failed, code {response['error']['code']}")
            return response["result"]
    raise SystemExit(f"Codex stopped during {method}")


def check():
    pair = [models.resolve(n) for n in models.expand(["codex-astra-luna"])]
    h = ha.ChatGPTCodex(pair[0])
    key = secrets.token_urlsafe(24)
    server = ToolServer([], lambda *_: ("disabled", True), key, host=ha._tool_host(h)).start()
    box = ha.DockerSandbox(h, server.port)
    try:
        files = h.files(box.mcp_url, key, "Subscription metadata check")
        box.start()
        for path, data in files.items():
            box.write(path, data)
        h.prepare_login(box.box)
        with subprocess.Popen(box.exec_args(["timeout", "75", "codex", "app-server"]),
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, text=True) as proc:
            request(proc, 1, "initialize", {"clientInfo": {"name": "subscription_check", "version": "1.0"}})
            proc.stdin.write('{"method":"initialized"}\n')
            account = request(proc, 2, "account/read", {})["account"]
            if not account or account["type"] != "chatgpt":
                raise SystemExit("ChatGPT login required")
            print("ChatGPT subscription confirmed by Codex")
            catalog = {}
            cursor = None
            for page in range(10):
                result = request(proc, 3+page, "model/list", {"cursor": cursor, "limit": 100})
                catalog.update({entry["model"]: entry for entry in result["data"]})
                cursor = result.get("nextCursor")
                if not cursor:
                    break
            valid = True
            for cfg in pair:
                entry = catalog.get(cfg["model"])
                if not entry:
                    print(cfg["model"], "absent from Codex model list")
                    valid = False
                    continue
                levels = [item["reasoningEffort"] for item in entry["supportedReasoningEfforts"]]
                print(cfg["model"], entry["displayName"], "default", entry["defaultReasoningEffort"], "options", levels)
                valid &= not cfg.get("effort") or cfg["effort"] in levels
            limits = request(proc, 20, "account/rateLimits/read", {})["rateLimits"]
            for name in ("primary", "secondary"):
                if limits.get(name):
                    print(name, limits[name]["usedPercent"], "percent used")
            if not valid:
                raise SystemExit("Model or reasoning effort unavailable. No fallback selected.")
    finally:
        box.stop()
        server.stop()


if __name__ == "__main__":
    check()
