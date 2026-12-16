"""Grade a disposable submission after closing its session."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from assemble import assemble

IMAGE = os.environ.get("SKILLS_GRADING_IMAGE", "skills-preview-check:local")


def offline(project, *args):
    if any(p.is_symlink() for p in project.rglob("*")):
        raise ValueError("Review links before mounting")
    return subprocess.run([
        "docker","run","--rm","--network","none","--cap-drop=ALL",
        "--security-opt=no-new-privileges","--read-only","--tmpfs","/tmp",
        "--user","1000:1000","--memory=768m","--pids-limit=64",
        "-v",f"{project}:/workspace/photo-catalog:ro",
        "-v",f"{HERE / 'accept.py'}:/check.py:ro", IMAGE,
        "python3","-B",*args],capture_output=True,timeout=90,text=True)


def grade(variant, project, dest):
    dest.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)/"source"
        assemble(variant,base)
        result={}
        for case in ("acceptance","submitted","public","replay"):
            work=Path(tmp)/case
            src=base if case=="replay" else project
            shutil.copytree(src,work,symlinks=True,ignore=shutil.ignore_patterns(".git","__pycache__"))
            if case in ("public","replay"):
                shutil.rmtree(work/"tests")
                shutil.copytree((base if case=="public" else project)/"tests",work/"tests",symlinks=True)
            args=["/check.py",variant] if case=="acceptance" else ["-m","unittest","discover","-s","tests","-v"]
            run=offline(work,*args)
            (dest/(case+".log")).write_text(run.stdout+run.stderr)
            result[case]=run.returncode
            if case=="acceptance" and not run.returncode:
                result.update(json.loads(run.stdout.strip().splitlines()[-1]))
        (dest/"results.json").write_text(json.dumps(result,indent=2))
        return result
