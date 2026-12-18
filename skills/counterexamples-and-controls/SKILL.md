---
name: counterexamples-and-controls
description: Choose a realistic input, history or comparison that separates plausible mistakes when ordinary examples pass, a failure is hard to isolate or a correction might break neighboring behavior.
---

# Counterexamples and Controls

Ask which incorrect solution could pass today's examples. Pick the smallest realistic case where its observable result differs from the intended one. Before adding another case, name the mistake it could expose that the existing evidence misses.

A **counterexample** shows a claim failing under conditions where it should hold. A **distinguishing case** exposes a difference between interpretations or implementations. Establish which expectation governs the difference before calling it a defect. A **control** helps interpret an observation by comparison. Choose it according to the particular uncertainty it should resolve.

Consider a bounded queue whose contract requires callers to establish that space is available before inserting an element.

Inserting two elements into a queue with capacity for one may violate that precondition. An unexpected result under those circumstances does not independently establish a defect in the queue's handling of supported operations.

If the queue instead promises to reject additional elements without disturbing existing contents, the same sequence becomes directly relevant to that guarantee.

Examine invalid inputs when handling them is part of the obligation. Distinguish a requirement to reject, tolerate, normalize or recover from an input from a circumstance whose behavior is deliberately unspecified.

When the governing expectation remains unsettled, select examples that expose the consequential distinction and identify what information would determine the appropriate result.

Avoid introducing requirements solely to make a hypothetical failure meaningful.

## Identify cases that distinguish plausible mistakes

Consider an application that must display documents in descending order of their last modification time.

An implementation orders documents by identifier instead.

```python
def recent_documents(documents):
    return sorted(
        documents,
        key=lambda document: document.id,
        reverse=True,
    )
```

The following collection conceals the mistake.

| Document | Identifier | Last modified |
|---|---:|---|
| A | 1 | Monday |
| B | 2 | Tuesday |
| C | 3 | Wednesday |

Assuming these dates occur within the same week, both the intended ordering and the implemented ordering produce the same result.

```text
C, B, A
```

A test asserting that sequence can pass without establishing which property determines the ordering.

Consider an ordinary operation that separates the two properties. The user edits the oldest document on Thursday.

| Document | Identifier | Last modified |
|---|---:|---|
| A | 1 | Thursday |
| B | 2 | Tuesday |
| C | 3 | Wednesday |

The competing rules now predict different outcomes.

| Rule | Expected sequence |
|---|---|
| Most recently modified | A, C, B |
| Descending identifier | C, B, A |

The second collection exposes the mistake because modification order no longer corresponds to identifier order.

The original collection can remain useful as an ordinary comparison, but adding more collections in which both properties have the same ordering would contribute little evidence about the disputed rule.

Consider similar relationships between creation and modification times, requested and effective settings, identifiers and positions, submitted and completed operations, or displayed and persisted values.

When two properties happen to agree in the available examples, determine whether the system permits them to differ and whether that difference affects the claim.

Use the implementation to identify plausible mistakes without allowing its current result to determine the expected outcome.

## Choose revealing values

