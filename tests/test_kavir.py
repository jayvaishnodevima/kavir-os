import importlib.util
import io
import json
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
import unittest
from unittest.mock import patch
import urllib.error

spec = importlib.util.spec_from_file_location("kavir", Path(__file__).resolve().parents[1] / "src/kavir.py")
kavir = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kavir)

class AssistantTests(unittest.TestCase):
    def test_doctor_missing_model(self):
        with patch.object(kavir.urllib.request, "build_opener") as build:
            build.return_value.open.return_value.__enter__.return_value.read.return_value = b'{"models":[]}'
            self.assertFalse(kavir.doctor("missing")["ready"])

    def test_doctor_ready(self):
        with patch.object(kavir.urllib.request, "build_opener") as build:
            build.return_value.open.return_value.__enter__.return_value.read.return_value = b'{"models":[{"name":"test:latest"}]}'
            self.assertTrue(kavir.doctor("test")["ready"])

    def test_doctor_offline(self):
        with patch.object(kavir.urllib.request, "build_opener", side_effect=OSError("offline")):
            self.assertFalse(kavir.doctor("test")["ready"])

    def test_welcome_quits_without_inference(self):
        with patch("builtins.input", return_value="/quit"), patch.object(kavir, "ask") as ask, redirect_stdout(io.StringIO()):
            self.assertEqual(kavir.main(["welcome"]), 0)
            ask.assert_not_called()

    def test_exact_intents_do_not_swallow_arbitrary_requests(self):
        self.assertEqual(kavir.intent(" Show system status! "), "status")
        self.assertEqual(kavir.intent("explain system status and delete files"), "chat")

    def test_status_never_calls_model(self):
        with patch.object(kavir, "ask") as model, redirect_stdout(io.StringIO()) as output:
            self.assertEqual(kavir.main(["ask", "show system status"]), 0)
        model.assert_not_called()
        self.assertIn("architecture", json.loads(output.getvalue()))

    def test_model_content_is_printed_without_execution(self):
        with patch.object(kavir, "ask", return_value="rm -rf /"), redirect_stdout(io.StringIO()) as output:
            self.assertEqual(kavir.main(["ask", "example"]), 0)
        self.assertEqual(output.getvalue(), "rm -rf /\n")

    def test_model_failure_returns_nonzero(self):
        with patch.object(kavir, "ask", side_effect=urllib.error.URLError("offline")), redirect_stderr(io.StringIO()) as output:
            self.assertEqual(kavir.main(["ask", "explain Linux"]), 1)
        self.assertIn("Local AI unavailable", output.getvalue())

    def test_request_uses_loopback_and_disables_proxy(self):
        with patch.object(kavir.urllib.request, "build_opener") as build, patch.object(kavir.urllib.request, "ProxyHandler") as proxy:
            response = build.return_value.open.return_value.__enter__.return_value
            response.read.return_value = b'{"message":{"content":"hello"}}'
            self.assertEqual(kavir.ask("hi", "test-model"), "hello")
            request = build.return_value.open.call_args[0][0]
            self.assertEqual(request.full_url, kavir.ENDPOINT)
            self.assertEqual(json.loads(request.data)["model"], "test-model")
            proxy.assert_called_once_with({})

    def test_qwen3_requests_a_direct_answer(self):
        with patch.object(kavir.urllib.request, "build_opener") as build:
            response = build.return_value.open.return_value.__enter__.return_value
            response.read.return_value = b'{"message":{"content":"hello","thinking":"trace"}}'
            self.assertEqual(kavir.ask("hi", "qwen3:0.6b"), "hello")
            request = build.return_value.open.call_args.args[0]
            self.assertIs(json.loads(request.data)["think"], False)

    def test_model_pull_targets_local_ollama(self):
        with patch.object(kavir.subprocess, "run") as run:
            run.return_value.returncode = 0
            self.assertEqual(kavir.main(["model", "pull", "qwen3:0.6b"]), 0)
        self.assertEqual(run.call_args.args[0], ["ollama", "pull", "qwen3:0.6b"])
        self.assertEqual(run.call_args.kwargs["env"]["OLLAMA_HOST"], "http://127.0.0.1:11434")

    def test_translate_uses_bundled_default_and_keeps_text_separate(self):
        with patch.dict(kavir.os.environ, {"KAVIR_DEFAULT_MODEL": kavir.BUNDLED_MODEL}):
            with patch.object(kavir, "ask", return_value="hola") as ask, redirect_stdout(io.StringIO()):
                self.assertEqual(kavir.main(["translate", "Spanish", "show system status"]), 0)
        self.assertEqual(ask.call_args.args[:2], ("show system status", kavir.BUNDLED_MODEL))
        self.assertIn("Spanish", ask.call_args.args[2])

    def test_empty_model_response_is_rejected(self):
        with patch.object(kavir.urllib.request, "build_opener") as build:
            build.return_value.open.return_value.__enter__.return_value.read.return_value = b'{}'
            with self.assertRaises(ValueError):
                kavir.ask("hi", "test")

if __name__ == "__main__":
    unittest.main()
