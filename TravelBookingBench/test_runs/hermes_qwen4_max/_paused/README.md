# Paused runs

Runs that wait for credits, kept here in case the cloud container is lost. Not results. `k10101_3` paused at step 138 on 2027-01-02.

To go on: unpack the files into `FOLDER/k10101_3/` (`saved_run.jsonl` is the one that matters) and run `run_batch.py --resume FOLDER` with the task, `--agent hermes-qwen4-max --max-steps 1000000 --max-cost 250 --full`. Remove the copy here when the run is finished.
