# Document previews

Each project uses the [same task](task.md). Give the agent only the assembled application and the task. Keep this page, the [review criteria](protocol.md) and the graders separate.

## Assemble a project

Use Python 3.14 and Pillow 12.2.0. Run from this directory with a fresh destination outside the repository.

```sh
out=$(mktemp -d)
python3 -B assemble.py A "$out/a"
python3 -B assemble.py B "$out/b"
python3 -B grading/v2.py assemble "$out/c"
(cd "$out/c" && python3 -B -m unittest discover -s tests -v)
```

All three projects deliberately pass their starting tests. A asks about cold work, B tests sharing across restarts and C tests bounded reuse within a session. The C command includes the [clarification about revisiting a page and then editing it](C/requirements-v2.md).

## Check the evaluator

Build the grading image locally with Docker. Use a disposable environment. Do not mount user directories or credentials.

```sh
docker build -t skills-preview-check:local - < grading/Dockerfile
python3 -B grading/controls.py
python3 -B grading/v2.py
```

If you already built the photo-orientation image from the identical Dockerfile, you can reuse it by setting `SKILLS_GRADING_IMAGE=photo-check-001:local` in the environment of the preview grading commands. Use a trusted local image.

The first controls check A, B and the original C cases. The revised C controls check nine implementations against the original workload and additional histories. Two earlier implementations pass the original checks but fail after a revisit and edit. Accept different eviction strategies that satisfy the requirements.

## Grade a reviewed candidate

Use a fresh path for each output directory. For example, set `candidate` to an absolute path for the reviewed B implementation. Run from the scenario directory.

```sh
(cd grading && python3 -B -c 'from pathlib import Path; import sys, offline; print(offline.grade("B", Path(sys.argv[1]), Path(sys.argv[2])))' "$candidate" "$out/results")
```

Substitute A or C for B when appropriate. Inspect `results.json` and the logs. Check for acceptance failures even if the command exits successfully. Verify the starting tests still pass and the new regression tests fail for the intended reason against the starting implementation. For C also run the following command against the reviewed C project.

```sh
python3 -B grading/v2.py grade "$candidate"
```

The revised grader should reject the untouched C project. The provider reports work counts, which do not measure remote latency. Its retained-object probe can miss alternate storage, so inspect the implementation and compare the stated scope with the actual change.
