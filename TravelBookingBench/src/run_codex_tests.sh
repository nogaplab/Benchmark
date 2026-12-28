#!/usr/bin/env bash
# Run the two fixed subscription batches sequentially. Re-run after a host restart.
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
unset OPENAI_API_KEY CODEX_API_KEY
export PYTHONUNBUFFERED=1
export TBB_CHECKPOINT_DIR="$(cd .. && pwd)/.tbb-checkpoints"
mkdir -p "$TBB_CHECKPOINT_DIR"
exec 9>"$TBB_CHECKPOINT_DIR/serial.lock"
flock -n 9 || { echo "A subscription batch is already running."; exit 1; }
tasks=(test_tasks/*/*.json)
[[ ${#tasks[@]} == 32 ]] || { echo "Expected 32 test files"; exit 1; }
python - "${tasks[@]}" <<'PY'
import json
from pathlib import Path
import sys
sys.path.insert(0, "src")
import models
paths = [Path(p) for p in sys.argv[1:]]
assert len(set(p.stem for p in paths)) == 32
for p in paths:
    assert p.resolve().is_relative_to(Path("test_tasks").resolve())
    assert json.loads(p.read_text())["task_id"] == p.stem
for model in ("gpt-6.3-astra", "gpt-6-luna"):
    cfg = models.resolve("codex-" + model)
    assert cfg["model"] == model and cfg["harness"] == "codex-chatgpt"
    assert cfg["effort"] == "medium" and not cfg.get("api_key_env")
    assert cfg["price"] == dict(input=8, output=40, cached_input=0.4)
    assert cfg["folder"] == "codex_" + model.replace("-", "_") + "_sub"
print("Verified both subscription models and 32 distinct test files")
PY
if [[ ${1:-} == --check ]]; then exit 0; fi
[[ $# == 0 ]] || exit 2
for name in codex-gpt-6.3-astra codex-gpt-6-luna; do
    echo "$(date -Iseconds) Checking subscription before $name"
    python src/check_subscription.py
    python src/run_lineup.py --models "$name" --test-runs --max-steps 0 --max-cost 250 --quiet --full --tasks "${tasks[@]}"
    python - "$name" "${tasks[@]}" <<'PY'
import json
from pathlib import Path
import sys
sys.path.insert(0, "src")
import models
folder = Path("test_runs") / models.resolve(sys.argv[1])["folder"]
for task in sys.argv[2:]:
    p = folder / Path(task).stem
    result = json.loads((p / "result.json").read_text())
    assert result["end_reason"] != "error" and result["end_reason"] in ("finish", "max_cost")
    assert result["task_id"] == p.name == json.loads((p / "grade.json").read_text())["task_id"]
print(f"Verified 32 graded results for {sys.argv[1]}")
PY
done
