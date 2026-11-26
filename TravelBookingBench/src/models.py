"""
models.py — the models a run can use, chosen by name for each run.

The list is in models.json: providers (an OpenAI-compatible API address and the environment
variable that holds its key) and named models. A model is given on the command line as
  NAME             a key of "models" in models.json, e.g. claude-sonnet
  PROVIDER:MODEL   any model id of a listed provider, e.g. openrouter:some-lab/some-model
API keys come from the environment, or from TravelBookingBench/.env (lines KEY=value; the
environment wins). The key is never written to a log.

Usage:
  python src/models.py list                 the named models and providers, and which keys are set
  python src/models.py check NAME [NAME..]  one small call with a tool, to test the key, the model id
                                        and tool calling
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS_FILE = os.path.join(HERE, "models.json")
ENV_FILE = os.path.join(HERE, ".env")


def load_env(path=ENV_FILE):
    """KEY=value lines of .env into os.environ, without overwriting what is already set."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def registry(path=MODELS_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def resolve(spec, role=None, reg=None):
    """The settings of one model: name, model id, provider, base_url, api_key_env and the call options."""
    reg = reg or registry()
    if not spec and role:
        spec = (reg.get("defaults") or {}).get(role)
        if not spec:
            raise SystemExit(f"no model given for the {role} and no default in models.json (--{role} NAME)")
    providers, models = reg["providers"], reg["models"]
    if spec in models:
        entry = dict(models[spec])
        name = spec
    elif ":" in spec and spec.split(":", 1)[0] in providers:
        prov, model_id = spec.split(":", 1)
        entry, name = {"provider": prov, "model": model_id}, spec
    else:
        raise SystemExit(f"unknown model {spec!r}. Named models: {', '.join(models) or 'none'}; "
                         f"or PROVIDER:MODEL_ID with a provider among {', '.join(providers)}")
    prov = providers[entry["provider"]]
    cfg = {"name": name, "provider": entry["provider"], "base_url": prov.get("base_url"), "cli": prov.get("cli", False),
           "api_key_env": prov.get("api_key_env"), "key_optional": prov.get("key_optional", False),
           "temperature": 0.7}
    cfg.update(entry)
    return cfg


def api_key(cfg):
    load_env()
    env = cfg.get("api_key_env")
    key = os.environ.get(env) if env else None
    if not key and not cfg.get("key_optional"):
        raise SystemExit(f"{cfg['name']}: no API key. Set {env} in the environment or in {ENV_FILE}")
    return key or "none"


def make_llm(cfg, base_url=None):
    """A ChatLLM for these settings (a ClaudeCodeLLM for the claude-code provider); base_url overrides the provider's."""
    from llm import ChatLLM, ClaudeCodeLLM
    if cfg.get("cli"):
        return ClaudeCodeLLM(cfg["model"], effort=cfg.get("effort"))
    return ChatLLM(cfg["model"], api_key=api_key(cfg), base_url=base_url or cfg.get("base_url"),
                   temperature=cfg.get("temperature"), max_tokens=cfg.get("max_tokens"),
                   extra_body=cfg.get("extra_body"), params=cfg.get("params"))


PING_TOOL = [{"type": "function", "function": {
    "name": "ping", "description": "Answer the check.",
    "parameters": {"type": "object", "properties": {"word": {"type": "string"}}, "required": ["word"]}}}]


def check(spec):
    cfg = resolve(spec)
    llm = make_llm(cfg)
    llm.max_retries = 2
    r = llm.chat([{"role": "user", "content": "This is a connection test. Call the ping tool with word set to ok."}],
                 tools=PING_TOOL)
    calls = r["tool_calls"]
    ok = bool(calls) and calls[0]["name"] == "ping"
    print(f"{spec} ({cfg['provider']}: {cfg['model']}): {'tool call OK' if ok else 'NO tool call'}; "
          f"text={r['content']!r}; usage={r['usage']}")
    return ok


def main(argv):
    if not argv or argv[0] not in ("list", "check"):
        print(__doc__)
        return 1
    reg = registry()
    if argv[0] == "list":
        load_env()
        print("providers:")
        for p, v in reg["providers"].items():
            env = v.get("api_key_env")
            print(f"  {p:<11} {v.get('base_url') or '(OpenAI default)'}  key {env}: {'set' if os.environ.get(env) else 'not set'}")
        print("models:")
        for n, v in reg["models"].items():
            print(f"  {n:<15} {v['provider']}: {v['model']}" + ("  (priced)" if v.get("price") else ""))
        print("defaults:", reg.get("defaults"))
        return 0
    return 0 if all([check(s) for s in argv[1:]]) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
