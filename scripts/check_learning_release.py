#!/usr/bin/env python3
"""Offline learning/evidence release gate (Python 3.10+, standard library only).

The separate Ruby full-catalog gate needs the complete PDF checkout and is not
part of this PDF-free gate. Nothing here measures LLM or learner effectiveness.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LAB_FILES = {f"lesson-{n:02}.json" for n in range(1, 15)} | {
    "lesson-03-store.json", "manifest.json"
}


class GateFailure(Exception):
    """A failed command or release contract."""


def require(condition, message):
    if not condition:
        raise GateFailure(message)


def digest(value):
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run(root, *args):
    """Keep successful output quiet, retain bounded failure diagnostics."""
    command = [sys.executable, *map(str, args)]
    try:
        result = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GateFailure(f"command could not complete: {args}: {exc}") from exc
    if result.returncode:
        detail = (result.stdout + result.stderr)[-6000:]
        raise GateFailure(f"command exited {result.returncode}: {args}\n{detail}")


def source_hashes(root):
    lab = root / "labs/memorylab"
    code = {str(p.relative_to(lab)): p.read_text(encoding="utf-8")
            for p in sorted(lab.rglob("*.py"))}
    fixtures = {p.name: read_json(p) for p in sorted((lab / "fixtures").glob("*.json"))}
    require(bool(code) and len(fixtures) == 2, "missing MemoryLab source or fixtures")
    return {"code_hash": digest(code), "fixture_hash": digest(fixtures)}


def documented_hashes(root, expected):
    body = (root / "docs/learning/verification.md").read_text(encoding="utf-8")
    for name, value in expected.items():
        matches = re.findall(rf"^{name}: ([0-9a-f]{{64}})$", body, re.M)
        require(matches == [value], f"documented {name} differs from current source")


def validate_artifacts(directory, expected_hashes):
    """Validate actual emitted files, manifest text digests and envelope digests."""
    files = {p.name for p in directory.iterdir()}
    require("manifest.json" in files, "missing manifest.json")
    manifest = read_json(directory / "manifest.json")
    require(manifest["mode"] == "synthetic_mechanism", "invalid manifest mode")
    require(set(manifest["files"]) == files - {"manifest.json"}, "manifest file set mismatch")
    for name, checksum in manifest["files"].items():
        path = directory / name
        require(digest(path.read_text(encoding="utf-8")) == checksum, f"manifest hash mismatch: {name}")
        record = read_json(path)
        # The persistence snapshot and bare predictions are intentionally not envelopes.
        if name == "lesson-03-store.json" or name == "predictions.json":
            continue
        require(record["mode"] == "synthetic_mechanism", f"invalid mode: {name}")
        require(record["version"] == manifest["version"], f"version mismatch: {name}")
        for key, value in expected_hashes.items():
            require(record[key] == value, f"{key} mismatch: {name}")
        require(record["content_hash"] == digest({"inputs": record["inputs"], "results": record["results"]}),
                f"content hash mismatch: {name}")


def compare_labs(first, second):
    for directory in (first, second):
        require({p.name for p in directory.iterdir()} == LAB_FILES, "expected exactly 16 lab JSON files")
        for n in range(1, 15):
            record = read_json(directory / f"lesson-{n:02}.json")
            require(record["lesson"] == n, f"lesson identity mismatch: {n:02}")
    for name in sorted(LAB_FILES):
        require((first / name).read_bytes() == (second / name).read_bytes(), f"nondeterministic artifact: {name}")


def check_score(path, field, expected, total):
    results = read_json(path)["results"]
    require((results[field], results["total"]) == (expected, total),
            f"unexpected {path.name} {field}/total: {results[field]}/{results['total']}; expected {expected}/{total}")


def check_release(root, report):
    def stage(name, action, **details):
        report["stage"] = name
        action()
        report["checks"].append({"name": name, "status": "passed", **details})

    stage("memorylab_unit_tests", lambda: run(root, "-m", "unittest", "discover", "-s", "labs/memorylab/tests", "-v"))
    # Discover every script regression, including this gate and future navigator tests.
    # Gate tests mock subprocess: discovery never recursively launches this gate.
    stage("script_unit_tests", lambda: run(root, "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py", "-v"))
    for script in ("verify_evidence_atlas.py", "verify_learning_path.py", "verify_research_map.py"):
        stage(script, lambda script=script: run(root, f"scripts/{script}"))
    hashes = source_hashes(root)
    stage("documented_hashes", lambda: documented_hashes(root, hashes), **hashes)
    with tempfile.TemporaryDirectory(prefix="learning-release-") as temporary:
        base = Path(temporary)

        def lab_command(directory, *args):
            run(root, "-m", "labs.memorylab", *args, "--output", directory)
            validate_artifacts(directory, hashes)

        stage("labs_first_run", lambda: lab_command(base / "first", "run", "all"))
        stage("labs_second_run", lambda: lab_command(base / "second", "run", "all"))
        stage("determinism", lambda: compare_labs(base / "first", base / "second"), json_files=16, lessons=14)
        for implementation, passed in (("reference", 12), ("starter", 1)):
            directory = base / implementation

            def grade(directory=directory, implementation=implementation, passed=passed):
                lab_command(directory, "grade", "--implementation", implementation)
                check_score(directory / "grading.json", "passed", passed, 12)

            stage(f"grade_{implementation}", grade, passed=passed, total=12)
        stage("zero_budget_predict", lambda: lab_command(base / "zero", "predict", "--fixture", "development",
              "--strategy", "full_history", "--budget", "0"))

        def zero_score():
            lab_command(base / "score", "score", "--fixture", "development", "--predictions", base / "zero/predictions.json")
            check_score(base / "score/score.json", "correct", 0, 7)

        stage("zero_budget_score", zero_score, correct=0, total=7)


def main():
    report = {"gate": "learning_evidence", "status": "failed", "stage": "initialization", "checks": [],
              "scope": "offline synthetic mechanisms; full PDF catalog excluded"}
    try:
        require(sys.version_info >= (3, 10), "Python 3.10 or newer required")
        check_release(ROOT, report)
    except (GateFailure, OSError, ValueError, KeyError, TypeError) as exc:
        report["error"] = str(exc)
    else:
        report["status"] = "passed"
        report["stage"] = "complete"
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
