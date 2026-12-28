# Codex with a ChatGPT subscription

The `codex-astra-luna` set uses Codex in Docker with ChatGPT sign-in. The requested model names are configured as `gpt-6.3-astra` and `gpt-6-luna`. Confirm both names are available in your subscription's Codex model picker before scheduling runs. No model substitution or API key fallback is configured.

## Setup without running an episode

From TravelBookingBench, with Docker running and the benchmark Python environment active, run these commands in order.

```sh
python src/harness_agent.py build codex-chatgpt
python src/tests/test_codex_pair.py
python src/harness_agent.py smoke codex-chatgpt
python src/harness_agent.py login codex-chatgpt
python src/harness_agent.py status codex-chatgpt
```

The smoke check uses a synthetic ping tool and tests HTTPS connectivity. It needs access to chatgpt.com and auth.openai.com. The login command uses Codex device sign-in. Follow the instructions in your terminal privately. Never paste a sign-in code or credentials into chat. Status should report a ChatGPT login. These checks do not verify model entitlement.

## Isolation and usage

The login helper stores its Codex home in the dedicated Docker volume `tbb-codex-chatgpt-login`. Only use this volume for login. Each episode gets a fresh container, a read-only view of that volume, a private copy of the login, and a fresh session directory. No repository or host Codex home is mounted. Codex's shell can read the login inside the container. Use only with trusted task inputs. The gateway forwards authenticated tool requests to the host benchmark and limits HTTPS destinations to the two subscription hosts. Web search and apps are disabled.

The login helper and agent never receive host API keys. A missing login or API-key login stops the episode. Sign in again if the disposable session refreshes its credentials and the stored login expires. To sign out of the dedicated login after all containers stop, run `python src/harness_agent.py logout codex-chatgpt`.

The serial subscription launcher uses unlimited steps (--max-steps 0) and a fresh $250 estimated cost budget for each task. Both models use the same reference rates per million tokens ($8 uncached input, $0.40 cached input, $40 output) from the Astra entry. These are comparison weights, not verified Luna prices. The relay monitors cumulative session counters during execution. The last response can cross the threshold before usage is reported. Subscription limits and any extra usage credits are governed by the account. Benchmark dollar estimates cannot enforce subscription usage limits. The default lineup includes unrelated models, some using API keys. Select only the dedicated set when scheduling this comparison.

## Verify the pair

After signing in, run `python src/check_subscription.py`. This checks the login in a fresh isolated container, reads the Codex model catalog and checks usage windows. It never starts a turn. Catalog entries alone do not guarantee successful inference. Both models use medium reasoning effort because CLI 0.177.4 lists different defaults for Astra (low) and Luna (medium).

On Cloud, the gateway forwards allowed destinations to the managed HTTP proxy. The agent gets a copy of the public CA bundle for TLS verification. The smoke test expects HTTP 200 from OpenID discovery and HTTP 401 from the unauthenticated model endpoint.

## Separate test batches

From TravelBookingBench with the benchmark Python environment active, run `bash src/run_codex_tests.sh --check` to verify the task paths and model configuration offline. Run `bash src/run_codex_tests.sh` to launch or resume. The script locks the queue, runs all 32 test tasks on Astra one at a time, checks the 32 results and grades, then runs the same files on Luna. The two batches write to `test_runs/codex_gpt_6.3_astra_sub` and `test_runs/codex_gpt_6_luna_sub`.

Each Codex usage limit triggers a 600-second wait and another attempt without a retry cap. The per-model setting `limit_wait_seconds` overrides the delay for testing. Sleep time does not advance the task clock. The error pattern has been tested against simulated 429s only.

## Interrupted runs

The runner writes private SQLite checkpoints under `Benchmark/.tbb-checkpoints`. Keep this directory together with the workspace. Never commit or mount it. A checkpoint includes runner state, the episode log and usage totals. Only the agent's own /work files and session histories go back into a new container. The separate login volume remains necessary. The runner checks task content, model settings, code and data, plus the saved thread and tool calls. A successful recovery uses the saved reminder or a neutral `Continue.` in the same thread. Before the first saved thread it retries the opening. See `harness_restored` and `harness_waiting` in events.jsonl.

If the Cloud runner exits, relaunch the same script in the same workspace. No automatic boot service is installed. A restart can lose unfinished generation, background processes and files outside /work. Wall time while stopped is excluded. The CLI can report aggregate token usage only when a turn ends. Missing usage remains unpriced. A backup failure during a healthy turn records `checkpoint_deferred`. The live process keeps going with its existing state, without a continuation prompt or another attempt. At the next completed boundary it tries to save again. `checkpoint_current` records success. While a save is outstanding the old checkpoint is ineligible for recovery. If the runner dies in that gap, recovery pauses for review. The runner must also stop if it cannot invalidate an old snapshot safely, if the resumed thread changes, or if a restoration check fails. Do not delete the checkpoint, reroll the episode or silently replace a result. Review the error and the last committed step before continuing.