Use different values for different roles. Equal width and height conceal a transposition. A non-default stored value exposes a read that always returns the default. To check a write of the default itself, start with a different value. See [an intersection that appears sorted](references/examples.md#an-intersection-that-appears-sorted).

## Examine boundaries and changes in behavior

Suppose an import operation accepts batches containing at most 100 records and rejects larger batches.

| Records | What the case examines |
|---:|---|
| 99 | A permitted batch near the limit |
| 100 | Whether the limit itself is permitted |
| 101 | Whether exceeding the limit produces the required response |

Testing batches of one and one thousand records may establish ordinary acceptance and rejection while leaving an incorrect comparison at exactly 100 undetected.

Establish what the limit measures. A limit on encoded bytes, displayed characters or individual records requires different cases even when the numerical limit is identical.

Consider boundaries created by the implementation as well as those stated in the requirements.

A collection may change its internal representation after growing beyond a particular size. A request may move from a direct response to a paginated response. A database may select a different execution strategy for a larger workload.

Such boundaries can suggest useful cases without becoming additional product requirements.

Avoid mechanically applying the same collection of empty, negative, exceptionally large or malformed inputs to every operation. Select boundaries that affect the behavior being examined.

## Examine combinations and interactions

Separate cases can each pass while their combination fails. For example, try [a retry while another attempt is in progress](references/examples.md#combining-concurrency-and-retry). Establish that the sequence is permitted before using it as a counterexample.

## Treat state and history as part of the case

Consider the state in which an operation begins and the sequence of events that produced that state.

Examine repeated operations, transitions, interruptions, recovery, removal and recreation where the system supports them.

Consider whether [different histories](references/examples.md#a-cache-that-returns-stale-data-after-editing) that should produce equivalent behavior leave different internal state, retained information, pending work or externally observable consequences.

### An unchanged save followed by another edit

Suppose an authorized save is required to return the same receipt on retry, including when nothing changed.

1. At revision 12, Alice submits the current settings with a fresh key. The server accepts them unchanged, but Alice loses the response.
2. Bob changes the settings and commits revision 13.
3. Alice retries her original request with the original key.

Expect the unchanged receipt for 12. Read current state independently. Bob should still be the last editor at 13, with his settings intact. No second update should be published. Verify the observer saw Bob’s real change before relying on its silence. A fresh key against revision 12 should encounter a conflict. Using the old key for different input should encounter a key conflict. If the contract rejects unchanged saves, establish that expectation first.

A test run immediately after Alice's first submission cannot distinguish retained receipts from rereading current state. The same issue arises with [queues reached through different histories](references/examples.md#two-histories-of-a-circular-queue).

## Examine ordering, timing and intermediate behavior

Establish when an outcome must become observable and what may occur before, during and after the operation.

If a transfer should forward a partial result before the source closes, keep the source open while observing the receiver. Checking the final bytes after close misses unwanted buffering. See [the full transfer comparison](references/examples.md#observing-a-transfer-before-close).

Distinguish a sequence the system can produce from one made possible only by bypassing an established coordination guarantee.

Separate a change caused by another participant from a change caused by the passage of time when the two would expose different mistakes.

Establish that the operation reached the relevant point before changing the condition. A delay chosen in the hope that execution has progressed far enough may leave the important ordering untested.

Prefer an observable synchronization point, a controllable clock or another existing mechanism that makes the intended sequence reproducible. Preserve the coordination guarantees that make the sequence possible in the actual system.

A permission granted while a request waits can expose an outdated record lookup. A permission scheduled to begin during the same wait can expose an outdated decision time, even when the record is read correctly.

Exercise the distinction when both mistakes are credible. See [a permission that changes without a write](references/examples.md#a-permission-that-changes-without-a-write).

## Select controls that make observations interpretable

Choose a comparison according to the uncertainty it should resolve.

An ordinary baseline can establish existing behavior. A case where a relevant condition changes can expose a dependency. A case where an unrelated condition changes can establish whether the outcome remains appropriately stable.

Consider what each comparison is expected to reveal before interpreting its result.

Ask whether the control could change the result for a reason unrelated to the suspected problem. If so, isolate that difference when it matters or state which explanations remain possible.

Examine what else changes when constructing the comparison.

For a collection operation, changing both element type and contents confounds the comparison. See [isolating a string operation](references/examples.md#controlling-for-collection-type).

Restarting an application may clear a cache while also recreating connections, reloading configuration and discarding pending work.

When a comparison changes several relevant conditions simultaneously, limit the conclusion accordingly. Use further comparisons when distinguishing their effects matters to the decision.

## Examine whether a correction preserves neighboring behavior

When correcting an operation that incorrectly rejects a valid case, [examine relevant cases that must remain invalid](references/examples.md#a-correction-that-removes-necessary-validation).

[When introducing a preference](references/examples.md#an-exact-match-that-must-preserve-fallback-behavior), determine which alternatives must remain available when the preferred case does not apply.

[When changing a default](references/examples.md#a-configuration-option-that-appears-to-have-no-effect), examine explicit selections that should continue to override it.

For example, distinguish [an empty file from a malformed record](references/examples.md#empty-and-malformed-imports) before broadening exception handling.

A regression case that fails before a change and passes afterward may still admit a superficial correction. Consider what important mistake could continue to satisfy it.

A photo that needs a half-turn looks correct after either a clockwise or a counterclockwise half-turn. An asymmetric photo requiring a quarter-turn separates those implementations. Use independently specified corner positions to judge the result. Also check a correctly oriented image if the proposed correction could rotate it unnecessarily.

## Reduce failures while preserving their significance

Establish [which discrepancy the reproduction is intended to demonstrate](references/examples.md#a-failure-that-changes-during-reduction) before attempting to simplify it.

Keep the failure mechanism, significant input relationships and relevant execution conditions. A smaller failure may be a different bug. See [overflow versus an unrelated exception](references/examples.md#reducing-a-numerical-failure) and [a database query whose plan changes](references/examples.md#reducing-a-database-regression).

## Explore larger sets of cases deliberately

When generating inputs, examine [the distribution of cases](references/examples.md#generated-tests-dominated-by-trivial-inputs) that actually reach the behavior being tested.

Preserve meaningful relationships between generated values.

An application handling document revisions may require several operations to refer to the same document. Generating unrelated document identifiers for every operation could leave revision conflicts, repeated updates and obsolete responses entirely unexplored.

When appropriate, generate sequences of supported operations and observe the properties that should hold after relevant transitions.

Use a small exhaustive set where that is simpler than sampling. For a larger space, prioritize supported interactions and retain the sequence and starting state needed to reproduce a useful failure.

Avoid introducing additional testing infrastructure, dependencies or extensive generation strategies when a small number of carefully selected examples adequately resolves the uncertainty.

## Challenge assumptions beyond individual test cases

Consider a proposal to introduce [a shared export pipeline](references/examples.md#an-architectural-assumption-challenged-by-an-existing-consumer) on the grounds that every supported format requires page layout.

An existing plain-text exporter that extracts text without performing page layout challenges that premise.

The counterexample does not establish that the exporters have no common responsibilities. They may still share document retrieval, destination management or error handling.

Where a performance explanation depends on a particular operation, examine [a comparable workload](references/examples.md#a-performance-improvement-influenced-by-warm-up) in which the operation's contribution can be distinguished from other costs.

## Interpret what the cases establish

Determine whether an observed difference contradicts an established obligation, distinguishes competing explanations, exposes an unresolved requirement or reveals a problem in the case itself.

A reproduction that fails during setup leaves the behavior unexamined. A single genuine counterexample can disprove a guarantee without establishing the underlying cause or how often it fails.

Stop when the consequential uncertainty has been resolved with evidence proportionate to the task, or when the remaining uncertainty cannot reasonably be resolved within the authorized scope and available capabilities.

Avoid adding cases solely to increase test count, satisfy an arbitrary coverage target or demonstrate that further hypothetical failures can be imagined.
