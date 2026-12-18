# Counterexamples and Controls · supplementary examples

These worked examples use stated contracts and illustrative inputs. The first two adapt reported defects in pytest and SymPy. In each case, establish which conditions and obligations apply to the project before transferring the conclusion.

Choose a case by the question you need to resolve.

- [An exact match that must preserve fallback behavior](#an-exact-match-that-must-preserve-fallback-behavior)
- [A correction that removes necessary validation](#a-correction-that-removes-necessary-validation)
- [A cache that returns stale data after editing](#a-cache-that-returns-stale-data-after-editing)
- [A configuration option that appears to have no effect](#a-configuration-option-that-appears-to-have-no-effect)
- [A performance improvement influenced by warm-up](#a-performance-improvement-influenced-by-warm-up)
- [Generated tests dominated by trivial inputs](#generated-tests-dominated-by-trivial-inputs)
- [A failure that changes during reduction](#a-failure-that-changes-during-reduction)
- [An architectural assumption challenged by an existing consumer](#an-architectural-assumption-challenged-by-an-existing-consumer)
- [An intersection that appears sorted](#an-intersection-that-appears-sorted)
- [Combining concurrency and retry](#combining-concurrency-and-retry)
- [Two histories of a circular queue](#two-histories-of-a-circular-queue)
- [Observing a transfer before close](#observing-a-transfer-before-close)
- [Controlling for collection type](#controlling-for-collection-type)
- [Empty and malformed imports](#empty-and-malformed-imports)
- [Reducing a numerical failure](#reducing-a-numerical-failure)
- [Reducing a database regression](#reducing-a-database-regression)
- [A permission that changes without a write](#a-permission-that-changes-without-a-write)

## An exact match that must preserve fallback behavior

A warning recorder returns the first matching warning. A request for a parent category also matches warnings from its subclasses. The reported problem occurs when a child warning arrives before an exact match.

```python
class ParentWarning(Warning):
    pass


class ChildWarning(ParentWarning):
    pass
```

Suppose the contract gives an exact match priority while permitting a subclass when no exact match exists. Compare three plausible repairs with the original first-match behavior.

| Recorded in order | Requested | Expected | What the case exposes |
|---|---|---|---|
| Child, Parent | Parent | Parent | Returning the first compatible warning misses the exact match. |
| Parent, Child | Parent | Parent | Returning the last compatible warning also misses the exact match. |
| Child | Parent | Child | Requiring exact equality removes the fallback. |
| UserWarning | Warning | UserWarning | An existing caller asking for a generic warning still needs the fallback. |
| Unrelated warning | Parent | The established missing-match outcome | Returning any available warning would be too permissive. |

Use an unrelated category outside the parent hierarchy in the last case. Confirm that the warning was recorded before examining which one is retrieved. If retrieval removes a warning, also check which warning remains when the caller depends on that distinction.

A recorder that deliberately supports only exact categories has a different obligation. A failing subclass example would then expose a mistaken expectation in the review.

## A correction that removes necessary validation

A geometry library incorrectly rejects a point with real coordinates when automatic evaluation is disabled. A candidate skips coordinate validation entirely in that mode.

Start with the reported case, then vary the coordinate while keeping evaluation disabled. Compare both inputs in ordinary mode as well. Here `I` denotes the imaginary unit.

| Coordinates | Evaluation enabled | Evaluation disabled |
|---|---|---|
| `(1, 2)` | Accept | Accept |
| `(1, I)` | Reject | Reject |

The ordinary-mode rejection establishes a useful comparison. The requirement that a Euclidean point cannot have a numeric imaginary coordinate applies in both modes. The candidate now accepts the valid point but also accepts the invalid one when evaluation is disabled.

Use a known numeric imaginary value. A symbolic expression whose real or imaginary status is unknown introduces a separate question about what the library can establish at construction time.

If a different interface deliberately defers validation until a later operation, identify the point at which the restriction must be enforced. Requiring rejection during construction could exclude a legitimate implementation.

## A cache that returns stale data after editing

A successful edit must be visible to the next ordinary read of the same document. The cache expires entries after five minutes. A test that reads only after expiration can pass even if the edit never updates or invalidates the cached record.

Start each comparison with a fresh fixture containing document A titled “Draft” and document B titled “Notes”. Warm A's cache through the normal read operation. Confirm that the value is present before editing if the explanation depends on a cache hit.

| Action after setup | Observation | What it helps establish |
|---|---|---|
| Read A again without editing | “Draft” | An unchanged record still reads correctly. |
| Save A as “Published” and immediately read A | “Published” | The edit becomes visible before expiration. |
| Save B as “Revised” and immediately read A | “Draft” | Editing B leaves A's contents unchanged. |
| Save A as “Published” and read A only after expiration | “Published” | Expiration can conceal a missing update. |
| Save A through another supported editor and immediately read A | The new title, if the same guarantee applies | Freshness may depend on the entry point. |

Wait for the promised save acknowledgment before reading. Hold expiration constant for the immediate checks. Use a controllable clock if the project already provides one.

If only the immediate read is stale, inspect where the consumer obtained its value. A stale local view and a stale server response can look identical. Compare the returned record with the displayed one before attributing the result to the cache.

A correct title for A after editing B tells us nothing about whether A was fetched again. If avoiding unnecessary requests is also required, observe the requests separately.

## A configuration option that appears to have no effect

An application chooses an export directory at startup. A command-line override takes precedence over a settings file, which takes precedence over the default. The exporter keeps the selected path for its lifetime.

A test that sets the directory to the default cannot reveal an ignored setting. Give each source a distinguishable value.

| File setting | Command-line override | Process | Expected destination |
|---|---|---|---|
| Absent | Absent | New | `exports/` |
| `archive/` | Absent | New | `archive/` |
| `archive/` | `temporary/` | New | `temporary/` |
| Changed from `archive/` to `revised/` | Absent | Existing | `archive/` |
| `revised/` | Absent | New | `revised/` |

Keep the working directory, output filename and permissions equivalent. Check where the file actually appears. If the stored setting changes but the destination does not, compare the value read from the file with the resolved startup value and the value held by the exporter.

If restarting both reloads the file and removes an override, the changed destination has two plausible explanations. Restart with the same override first, then compare an otherwise equivalent launch without it.

A project promising live updates needs a different fourth expectation. Establish when a changed value applies to new exports and whether an export already in progress keeps its original destination.

## A performance improvement influenced by warm-up

An agent measures an indexing operation before and after a change. The first run takes 8.2 seconds. The second takes 1.6 seconds. The first also created an index that the second could reuse.

Compare both implementations under corresponding starting conditions. These figures are illustrative.

| Implementation | No existing index | Reusable index |
|---|---:|---:|
| Original | 8.2 s | 1.7 s |
| Revised | 8.0 s | 1.6 s |

The original comparison mixed the change in implementation with a change in starting state. The matched observations differ by 0.2 seconds and 0.1 seconds respectively. One observation per condition cannot establish whether those smaller differences are repeatable.

Use the same document corpus and measurement boundaries. Check the index contents and query results so that skipping required work cannot masquerade as an improvement. Prepare equivalent index states independently. Alternate execution order where appropriate and repeat enough to assess ordinary variation.

An absent index does not establish a cold filesystem cache. If both may matter, record which state was actually controlled. Compare them separately when feasible or limit the conclusion to the observed configurations.

For a first-use complaint, preserve the workload without an existing index. For a complaint about reopening a collection, retain the reusable index and the corresponding update history.

## Generated tests dominated by trivial inputs

An operation inserts a value into an ascending collection while preserving order and every occurrence. A generator creates arbitrary lists and discards those that are unsorted. Empty and single-element lists always satisfy that filter. Longer lists are much less likely to survive it.

Count the lengths and insertion positions of the cases actually exercised. If the accepted examples rarely contain a middle position or duplicate values, construct sorted input directly and choose the inserted value relative to its contents.

| Starting values | Insert | Expected result |
|---|---:|---|
| `[10, 20, 30]` | 5 | `[5, 10, 20, 30]` |
| `[10, 20, 30]` | 15 | `[10, 15, 20, 30]` |
| `[10, 20, 30]` | 30 | `[10, 20, 30, 30]` |
| `[10, 20, 30]` | 40 | `[10, 20, 30, 40]` |

An implementation that always appends passes the final two rows. One that converts the collection to a set before sorting loses the repeated 30. If the position among equal keys matters, use distinct records sharing a key so their relative positions are observable. Plain integers cannot show which 30 came first.

The same issue appears in revision processing. A generator that assigns a fresh document ID to every update may never exercise a conflict. Reuse an existing ID with a newer revision, the same revision and an older one. Retain a different ID as a control for isolation between documents.

## A failure that changes during reduction

A CSV importer accepts quoted multiline records but loses a trailing empty field on one of them. The file has three columns. A trailing comma on the first data record denotes a present, empty third field.

```csv
id,address,note
1,"North
Road",
2,West,OK
```

The first data record should contain three fields. The importer returns only two. A reduction that accepts any failure might stop at this input.

```csv
id,address,note
1,"North
```

The quote is unterminated. A strict parser can reject this input before any record reaches the importer. That rejection does not reproduce the loss of information in a valid record.

For the original failure, retain a file accepted by the agreed format, a successful import and the first record with its third field missing. Compare it with a single-line address and the same trailing empty field. Separately keep the multiline address and supply a nonempty note. These comparisons help distinguish a general trailing-field problem from an interaction with multiline parsing.

Try removing the second record. If the discrepancy disappears, check whether the importer handles a record differently at the end of the stream. If the original also crossed a buffer boundary, preserve the relevant chunk sizes and split position. Keep the original fixture available for replay after the correction.

## An architectural assumption challenged by an existing consumer

A proposed shared export pipeline requires every exporter to resolve fonts, calculate page layout and render pages. The justification is that all current formats need those stages.

Examine one representative document through each supported exporter. Suppose the existing responsibilities are as follows.

| Responsibility | PDF | Image | Plain text |
|---|---|---|---|
| Retrieve document | Yes | Yes | Yes |
| Resolve visual fonts | Yes | Yes | No |
| Calculate graphical layout | Yes | Yes | No |
| Produce destination data | Yes | Yes | Yes |
| Write output | Yes | Yes | Yes |

The plain-text exporter extracts the document's text directly. An existing headless workflow exports text without access to the font service. Requiring layout for every export would introduce a dependency into that workflow.

Consider changing the page margins while leaving the document text intact. Under the established plain-text contract, that change should leave the exported text unchanged. A change to the text itself should appear in all three exports. If the claim concerns the dependency, inspect whether the text path can still run with the font service unavailable. Identical output alone cannot establish that the dependency is absent.

The counterexample challenges mandatory layout. Retrieval, destination handling and error reporting may still justify shared behavior.

If the text format instead promises to reproduce visual page breaks and line wrapping, layout may be essential. Revisit the premise against the actual format contract before recommending a different design.

## An intersection that appears sorted

Consider a function intended to return the unique common elements of two collections in ascending order, adapted from an AI-generated implementation examined in the EvalPlus research.

```python
def common(first, second):
    shared = list(set(first).intersection(second))
    shared.sort()

    return list(set(shared))
```

The function sorts the common elements and subsequently converts them into a representation that does not guarantee their ordering.

Several ordinary examples may produce the expected result.

```python
assert common([5, 3, 2, 8], [3, 2]) == [2, 3]

assert common([4, 3, 2, 8], [3, 2, 4]) == [2, 3, 4]

assert common([4, 3, 2, 8], []) == []
```

Other values can expose the loss of ordering.

```python
assert common([8, 1], [8, 1]) == [1, 8]
```

In an execution where the final set yields `8` before `1`, this assertion fails.

The required result comes from the ascending-order contract. The particular iteration order of an intermediate set is an implementation detail and may vary between environments.

An example that happens to produce ascending set iteration does not establish that ordering is preserved generally.

Choose inputs that exercise the distinction under examination. If a defect depends on an incidental ordering that varies across environments, examine the governing property across suitable inputs and preserve the conditions under which the failure was observed.

## Combining concurrency and retry

Consider an event processor that must prevent an event from being processed successfully more than once while permitting a failed attempt to be retried.

An implementation records successful events and keeps track of processing attempts currently in progress.

When another delivery of the same event arrives, it waits for the ongoing attempt. If that attempt succeeds, the waiting caller receives a duplicate result. If it fails, the waiting caller starts another attempt.

The following sequence appears to establish correct retry behavior.

```text
Caller A starts processing an event.
Caller B arrives and waits.

A fails.
B starts another attempt.
B succeeds.
```

Exactly one attempt succeeds.

Now consider another supported delivery of the same event while the first attempt remains pending.

```text
Caller A starts processing an event.
Caller B arrives and waits.
Caller C arrives and waits.

A fails.
B starts another attempt.
C starts another attempt.

B succeeds.
C succeeds.
```

The waiting callers independently react to the same failure. Both initiate processing without coordinating their new attempts.

In the implementation examined, the following combinations produced these results when subsequent handler attempts were allowed to succeed.

| Deliveries | Relationship | First attempt | Successful executions |
|---:|---|---|---:|
| 2 | Sequential | Succeeds | 1 |
| 2 | Sequential | Fails | 1 |
| 2 | Overlapping | Succeeds | 1 |
| 2 | Overlapping | Fails | 1 |
| 3 | Sequential | Succeeds | 1 |
| 3 | Sequential | Fails | 1 |
| 3 | Overlapping | Succeeds | 1 |
| 3 | Overlapping | Fails | 2 |

The failure requires the interaction between multiple waiting callers, overlapping delivery and failure of the initial attempt.

The following comparisons help establish the significance of those conditions.

| Change to the failing case | Observation |
|---|---|
| Reduce deliveries from three to two | Only one attempt succeeds. |
| Deliver the same events sequentially | Only one attempt succeeds. |
| Allow the first attempt to succeed | Only one attempt succeeds. |

Changing one condition at a time around the failing case helps isolate the interaction.

Starting from an ordinary successful case and varying each condition separately could miss it entirely. Even examining every pair of values can leave a consequential combination of three conditions unexplored.

The governing requirement permits examining the number of successful executions independently of whether waiting callers should receive the original error or initiate a coordinated retry. Establish any additional retry policy separately.

When constructing interaction cases, distinguish combinations the system supports from combinations prevented by its interfaces, configuration or invariants.

Use exhaustive examination when the relevant set of supported combinations is sufficiently small. For larger spaces, prioritize combinations justified by shared state, governing rules, credible failure mechanisms and consequences.

## Two histories of a circular queue

Consider a circular queue, adapted from John Hughes's account of testing queue implementations with QuickCheck.

The queue has a usable capacity of two elements and uses three internal positions. A read position identifies the next element to remove. A write position identifies where the next element will be inserted.

Suppose the implementation calculates its current size using the absolute difference between those positions.

```typescript
function size(readIndex: number, writeIndex: number): number {
    return Math.abs(writeIndex - readIndex);
}
```

The following operations leave two elements in the queue.

```text
Insert B.
Insert C.
```

The read position is zero and the write position is two. The calculated size is two.

Now reach the same logical contents through another valid sequence.

```text
Insert A.
Insert B.
Remove A.
Insert C.
```

The write position wraps around to zero. The read position is one.

| History | Logical contents | Read position | Write position | Reported size |
|---|---|---:|---:|---:|
| Insert B, C | B, C | 0 | 2 | 2 |
| Insert A, B, remove A, insert C | B, C | 1 | 0 | 1 |

The queue contains the same two elements in the same order. Its size must agree across both histories.

The second history exposes an incorrect calculation that directly constructing a queue containing two elements could fail to reveal.

Consider comparable circumstances in application software.

An empty shopping cart created from scratch and one emptied after applying a promotion may retain different state. A document returned to its original contents through undo may retain information absent from a freshly loaded document. An interrupted and resumed transfer may retain previously acknowledged work.

Determine which properties must agree and which differences the system deliberately preserves.

Use supported operations to establish the state when constructing it directly would bypass an important transition, validation or effect.

When the relevant behavior depends only on the current state and that state can be represented faithfully, direct construction may provide a simpler and more appropriate case.

## Observing a transfer before close

Consider a transfer operation required to forward available data while the source remains open.

The following sequence establishes that the complete input eventually reaches the destination.

```text
Write four bytes to the source.
Close the source.
Wait for copying to complete.
Inspect the destination.
```

An implementation that forwards data as it becomes available and an implementation that buffers everything until the source closes can both satisfy that check.

Examine the destination before closing the source.

```text
Start the transfer.
Write four bytes to the source.
Keep the source open.
Allow the transfer to process the available data.
Inspect the destination.
Close the source and verify completion.
```

The two observation points establish different properties.

| Observation | Forwards available data | Buffers until closure |
|---|---|---|
| Data reaches the destination while the source remains open | Yes | No |
| Complete data reaches the destination after closure | Yes | Yes |

The first observation distinguishes the required streaming behavior. The final observation establishes eventual delivery.

Determine what establishes that the transfer has had an opportunity to process the supplied data. Observing an empty destination before the transfer has run would leave the conclusion unresolved.

Where practical, establish consequential ordering through observable events, controllable dependencies, synchronization points, recorded inputs or other mechanisms appropriate to the project.

For example, when examining upload progress, acknowledge one chunk and keep the remaining transfer pending while inspecting the resulting progress.

Avoid relying on an arbitrary delay to establish that a particular operation has started, completed or reached an intermediate state.

When investigating behavior that genuinely depends on elapsed time, preserve the relevant clock, timing conditions and measurement uncertainty.

Distinguish a sequence the system can produce from one made possible only by bypassing an established coordination guarantee.

## Controlling for collection type

Consider a reported problem involving a string operation on a collection of values, adapted from a pandas issue.

A collection containing text and missing values accepts a string search.

```python
with_text = pd.Series(["test", None, None])

with_text.str.contains("t", na=False)
```

A collection containing only missing numerical values may be inferred as a floating-point collection.

```python
without_text = pd.Series([float("nan"), float("nan")])

without_text.str.contains("t", na=False)
```

In the affected circumstances, the second operation fails when accessing the string interface.

It would be premature to conclude that the search operation incorrectly handles collections containing only missing values.

Removing the last string also changed the inferred representation.

Construct a comparison that preserves the intended string representation.

```python
with_text = pd.Series(
    ["test", None, None],
    dtype="string",
)

without_text = pd.Series(
    [None, None, None],
    dtype="string",
)
```

Compare the two string collections to examine the effect of missingness while holding the intended representation constant.

Then compare the entirely missing values with an equivalent collection constructed using numerical type inference to examine the effect of representation selection.

| Case | Contents | Representation |
|---|---|---|
| A | Text and missing values | Explicit string |
| B | Only missing values | Explicit string |
| C | Only missing values | Inferred floating-point |

The comparison between A and B examines whether the presence of text changes the relevant behavior within a string collection.

The comparison between B and C examines what happens when the same absence of text is represented differently.

A library may correctly reject string operations on a numerical collection while an application using that library still fails its obligation to handle an optional text column.

Establish which behavior is being examined and where the relevant expectation applies.

Consider comparable changes in initialization, cached state, selected implementations, environment, dependencies and execution paths.

## Empty and malformed imports

Suppose an importer must return an empty collection for an empty file while continuing to reject malformed nonempty records.

The original implementation raises a parsing exception for empty input.

A regression test captures the reported problem.

```python
def test_empty_file():
    assert import_records("") == []
```

One implementation handles empty input explicitly.

```python
def import_records(text):
    if not text:
        return []

    return parse_records(text)
```

Another implementation suppresses parsing errors generally.

```python
def import_records(text):
    try:
        return parse_records(text)
    except ParseError:
        return []
```

Both can satisfy the new regression test.

The second implementation can silently treat malformed records as an empty file.

Select cases that expose the difference between the intended correction and plausible alternatives.

| Candidate behavior | Empty file | Valid record | Malformed nonempty record |
|---|---|---|---|
| Original implementation | Fail | Pass | Pass |
| Always return an empty collection | Pass | Fail | Fail |
| Suppress every parsing exception | Pass | Pass | Fail |
| Handle empty input while preserving validation | Pass | Pass | Pass |

The valid record distinguishes useful parsing from an implementation that always returns an empty result.

The malformed record distinguishes handling empty input from suppressing failures generally.

The expected rejection of malformed records must come from the established import behavior.

## Reducing a numerical failure

Consider a numerical operation intended to calculate the mean of a nonempty collection of finite values.

```python
def mean(values):
    return sum(values) / len(values)
```

A relevant property may be expressed as follows.

```python
assert min(values) <= mean(values) <= max(values)
```

For sufficiently large finite values, an intermediate sum can overflow even though the mathematical mean remains representable.

```python
values = [1e308, 1e308]
```

Suppose a reduction procedure accepts any execution that fails.

It may eventually produce an empty collection.

```python
values = []
```

The test now fails while obtaining the minimum of an empty collection, before it can examine the numerical property.

The smaller example has lost the original discrepancy and violated the stated precondition.

Preserve unrelated failures separately when they warrant investigation. Avoid treating them as successful reductions of the original case.

## Reducing a database regression

Consider a historical SQLite regression involving a query that joined records with their corresponding addresses and selected records with missing dates.

Every record in the original dataset had a matching address containing a date. The expected result was empty.

The affected SQLite version returned every record under a particular query optimization.

Reducing the number of records could cause the query planner to select a different strategy, making the failure disappear.

The reduced reproduction preserved the planner statistics that influenced the selection of the affected optimization while using a substantially smaller dataset.

It also contained both matching and unmatched records, allowing the result to be checked against a known expectation.

The investigation compared the affected query with an equivalent query that avoided the relevant index usage and with the original query executed while the optimization was disabled.

The comparisons helped isolate the conditions under which the result became incorrect. The repair was subsequently checked against the original workload.

Disabling an optimization can help establish its involvement. That observation alone does not determine the underlying defect or justify permanently disabling the optimization.

Preserve relevant data relationships, history, execution paths, environmental conditions and scale when simplifying a reproduction.

Distinguish a reduced case that no longer triggers the original behavior from evidence that the defect has been corrected.

### Preserve representative impact

The smallest failing example may differ from the example that best communicates the significance of a problem.

A workload originally taking several seconds may be reduced to one that barely exceeds a performance threshold. The reduced example may be less reliable under ordinary measurement variation and may conceal the impact experienced by users.

Preserve the original representative occurrence when the reduced example no longer communicates the observed impact, reproduces the failure reliably or establishes behavior under the relevant operating conditions.

Where appropriate, use a reduced case to investigate the mechanism and a representative case to verify the resulting correction.

## A permission that changes without a write

A service requires additional authentication when a user holds an active administrative role at the instant a new session is issued. The policy uses the service's authoritative time. Assume the user has no other role that independently requires additional authentication.

A sign-in request waits while another transaction holds the relevant user record.

Consider two possible mistakes.

- The service reads the user's roles before waiting.
- The service reads the roles after waiting but evaluates them against a time captured before the wait.

A test that commits a newly granted role during the wait may detect the first mistake while allowing the second to survive.

| Case | Condition during the wait | Expected decision under the stated rule |
|---|---|---|
| Existing role remains active | No change | Additional authentication required |
| Existing role remains inactive | No change | Additional authentication unnecessary |
| Role is granted | A writer commits a currently effective grant | Additional authentication required |
| Scheduled role begins | Time advances without a record change | Additional authentication required |
| Scheduled role ends | Time advances without a record change | Additional authentication unnecessary |

Establish that the request is waiting at the relevant point. For the scheduled cases, confirm the initial condition, advance the clock that governs the policy and release the wait without editing the role.

Where practical, exercise the test against an implementation that captures the decision time too early. Confirm that the scheduled cases fail because of the incorrect decision.

If the policy deliberately applies at the beginning of a request, derive the expected decisions from that policy instead.

Avoid reproducing this entire table for every operation. Select the cases that distinguish the mistakes relevant to the behavior under examination.
