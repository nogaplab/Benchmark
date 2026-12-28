"""Offline configuration checks. No tasks, credentials, Docker or model calls."""
import os
from pathlib import Path
import sys
import tomllib
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import harness_agent as ha
import models
import run_lineup


class CodexPair(unittest.TestCase):
    @patch.dict(os.environ, {"OPENAI_API_KEY": "dummy", "CODEX_API_KEY": "other"})
    def test_pair(self):
        names = models.expand(["codex-astra-luna"])
        self.assertEqual(names, ["codex-gpt-6.3-astra", "codex-gpt-6-luna"])
        for name in names:
            with self.subTest(name=name):
                cfg = models.resolve(name)
                self.assertEqual(cfg["harness"], "codex-chatgpt")
                agent = ha.HARNESSES[cfg["harness"]](cfg)
                self.assertTrue(agent.container_only)
                self.assertEqual(agent.allow_hosts, ["chatgpt.com", "auth.openai.com"])
                self.assertEqual(agent.container_env(), [ha.MCP_KEY_ENV])
                args = agent.args("", "", "")
                self.assertEqual(args[args.index("-m") + 1], name.removeprefix("codex-"))
                self.assertEqual(args[-1], "-")
                self.assertIn("resume", agent.args("", "", "", session="abc"))
                files = agent.files("http://gate:8800/mcp", "dummy", "instructions")
                self.assertEqual(list(files), [f"{ha.HOME}/.codex/config.toml"])
                settings = tomllib.loads(next(iter(files.values())))
                self.assertEqual(settings["forced_login_method"], "chatgpt")
                self.assertEqual(settings["model_reasoning_effort"], "medium")
                self.assertIsNone(cfg["api_key_env"])
                self.assertEqual(os.environ["CODEX_API_KEY"], "other")
                self.assertEqual(settings["developer_instructions"], "instructions")
                self.assertEqual(settings["web_search"], "disabled")
                self.assertFalse(settings["features"]["apps"])
                self.assertEqual(list(settings["mcp_servers"]), ["tbb"])


    @patch("harness_agent.time.sleep")
    @patch("builtins.print")
    def test_default_wait_and_budget_message(self, output, sleep):
        run = Mock(cfg={}, harness=ha.CodexHarness({"model": "fake"}))
        prompt, waited = ha.HarnessRun._wait_codex(run, "insufficient_quota", "thread", 36000)
        self.assertEqual((prompt, waited), ("Continue.", 36600))
        sleep.assert_called_once_with(600)
        self.assertIn("Top up", output.call_args.args[0])
        self.assertEqual(run.log.event.call_args.kwargs["error"], "insufficient_quota")

    @patch("run_lineup.subprocess.run")
    def test_separate_test_batches(self, run):
        root = Path(ha.HERE).parent
        files = sorted(str(p) for p in (root / "test_tasks").glob("*/*.json"))
        self.assertEqual(len(files), 32)
        self.assertEqual(len({Path(f).stem for f in files}), 32)
        run.return_value.returncode = 0
        for name, folder in [("codex-gpt-6.3-astra", "codex_gpt_6.3_astra_sub"),
                             ("codex-gpt-6-luna", "codex_gpt_6_luna_sub")]:
            argv = ["run_lineup.py", "--models", name, "--test-runs", "--max-steps", "80", "--tasks", *files]
            with patch.object(sys, "argv", argv), patch("models.load_env"):
                self.assertEqual(run_lineup.main(), 0)
            run.assert_called_once_with([sys.executable, str(root / "src/run_batch.py"), "--agent", name,
                                         "--tasks", *files, "--max-steps", "80",
                                         "--resume", str(root / "test_runs" / folder)])
            run.reset_mock()

    @patch("harness_agent._docker")
    def test_rejects_missing_or_key_login(self, docker):
        agent = ha.ChatGPTCodex({"model": "test"})
        docker.return_value.returncode = 1
        with self.assertRaises(SystemExit):
            agent.prepare_login("test")
        docker.return_value.returncode = 0
        docker.return_value.stdout = ""
        docker.return_value.stderr = "Logged in using an API key"
        with self.assertRaises(SystemExit):
            agent.prepare_login("test")
        docker.return_value.stderr = "Logged in using ChatGPT"
        agent.prepare_login("test")


if __name__ == "__main__":
    unittest.main()
