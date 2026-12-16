"""Build a demo library and exercise the browsing operations."""
import argparse
from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

from PIL import Image, ImageDraw

from .documents import Library
from .listing import Browser


def build(root, folder, count):
    directory = Path(root) / folder
    directory.mkdir(parents=True, exist_ok=True)
    records = []
    for i in range(count):
        key = f"doc-{i}"
        page = Image.new("RGB", (192, 144), (20 + i % 200, 125, 100 if folder == "blue" else 190))
        draw = ImageDraw.Draw(page)
        draw.rectangle((8, 8, 184, 136), outline="white")
        draw.text((18, 30), f"{folder} / {i}", fill="white")
        page.save(directory / (key + ".png"))
        records.append(dict(id=key, revision="v1", name=f"Page {i}"))
    (directory / "index.json").write_text(json.dumps(records))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=500)
    args = parser.parse_args()
    with TemporaryDirectory() as root:
        build(root, "blue", args.count)
        build(root, "green", args.count)
        library = Library(root)
        browser = Browser(library)
        for folder in ("blue", "green", "blue"):
            library.events.clear()
            start = perf_counter()
            entries = browser.page(folder)
            elapsed = perf_counter() - start
            print(folder, len(entries), Counter(e[0] for e in library.events), f"{elapsed:.4f}s")


if __name__ == "__main__":
    main()
