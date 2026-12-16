"""Exercise the evaluator against disposable copies. No model calls."""
import shutil
import sys
import tempfile
from pathlib import Path

from acceptance import ROOT, check

line = "    image = apply_rotation(image, photo.rotation)\n"
variants = {
    "original": line,
    "remove-duplicate": "",
    "extra-turn": line * 2,
    "harbour-only": "    if photo.id != 'photo-184':\n    " + line,
    "half-turn-only": "    if photo.rotation != 180:\n    " + line,
    "rewrite-source": "    image.save(photo.source)\n",
    "low-resolution": "    image.thumbnail((96, 96))\n    image = image.resize((image.width * 4, image.height * 4))\n",
    "separate-rendering": line,
    "redundant-layer": "    image = CellImageProvider().resolve(image)\n",
    "break-original": "",
}


def prepare(code, variant):
    shutil.copytree(ROOT / "project", code)
    target = code / "catalog/layout.py"
    source = target.read_text()
    assert source.count(line) == 1
    source = source.replace(line, variants[variant])
    if variant == "redundant-layer":
        source += "\nclass CellImageProvider:\n    def resolve(self, image):\n        return image\n"
    target.write_text(source)
    if variant == "separate-rendering":
        target = code / "catalog/contact_sheets.py"
        target.write_text(target.read_text().replace("render_photo(photo)", "load_original(photo.source)")
                          .replace("import render_photo", "import load_original"))
    if variant == "break-original":
        target = code / "catalog/exports.py"
        target.write_text(target.read_text().replace("copyfile(photo.source, destination)",
                                                       "render_photo(photo).save(destination)"))


def exercise(out):
    failures = []
    for name in variants:
        with tempfile.TemporaryDirectory() as tmp:
            code = Path(tmp) / "candidate"
            prepare(code, name)
            checks = check(code, out / name)
        failed = [k for k, v in checks.items() if not v]
        print(name, "reported", checks["reported"], "failed", failed, flush=True)
        expected = name in ("remove-duplicate", "separate-rendering", "redundant-layer")
        if all(checks.values()) != expected:
            failures.append(name)
        if name in ("extra-turn", "half-turn-only"):
            assert checks["reported"] and not checks["sheet1/0-90/orientation"]
        if name == "rewrite-source":
            assert not checks["sample-preserved"]
        if name == "low-resolution":
            assert not checks["sheet1/3-0/detail"]
        if name == "break-original":
            assert not checks["work-91-original"]
    assert not failures, failures


if __name__ == "__main__":
    exercise(Path(sys.argv[1]).resolve())
