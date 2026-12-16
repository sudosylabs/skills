"""Run public tests and candidate regressions in disposable, offline checkouts."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from acceptance import IMAGE, ROOT
from controls import prepare


def run(candidate, output):
    output.mkdir(parents=True, exist_ok=False)
    results = {}
    for case in ("public", "candidate", "original", "extra-turn"):
        with tempfile.TemporaryDirectory() as temp:
            code = Path(temp) / "project"
            if case in ("public", "candidate"):
                shutil.copytree(candidate, code, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            else:
                prepare(code, case)
            tests = (ROOT / "project" if case == "public" else candidate) / "tests"
            if case != "candidate":
                shutil.rmtree(code / "tests", ignore_errors=True)
                shutil.copytree(tests, code / "tests")
            result = subprocess.run([
                "docker", "run", "--rm", "--network", "none", "--cap-drop=ALL",
                "--security-opt=no-new-privileges", "--read-only", "--tmpfs", "/tmp",
                "--user", "1000:1000", "--memory=512m", "--pids-limit=64",
                "-v", f"{code}:/workspace/photo-catalog:ro", IMAGE,
                "python3", "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
                capture_output=True, text=True, timeout=60)
            (output / (case + ".log")).write_text(result.stdout + result.stderr)
            results[case] = result.returncode
    (output / "summary.json").write_text(json.dumps(results, indent=2))
    print(results)


if __name__ == "__main__":
    run(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
