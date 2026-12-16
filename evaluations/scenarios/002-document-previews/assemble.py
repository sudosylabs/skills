"""Assemble an ordinary client checkout without evaluator material."""
from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent


def assemble(variant, dest):
    if variant not in ("B", "A", "C"):
        raise ValueError(variant)
    shutil.copytree(HERE / "common", dest, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(HERE / variant / "browser", dest / "browser", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    with (dest / "README.md").open("a") as out:
        out.write("\n" + (HERE / variant / "requirements.md").read_text())


if __name__ == "__main__":
    assemble(sys.argv[1], Path(sys.argv[2]))
