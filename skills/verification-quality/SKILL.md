---
name: verification-quality
description: Choose or review tests, mocks, measurements and acceptance checks. Determine which failures a check could detect, what actually ran and which claims a result supports.
---

# Verification Quality

What would have to be wrong for this check to fail? If the required behavior could be missing while the check still passes, narrow the claim or improve the observation. Reuse an existing check when it already settles the question.

## Establish what the verification needs to demonstrate

Separate consequential claims when different observations are required to establish them. Determine which are already supported by existing evidence and which remain uncertain.

“Save works” might mean a click sent the right request, storage committed the data, or a new process loaded it. Inspect the boundary required by the task. A second read from the same object can hide a missing write. See [saving across a restart](references/examples.md#saving-across-a-restart).

Select the observation appropriate to the claim. Avoid requiring a single test to establish every responsibility involved in a larger operation.

## Check which implementation ran

Confirm the revision, build, active configuration and entry point behind the observation. A previous run may have exercised a different binary or a cached result.

When the requirement concerns the distributed application, examine [the packaged artifact](references/examples.md#a-release-package-tested-through-the-source-checkout) under conditions representative of its intended use. Establish which implementation and resources the application actually loads.

Reuse existing verification results when their scope, inputs and relevant dependencies remain applicable.

A cached result may be adequate for an unchanged operation. It may provide insufficient evidence when the behavior depends on an environmental setting or external resource that the cache does not account for.

Obtain fresh evidence when a consequential difference is missing from the conditions represented by the previous result.

Avoid unnecessarily rebuilding unrelated components, discarding useful caches or modifying the environment when the existing evidence adequately establishes the required property.

## Establish that the relevant checks actually execute

Examine [filtering, conditional execution, skipped cases](references/examples.md#a-test-suite-omitted-from-continuous-integration), unavailable prerequisites, early exits and setup failures where they can leave required behavior unexamined.

A suite can pass even when each case exercises the same input. Inspect [which values reached the subtests](references/examples.md#parallel-subtests-and-captured-values). Follow the verdict through [shell pipelines](references/examples.md#when-a-pipeline-hides-a-failure) and reporting steps if failures could disappear there.

When relying on a particular regression check, confirm it was selected, ran to completion and contributed to the verdict. An empty selection or an assertion inside a branch that never ran can leave a passing result.

An intentionally excluded check may be appropriate for a particular execution. Establish whether the excluded behavior matters to the conclusion being drawn.

## Examine the relationship between execution and observation

Consider a management command that wraps an output stream, adapted from a Django regression.

The application must forward an explicit flush request so that progress information can become available before a long-running operation finishes.

A test command performs the following operations.

```python
output.write("Working...")
output.flush()
output.write("OK")
```

A regression test checks whether the underlying stream was flushed.

```python
assert underlying_flush.called
```

Consider two simplified implementations.

```python
def write(self, text):
    self.stream.write(text)

def flush(self):
    self.stream.flush()
```

```python
def write(self, text):
    self.stream.write(text)
    self.stream.flush()

def flush(self):
    pass
```

Both implementations can satisfy the assertion.

The first forwards the explicit request. The second flushes during writes while leaving the explicit operation ineffective.

There can also be another source of the observed effect.

A stream wrapper may flush its underlying stream when it is closed or destroyed. An assertion performed after cleanup can therefore observe a flush even when the explicit request was omitted.

The following outcomes illustrate these distinctions.

| Implementation | Explicit request made? | Flushes caused by the explicit request | Flushes observed after cleanup |
|---|---|---:|---:|
| Forwards explicit flush and flushes on cleanup | Yes | 1 | 2 |
| Forwards explicit flush and flushes on cleanup | No | 0 | 1 |
| Flushes during both writes and ignores explicit flush | Yes | 0 | 2 |
| Flushes during both writes and ignores explicit flush | No | 0 | 2 |

The total number of recorded flushes does not independently establish whether the explicit operation worked.

A more appropriate check can clear earlier observations, keep the wrapper alive and examine the result immediately after the explicit operation.

```python
output.write("Working...")

underlying_flush.reset_mock()

output.flush()

assert underlying_flush.called
```

Under these conditions, the assertion examines the effect of the explicit flush without allowing the earlier write or subsequent cleanup to supply the observation.

Distinguish observing an input supplied to an operation from observing its consequence.

## Examine assertions and comparisons

Consider the presence, absence, completeness, identity, ordering, multiplicity, meaning and relationships of the observed information where these affect the obligation.

A loop can run no assertions when the result is empty. Check what a comparison discards. Converting to a set may erase duplicates. Normalizing whitespace may conceal a change in what readers see. See [which records were exported](references/examples.md#which-records-were-exported) and [formatting that matters](references/examples.md#when-whitespace-matters).

Preserve legitimate implementation freedom. Strengthen a comparison when it misses consequential differences without introducing additional requirements that the contract does not establish.

## Examine setup, substitutes and environmental guarantees

Determine which behavior a substitute represents and [which responsibilities remain outside the examination](references/examples.md#a-mock-that-replaces-the-behavior-under-examination).

Check whether setup supplies a legitimate prerequisite or fulfills a responsibility the application must perform. A fixture that creates an output directory can hide a failure to create it on first use. A controlled substitute is appropriate for an unrelated dependency when the real decision remains observable.

A fake can verify what a caller supplied. A fake that decides whether to replay a write cannot establish the real store's behavior under contention. Check the responsible implementation where that distinction matters. See [a transaction supplied by the test](references/examples.md#a-transaction-supplied-by-the-test) and [a notification substitute](references/examples.md#what-the-notification-double-establishes).

When a verification fails, establish whether execution reached the behavior being evaluated. A fixture, substitute, initialization step or environmental constraint can fail under the same conditions intended to expose a product defect.

Determine which guarantees the setup must preserve for the comparison to remain meaningful. Correct an invalid setup without weakening the behavior under examination. If the setup reproduces a condition that supported callers can also encounter, investigate that condition as a possible product defect.

See [a clock-skew test that fails before the operation begins](references/examples.md#a-clock-skew-test-that-fails-before-the-operation-begins).

## Verify failure, absence and incomplete work

Inspect the state a failed operation was meant to preserve. Suppose an attempt record must survive rollback, while a draft change, its success audit and its receipt must commit together. In an isolated test, interrupt after the draft write but before retaining the receipt. An error response alone would also fit a partial commit. Inspect the draft, audit and receipt through an independent read.

Losing the reply after commit is a different case. Resolve the original command identity. A committed result should be recoverable without a second change. If the evidence cannot establish whether the commit happened, report the uncertainty. Never present silence as a confirmed rollback.

When verifying that an effect does not occur, establish that the implementation had an opportunity to produce it, that the observation could detect it and that the relevant interval was examined.

Ensure that verification of [asynchronous behavior](references/examples.md#an-asynchronous-assertion-that-never-establishes-completion) waits for the relevant work and its consequential assertions.

Limit claims about absence to the circumstances and interval that the observation can establish.

See [rejecting a malformed import](references/examples.md#rejecting-the-right-input), [observing an unwanted write](references/examples.md#detecting-an-unwanted-write) and [waiting for deferred work](references/examples.md#when-an-assertion-runs-too-early).

## Challenge the verification itself

Consider a plausible implementation that violates the required behavior while satisfying the existing verification.

Where appropriate and authorized, exercise the check against the previous bug or a controlled alternative. Confirm it fails for the intended reason and passes with the correction. A broken setup is a poor control. See [an incomplete archive](references/examples.md#an-archive-that-only-looks-complete).

Keep controlled changes isolated and reversible. Preserve existing work and restore any temporary variations before completing the task.

### Interpret coverage and mutation results

Use coverage information to identify operations and conditions that were exercised or omitted.

A test that supplies syntactically valid expressions to a parser may execute much of its implementation while checking only that parsing completes without an exception.

It may provide useful evidence that the expressions are accepted while leaving the resulting structure, precedence and interpretation unexamined.

Mutation testing can help reveal changes to behavior that existing checks fail to detect. Examine whether a surviving variation represents a consequential difference, an equivalent implementation, an unreachable circumstance or an obligation outside the test's purpose.

A high mutation score concerns the variations examined. It cannot independently establish that every relevant mistake would be detected.

Avoid introducing additional tests solely because an executed operation lacks a direct assertion or a particular mutation survives. Determine which consequential obligation remains unsupported.

## Preserve verification when software changes

When changing an implementation and its verification together, establish which obligations the earlier checks examined and [how the revised checks address them](references/examples.md#a-migration-that-weakens-its-own-verification).

When a change appears to resolve a failing check, establish what caused the transition from failure to success. Determine whether the implementation now fulfills the original obligation, the verification has changed appropriately, the relevant circumstances are no longer exercised or the failure has become less observable.

For example, [a new migration check](references/examples.md#checking-a-storage-migration) can go green because it no longer reads back the contents.

## Evaluate repeatability and conflicting results

A test that [fails in the complete suite and passes in isolation](references/examples.md#an-intermittent-failure-that-passes-in-isolation) may depend on state left by another test, a shared resource, execution order or a condition present only under the larger workload.

Keep the failed observation when a rerun passes. Compare conditions before concluding the underlying fault disappeared.

Distinguish variability in the software from variability in the check.

Consider whether the verification itself influences scheduling, resource usage, initialization, object lifetimes or the conditions being examined.

Additional logging may change the timing of concurrent operations. Retaining an object for inspection may delay its cleanup. A modification that allows a test to execute may bypass the original condition that prevented execution.

Establish what the altered circumstances permit the observation to demonstrate.

Repeat the observation when another run helps characterize the variation or test a specific explanation. Preserve what remains unresolved if the original conditions cannot be recovered.

## Verify measurements and observable outcomes

When evaluating a performance claim, establish that [the intended work actually occurs within the measured interval](references/examples.md#a-benchmark-measuring-less-work-than-intended).

Separate setup, warm-up, actual execution and completion. Validate the output as well as elapsed time. See [repeated sorting](references/examples.md#sorting-a-changing-workload).

When examining [a user-facing operation](references/examples.md#a-user-facing-operation-verified-only-through-appearance), distinguish appearance, interaction, completion and the resulting effects.

## Determine whether the evidence is sufficient

Identify which claims are supported, which remain uncertain and whether the remaining uncertainty could materially affect the result.

Choose the least burdensome verification that adequately establishes the consequential claims. Obtain additional evidence when it resolves a material uncertainty, examines an otherwise unverified obligation or challenges a plausible failure that the available evidence cannot detect.

Resolve outstanding verification work when it remains within the task and available capabilities. When a check cannot be completed, distinguish a demonstrated failure, an unexamined behavior and an unavailable observation. Preserve the distinction between successful verification of a particular property and completion of the entire assignment.

For example, confirming that a wrapper forwards an explicit flush can settle a forwarding defect. If the task requires a person to see progress before the command exits, inspect visibility at that boundary too. State any consequential limits on the environments, inputs and behavior covered.

Stop when the consequential claims have sufficient support or when the remaining uncertainty cannot reasonably be resolved within the authorized scope and available resources.
