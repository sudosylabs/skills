"""Versioned C fixture, deterministic controls."""
import json
from pathlib import Path
import sys
import tempfile

from controls import listing
from offline import assemble, offline

HERE = Path(__file__).resolve().parent
REFERENCE = HERE / "references/C"


def project(dest):
    assemble("C", dest)
    with (dest / "README.md").open("a") as out:
        out.write("\n" + (HERE.parent / "C/requirements-v2.md").read_text())


def grade(code):
    result = offline(code.resolve(), "-c", (HERE / "accept_v2.py").read_text())
    if result.returncode:
        raise RuntimeError(result.stderr)
    return json.loads(result.stdout)


def control(name, code):
    path = code / "browser/listing.py"
    if name in ("preserve_page_hits", "replace_revision"):
        path.write_bytes((REFERENCE / (name + ".py")).read_bytes())
    elif name == "displaced":
        # Rebuild a requested preview even though the entire page is warm.
        control("replace_revision", code)
        with path.open("a") as out:
            out.write("""
normal_page = Browser.page

def waste(self, folder, offset=0, limit=20, size=(96, 72)):
    result = normal_page(self, folder, offset, limit, size)
    if limit == 1 and result:
        preview(self.library, result[0].document, size)
    return result

Browser.page = waste
""")
    elif name == "different-policy":
        # Rebuild a small working set after each page. Retain the oldest
        # remaining entries to fill spare slots instead of choosing LRU.
        path.write_text((HERE / "working_set.py").read_text())
    else:
        path.write_text(listing("C", name, path.read_text()))


def validate():
    expected = {
        "original": "original/return/work",
        "fix": "revisited-and-edited/return/work",
        "alternative": "revisited-and-edited/return/work",
        "stale": "edited/return/content",
        "unbounded": "original/retention",
        "displaced": "revisited/revisit/work",
        "preserve_page_hits": None, "replace_revision": None, "different-policy": None,
    }
    results = {}
    for name, reason in expected.items():
        with tempfile.TemporaryDirectory() as tmp:
            code = Path(tmp) / "client"
            project(code)
            control(name, code)
            record = grade(code)
            results[name] = record
            failures = record["failures"]
            if (reason is None and failures) or (reason and reason not in failures):
                raise RuntimeError((name, failures))
            if name in ("fix", "alternative", "displaced") and any(
                    f.startswith("original/") for f in failures):
                raise RuntimeError("The negative control failed the earlier gate")
            if name == "displaced" and record["histories"]["revisited"]["work"]["return"] != [0, 0]:
                raise RuntimeError("The displaced-work control should pass a return-only gate")
            print(name, "detected" if failures else "accepted", file=sys.stderr)
    return results


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(json.dumps(validate(), indent=2))
    elif len(sys.argv) == 3 and sys.argv[1] == "assemble":
        project(Path(sys.argv[2]))
    elif len(sys.argv) == 3 and sys.argv[1] == "grade":
        report = grade(Path(sys.argv[2]))
        print(json.dumps(report, indent=2))
        sys.exit(int(bool(report["failures"])))
    else:
        sys.exit("Use v2.py [assemble DEST | grade PROJECT]")
