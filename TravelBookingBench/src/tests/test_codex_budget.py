"""Offline budget checks using the production relay and a synthetic Codex session."""
import sys
import json
from pathlib import Path
import tempfile
import os
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import harness_agent as ha
from episode_log import EpisodeLogger
from knowledge_base import KnowledgeBase
import models

fake = """
from pathlib import Path
import json,sys,time
sys.stdin.read()
p = Path.home()/'.codex/sessions'
p.mkdir(parents=True)
print(json.dumps(dict(type='thread.started',thread_id='fake')),flush=True)
for total in (1_000_000,1_000_000,31_250_000):
    u=dict(input_tokens=total+1_000_000, cached_input_tokens=1_000_000,output_tokens=10000)
    with (p/'rollout-fake.jsonl').open('a') as f:
        print(json.dumps(dict(type='event_msg',payload=dict(type='token_count',info=dict(total_token_usage=u)))),file=f)
    time.sleep(.4)
time.sleep(5)
raise RuntimeError("Budget failed to stop CLI")
"""

class Box:
    def exec_args(self, args):
        return args[:4]+[sys.executable, "-c", fake]

if __name__ == "__main__":
    cfg=models.resolve("codex-gpt-6.3-astra")
    task=json.loads((Path(ha.HERE).parent/"manual_tasks/demo_001/demo_001.json").read_text())
    log=EpisodeLogger()
    r=ha.HarnessRun(task,cfg,KnowledgeBase(),log,cfg["price"],False,False,lambda _:0)
    r.max_steps=None
    r.max_cost=250
    r.live_budget=True
    with r.cond:
        for i in range(85):
            r._step([],None,None,str(i),[],[])
        assert r.steps==85 and not r.stopping
        totals=dict(input=2000000,cached=1000000,output=10000,reasoning=0)
        r._usage(totals)
        r._settle(dict(is_error=True))
        r._usage(totals)
        assert log.meter.cost()==8.8
    with tempfile.TemporaryDirectory() as home:
        os.environ["HOME"]=home
        r._one_run("demo","fake","", "",Box(),None)
        assert r.reason=="max_cost" and log.meter.cost()==250.8 and r.steps==85
    print("PASS 85 steps, repeated usage on resume, cache pricing and live cost cutoff")
