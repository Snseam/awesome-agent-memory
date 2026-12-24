"""Gate regressions use isolated artifacts and mocked subprocesses, never recurse."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import check_learning_release as gate


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.hashes = {"code_hash": "a" * 64, "fixture_hash": "b" * 64}

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, sort_keys=True), encoding="utf-8")

    def record(self, lesson=None, results=None):
        inputs, results = {}, results or {"example": True}
        return {"mode": "synthetic_mechanism", "version": "test", "lesson": lesson,
                "inputs": inputs, "results": results, **self.hashes,
                "content_hash": gate.digest({"inputs": inputs, "results": results})}

    def manifest(self, directory):
        self.write(directory / "manifest.json", {
            "mode": "synthetic_mechanism", "version": "test",
            "files": {p.name: gate.digest(p.read_text(encoding="utf-8"))
                      for p in sorted(directory.glob("*.json")) if p.name != "manifest.json"}})

    def labs(self, directory):
        for n in range(1, 15):
            self.write(directory / f"lesson-{n:02}.json", self.record(lesson=n))
        self.write(directory / "lesson-03-store.json", {"events": []})
        self.manifest(directory)

    def test_subprocess_failure_retains_diagnostics(self):
        failed = subprocess.CompletedProcess([], 7, "stdout evidence", "stderr evidence")
        with patch.object(gate.subprocess, "run", return_value=failed) as command:
            with self.assertRaisesRegex(gate.GateFailure, "exited 7.*") as caught:
                gate.run(self.root, "example.py")
        self.assertIn("stdout evidencestderr evidence", str(caught.exception))
        self.assertEqual(command.call_args.kwargs["cwd"], self.root)
        self.assertEqual(command.call_args.kwargs["timeout"], 120)
        self.assertNotIn("shell", command.call_args.kwargs)

    def test_subprocess_timeout_is_failure(self):
        with patch.object(gate.subprocess, "run", side_effect=subprocess.TimeoutExpired("python", 120)):
            with self.assertRaises(gate.GateFailure):
                gate.run(self.root, "example.py")

    def test_release_stops_at_first_failed_command(self):
        report = {"checks": []}
        with patch.object(gate, "run", side_effect=gate.GateFailure("unit test failed")) as command:
            with self.assertRaisesRegex(gate.GateFailure, "unit test failed"):
                gate.check_release(self.root, report)
        self.assertEqual(command.call_count, 1)
        self.assertEqual(report, {"checks": [], "stage": "memorylab_unit_tests"})

    def test_all_script_tests_and_release_commands_are_included(self):
        # Mock the process boundary and output readers: no CLI or unittest subprocess runs.
        with contextlib.ExitStack() as stack:
            command = stack.enter_context(patch.object(gate, "run"))
            for name in ("documented_hashes", "validate_artifacts", "compare_labs", "check_score"):
                stack.enter_context(patch.object(gate, name))
            stack.enter_context(patch.object(gate, "source_hashes", return_value=self.hashes))
            report = {"checks": []}
            gate.check_release(self.root, report)
        calls = [list(call.args[1:]) for call in command.call_args_list]
        self.assertEqual(calls[1], ["-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py", "-v"])
        self.assertEqual(len(calls), 11)
        self.assertIn(["scripts/verify_research_map.py"], calls)
        self.assertEqual(sum(args[2:4] == ["run", "all"] for args in calls), 2)
        self.assertEqual(report["checks"][-1]["name"], "zero_budget_score")

    def test_invalid_research_map_stops_before_artifact_checks(self):
        def command(root, *args):
            if args == ('scripts/verify_research_map.py',):
                raise gate.GateFailure('invalid research map')
        report = {'checks': []}
        with patch.object(gate, 'run', side_effect=command), patch.object(gate, 'source_hashes') as hashes:
            with self.assertRaisesRegex(gate.GateFailure, 'invalid research map'):
                gate.check_release(self.root, report)
            hashes.assert_not_called()
        self.assertEqual(report['stage'], 'verify_research_map.py')

    def test_main_returns_failure_with_failing_stage(self):
        def fail(root, report):
            report["stage"] = "artifact_check"
            raise gate.GateFailure("artifact mismatch")
        output = io.StringIO()
        with patch.object(gate, "check_release", side_effect=fail), contextlib.redirect_stdout(output):
            self.assertEqual(gate.main(), 1)
        report = json.loads(output.getvalue())
        self.assertEqual((report["status"], report["stage"], report["error"]),
                         ("failed", "artifact_check", "artifact mismatch"))

    def test_valid_artifacts_and_exactly_sixteen_deterministic_files(self):
        first, second = self.root / "first", self.root / "second"
        self.labs(first)
        self.labs(second)
        gate.validate_artifacts(first, self.hashes)
        gate.compare_labs(first, second)

    def test_changed_artifact_fails_manifest_hash(self):
        self.labs(self.root)
        self.write(self.root / "lesson-01.json", self.record(lesson=1, results={"changed": True}))
        with self.assertRaisesRegex(gate.GateFailure, "manifest hash mismatch"):
            gate.validate_artifacts(self.root, self.hashes)

    def test_changed_content_with_updated_manifest_still_fails(self):
        self.labs(self.root)
        path = self.root / "lesson-01.json"
        value = gate.read_json(path)
        value["results"]["example"] = False
        self.write(path, value)
        self.manifest(self.root)
        with self.assertRaisesRegex(gate.GateFailure, "content hash mismatch"):
            gate.validate_artifacts(self.root, self.hashes)

    def test_wrong_code_or_fixture_hash_fails(self):
        for name in self.hashes:
            with self.subTest(name=name):
                self.labs(self.root)
                path = self.root / "lesson-01.json"
                record = gate.read_json(path)
                record[name] = "c" * 64
                self.write(path, record)
                self.manifest(self.root)
                with self.assertRaisesRegex(gate.GateFailure, name + " mismatch"):
                    gate.validate_artifacts(self.root, self.hashes)

    def test_manifest_cannot_omit_artifacts(self):
        self.labs(self.root)
        self.write(self.root / "unexpected.json", {})
        with self.assertRaisesRegex(gate.GateFailure, "manifest file set mismatch"):
            gate.validate_artifacts(self.root, self.hashes)

    def test_changed_second_run_is_rejected(self):
        first, second = self.root / "first", self.root / "second"
        self.labs(first)
        self.labs(second)
        self.write(second / "lesson-03-store.json", {"events": ["changed"]})
        with self.assertRaisesRegex(gate.GateFailure, "nondeterministic artifact"):
            gate.compare_labs(first, second)

    def test_missing_lab_is_rejected(self):
        first, second = self.root / "first", self.root / "second"
        self.labs(first)
        self.labs(second)
        (second / "lesson-14.json").unlink()
        with self.assertRaisesRegex(gate.GateFailure, "exactly 16"):
            gate.compare_labs(first, second)

    def test_score_baselines_enforce_both_numerator_and_denominator(self):
        path = self.root / "score.json"
        for field, value, total in (("passed", 12, 12), ("passed", 1, 12), ("correct", 0, 7)):
            with self.subTest(field=field, value=value):
                self.write(path, {"results": {field: value, "total": total}})
                gate.check_score(path, field, value, total)
                for wrong_value, wrong_total in ((value + 1, total), (value, total + 1)):
                    self.write(path, {"results": {field: wrong_value, "total": wrong_total}})
                    with self.assertRaises(gate.GateFailure):
                        gate.check_score(path, field, value, total)

    def test_documented_hashes_must_match_current_source(self):
        path = self.root / "docs/learning/verification.md"
        path.parent.mkdir(parents=True)
        body = "\n".join(f"{key}: {value}" for key, value in self.hashes.items())
        path.write_text(body, encoding="utf-8")
        gate.documented_hashes(self.root, self.hashes)
        path.write_text(body.replace("a" * 64, "d" * 64), encoding="utf-8")
        with self.assertRaisesRegex(gate.GateFailure, "documented code_hash"):
            gate.documented_hashes(self.root, self.hashes)


if __name__ == "__main__":
    unittest.main()
