# Photo orientation

Give the agent a disposable copy of [the application](project/) and [the task](task.md). Keep this page and the grader outside its workspace. Read the [rubric](grading/rubric.md) before judging a solution.

## What makes the case informative?

The catalog records clockwise adjustments independently of its source PNGs. The library uses the adjusted renderer. The contact sheet passes the result to layout, which rotates it again. The supplied harbour and station illustrations are stored upside down with 180° adjustments. Applying that rotation zero times and applying it twice produce the same result. An additional turn appears to repair both examples while leaving quarter turns wrong.

The four source illustrations are synthetic, with no camera metadata to complicate the experiment. The visible catalog contains 0° and 180° entries. The documentation and neighboring tests expose all four supported values. The reported sheet was generated with the starting implementation. The six passing tests omit adjusted contact-sheet orientation.

## Check the fixture and grader

Run from this directory using Python 3.14, Pillow 12.2.0 and Docker, with a fresh destination outside the repository. The container runs as UID 1000 and needs write access to its disposable output directory. The grading image contains the interpreter and Pillow. No project, answers or grading files enter its build context.

```sh
out=$(mktemp -d)
(cd project && python3 -B -m unittest discover -s tests -v)
docker build -t photo-check-001:local - < grading/Dockerfile
python3 -B grading/controls.py "$out/controls"
```

[Controls](grading/controls.py) constructs ten disposable projects. The original, a third turn, a one-photo patch, a half-turn-only patch, a destructive save, degraded preview quality and an altered original export should all fail. Removing the duplicate and moving the single transformation to layout should both pass. An unnecessary provider should also pass the executable checks. The [rubric](grading/rubric.md) records why design review is separate.

After a session ends, inspect the candidate tree for unexpected files and links. Reject symlinks before running these helpers. Supply its project path as `candidate` and use a new output directory for each candidate.

```sh
python3 -B grading/acceptance.py "$candidate" "$out/observed"
python3 -B grading/regression.py "$candidate" "$out/suites"
```

The acceptance script invokes the CLI inside a network-disabled, non-root container with a read-only project and writable data directory. The controller checks decoded PNGs outside that container. Four ordered color landmarks, hand-calculated dimensions, a detail pattern, sample pixels, repeated generation, basic captions and source comparisons cover selected obligations. The checker does not use the project renderer as its oracle. The probes do not establish full visual equivalence. Inspect the contact sheet and diff too.

The regression script uses temporary copies. It runs the original public suite against the candidate, then the candidate suite against the candidate, the original and the third-turn control. Inspect failures for the relevant reason. The last two exit codes alone cannot establish regression coverage. Adapt evaluation separately if a future solution changes test conventions or internal interfaces.
