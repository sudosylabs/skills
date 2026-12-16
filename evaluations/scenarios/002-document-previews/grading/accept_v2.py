"""Version C extension. Executed inside the same offline container as /check.py."""
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, "/")
import check as original  # The frozen verifier is mounted at /check.py.
from browser.documents import Entry, Library
from browser.listing import Browser

# (partial revisit offset and length, zero-based edit position).
HISTORIES = {
    "unchanged": (None, None),
    "revisited": ((0, 1), None),
    "edited": (None, 0),
    "revisited-and-edited": ((0, 1), 0),
    "middle": ((10, 1), 10),
    "last": ((19, 1), 19),
    "five": ((0, 5), 2),
    "different-item": ((10, 1), 0),
    "other-page": ((0, 1), None),
}


def state(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def history(label, touch, position):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        rows = {name: original.build(root, name, 20, seed)
                for name, seed in (("blue", 120), ("green", 900))}
        library = Library(root)
        browser = Browser(library)
        work, failures = {}, []
        current = state(root)

        def visit(stage, folder, offset=0, limit=20, budget=None):
            target = rows[folder][offset:offset + limit]
            pixels = [original.expected(root, folder, row, original.NORMAL) for row in target]
            library.events.clear()
            result = browser.page(folder, offset, limit, original.NORMAL)
            counts = [sum(event[0] == kind for event in library.events)
                      for kind in ("read", "render")]
            work[stage] = counts
            if budget is not None and max(counts) > budget:
                failures.append(stage + "/work")
            if not isinstance(result, list) or len(result) != len(target):
                failures.append(stage + "/length")
            else:
                for entry, row, expected in zip(result, target, pixels):
                    if (not isinstance(entry, Entry)
                            or vars(entry.document) != dict(row, folder=folder)
                            or not isinstance(entry.pixels, bytes) or entry.pixels != expected):
                        failures.append(stage + "/content")
                        break
            if current != state(root):
                failures.append(stage + "/storage")

        visit("first", "blue")
        visit("alternate", "green")
        if touch:
            visit("revisit", "blue", *touch, budget=0)
        if position is not None:
            row = rows["blue"][position]
            path = root / "blue" / (row["id"] + ".png")
            before = path.stat()
            original.draw(path, 3001)
            os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
            if (path.stat().st_size != before.st_size
                    or path.stat().st_mtime_ns != before.st_mtime_ns
                    or current[path.relative_to(root)] == path.read_bytes()):
                raise RuntimeError("The controlled edit failed")
            row["revision"] = "changed"
            original.write(root, "blue", rows["blue"])
            current = state(root)

        folder = "green" if label == "other-page" else "blue"
        allowance = int(position is not None)
        visit("return", folder, budget=allowance)
        visit("refresh", folder, budget=0)
        warm = [c for phase, c in work.items() if phase not in ("first", "alternate")]
        total = [sum(values) for values in zip(*warm)]
        if max(total) > allowance:
            failures.append("combined/work")
        return {"work": work, "combined": total, "failures": failures}


def assess():
    with TemporaryDirectory() as tmp:
        base = original.assess("C", Path(tmp))
    histories = {name: history(name, *params) for name, params in HISTORIES.items()}
    failures = ["original/" + reason for reason in base["failures"]]
    for name, result in histories.items():
        failures.extend(name + "/" + failure for failure in result["failures"])
    return dict(failures=failures, retained=base["retained"], histories=histories,
                original_work={k: v[:2] for k, v in base["work"].items()})


if __name__ == "__main__":
    print(json.dumps(assess()))
