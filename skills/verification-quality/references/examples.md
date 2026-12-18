# Verification Quality · supplementary examples

These worked cases use illustrative projects. The behavior of a runner, storage system or dependency depends on the version and configuration under examination. Choose the comparison that can settle the actual claim.

Choose a case by the question you need to resolve.

- [A release package tested through the source checkout](#a-release-package-tested-through-the-source-checkout)
- [A test suite omitted from continuous integration](#a-test-suite-omitted-from-continuous-integration)
- [An asynchronous assertion that never establishes completion](#an-asynchronous-assertion-that-never-establishes-completion)
- [A mock that replaces the behavior under examination](#a-mock-that-replaces-the-behavior-under-examination)
- [A migration that weakens its own verification](#a-migration-that-weakens-its-own-verification)
- [An intermittent failure that passes in isolation](#an-intermittent-failure-that-passes-in-isolation)
- [A benchmark measuring less work than intended](#a-benchmark-measuring-less-work-than-intended)
- [A user-facing operation verified only through appearance](#a-user-facing-operation-verified-only-through-appearance)
- [Saving across a restart](#saving-across-a-restart)
- [Parallel subtests and captured values](#parallel-subtests-and-captured-values)
- [When a pipeline hides a failure](#when-a-pipeline-hides-a-failure)
- [Which records were exported](#which-records-were-exported)
- [When whitespace matters](#when-whitespace-matters)
- [A transaction supplied by the test](#a-transaction-supplied-by-the-test)
- [What the notification double establishes](#what-the-notification-double-establishes)
- [Rejecting the right input](#rejecting-the-right-input)
- [Detecting an unwanted write](#detecting-an-unwanted-write)
- [When an assertion runs too early](#when-an-assertion-runs-too-early)
- [An archive that only looks complete](#an-archive-that-only-looks-complete)
- [Checking a storage migration](#checking-a-storage-migration)
- [Sorting a changing workload](#sorting-a-changing-workload)
- [A clock-skew test that fails before the operation begins](#a-clock-skew-test-that-fails-before-the-operation-begins)

## A release package tested through the source checkout

A report renderer reads an invoice template relative to its package. The source checkout contains both files.

```text
src/reports/renderer.py
src/reports/templates/invoice.html
```

A packaging change omits the template from the distribution. The release job builds and installs the package, then runs tests from the checkout. The renderer test passes.

Find out what the test process loaded. For a Python project, a diagnostic inside the process can show both the module location and the resource the package exposes.

```python
from importlib.resources import files
import reports.renderer as renderer

print(renderer.__file__)
print(files("reports").joinpath("templates", "invoice.html").is_file())
```

Suppose the module path points into the checkout. The successful render then establishes that the local copy can use its template. Installing the package earlier in the job did not determine which copy the test imported.

Inspect the built archive and exercise the release artifact with the checkout absent from the import path. Use a known invoice and check a value that the template must render. If the archive lacks the template, correct the packaging and rerun that consumer check on the rebuilt artifact. If the template is present but rendering fails, investigate resource lookup before changing the package contents.

A change confined to rounding an invoice line may already be adequately examined by a focused calculation test. Build and install the distribution when packaging or the deployed path is part of the uncertainty.

## A test suite omitted from continuous integration

A shared runner discovers packages through a build target. A contributor adds a regression test to Export and runs the shared command. The command succeeds.

| Package | Test files | Test target present | Executed |
|---|---:|---|---|
| Documents | 12 | Yes | Yes |
| Search | 8 | Yes | Yes |
| Export | 7 | No | No |
| Import | 3 | No | No |

The successful runs of Documents and Search satisfy a global check that some tests ran. Even the expected total can be misleading if another package runs twice. File counts alone cannot establish how many cases were selected.

Look for the Export package and the named regression case in the report for the relevant revision and configuration. If they are absent, compare what direct invocation discovers with what the shared command selects. A listing establishes discovery. A completed case with its result establishes more.

Suppose the direct invocation detects the original failure and passes after the correction. That supports the correction in the direct run. If ordinary CI must protect it, restore the package's existing registration mechanism and confirm that the shared run reaches the same case. When the task includes repairing the runner, a controlled failure can establish whether the job reflects a failing Export case.

If the current job intentionally selects only Search, the absence of Export is expected. Find the job responsible for Export or report the narrower scope. Do not expand an unrelated job merely to raise its count.

## An asynchronous assertion that never establishes completion

A thumbnail test starts work and schedules an assertion.

```typescript
test("generates a thumbnail", () => {
    generateThumbnail(image).then(result => {
        expect(result.width).toBe(160);
    });
});
```

The test function returns before it gives the runner anything to await. A callback that never executes can leave the test looking successful. A late exception may be reported outside the case that caused it.

If the returned promise resolves to the completed thumbnail, await that promise in the test. A controlled result with width 320 should then fail the assertion. A result with width 160 should pass.

Now suppose the application queues thumbnail generation. The original promise resolves to a job receipt. The worker produces the image later.

```typescript
const job = await enqueueThumbnail(image);
await jobs.waitForCompletion(job.id);
const thumbnail = await readThumbnail(job.output);
expect(thumbnail.width).toBe(160);
```

This example assumes the job exposes an output location and completion indicates that the result can be read. Use an isolated destination or identify the output belonging to this job. An earlier thumbnail at the same path could otherwise supply the expected width.

For a submission-only interface, a check of the accepted request and job identity may be sufficient. For a completion guarantee, also establish what happens if the worker fails or never finishes. A timeout bounds the wait. Its expiration alone does not identify why the result was unavailable.

## A mock that replaces the behavior under examination

A document search promises case-insensitive title matching. The repository owns the database query. The service passes the query through and returns the records it receives.

```typescript
repository.search.mockResolvedValue([
    { title: "Quarterly Report" }
]);

const results = await search("quarterly report");

expect(results).toHaveLength(1);
```

The fixture supplies the match before the query runs. Even a repository whose real query compares titles case-sensitively could satisfy this test.

If the claim concerns forwarding the query, observe the argument received by the repository. If it concerns handling a returned record, check which record the service returned. The length alone would also accept an unrelated title.

To examine matching, exercise the query against a database with the relevant comparison behavior. Store “Quarterly Report” and “Annual Report”. Search for “quarterly report” and check the returned identity. Compare the exact spelling as a control. An in-memory replacement whose comparison rules differ from the supported database can conceal the discrepancy in either direction.

A separate task requires the service to retain the previous results and display an error when the repository is unavailable. A controlled repository failure is useful here. Establish a previous result, reject the next request, wait for the service to handle it and inspect both the retained result and the error. This verifies the response to an outage without needing to disrupt a live service.

## A migration that weakens its own verification

A storage migration replaces numeric revisions with opaque tokens. The new save operation returns a success receipt. During the migration the previous read-back tests are replaced with a receipt check.

| Earlier obligation or expectation | Revised check | Question to resolve |
|---|---|---|
| Save reports success | Retained | What does the receipt guarantee? |
| Contents survive reopening | Omitted | Does another consumer read the saved contents? |
| Metadata survives persistence | Omitted | Would a missing title be detected? |
| Conflicting edits are rejected | Omitted | Can an older client overwrite a newer edit? |
| Revision equals a particular integer | Removed | Does the approved token contract still promise an integer? |

Use a document with a distinctive title and contents. Save it, reopen it through the supported consumer and compare both fields. To examine conflict handling, let two clients read the same version. Save a change through the first and submit an edit from the second with the earlier token. Check both the rejection and that the first client's content remains intact.

Suppose the replacement returns success but drops the title. The receipt check passes. The old title comparison and the new independent read both expose the loss. This comparison explains which protection disappeared when the test became green.

The exact revision number may legitimately disappear with the accepted representation change. If an existing integration suite already covers persistence and conflict handling, confirm that it still runs against the replacement. Duplicating those checks in the receipt test adds little.

## An intermittent failure that passes in isolation

Two toolbar tests share a settings object. The initial setting selects a height of 48.

```python
def test_enable_compact_mode():
    settings.compact_mode = True
    assert render_toolbar().height == 32


def test_default_toolbar():
    assert render_toolbar().height == 48
```

With a fresh initial state for each row, compare execution orders.

| Execution | Result |
|---|---|
| Default toolbar alone | Pass |
| Compact mode followed by default toolbar | Fail |
| Default toolbar followed by compact mode | Pass |
| Both tests with isolated settings | Pass |

Inspect the setting immediately before the failing observation. If the earlier test leaves compact mode enabled and restoring the original setting removes the dependency, isolate the settings for tests of independent starting states. Recheck the previously failing order and the full relevant suite.

A different requirement asks whether a user's preference survives closing and reopening the application. Clearing the preference between those steps would remove the very state being verified. Arrange isolation between scenarios while preserving continuity inside that scenario.

An independently recorded dependency outage calls for a different investigation. Check whether the failed run reached the toolbar at all. A later successful run can establish behavior after service recovery. Keep the earlier evidence until its relevance has been resolved.

## A benchmark measuring less work than intended

A document processor previously returned a completed index. Its replacement returns a job identifier as soon as the worker accepts the request. A benchmark still stops the timer when the initial call returns.

Suppose the following timings come from equivalent synthetic inputs.

| Observation | Original | Replacement |
|---|---:|---:|
| Initial call returns | 800 ms | 20 ms |
| Complete index becomes searchable | 800 ms | 920 ms |

The new call returns 780 ms sooner. The searchable result arrives 120 ms later. Both observations may matter. A claim about faster submission can be supported while a claim about earlier search availability is contradicted.

To measure time to availability, use a fresh destination and observe when the consumer can find the expected entries. Check the contents, including an entry near the end of the document. An empty index or a result from a previous iteration can appear ready early.

For an in-process computation, verify that the benchmark harness prevents elimination of unused work where the compiler can optimize it away. If an iteration mutates its input, restore an equivalent starting state. Include that preparation in the timed interval when it belongs to the user's operation. Otherwise measure it separately.

The numbers illustrate different measurement boundaries. Repeated comparable observations would be needed to estimate a typical improvement or regression.

## A user-facing operation verified only through appearance

A user reports that Save is unavailable after editing a document. The revised screen shows a button with the enabled style. The task determines what that observation can settle.

| Observation | Evidence supplied |
|---|---|
| Screenshot after editing | Appearance under the captured conditions |
| Activation through the intended control | Whether the control responds |
| Submission at the application boundary | Which document and contents were submitted |
| Independent read after completion | Whether the result reached the relevant reader |
| Reopening through the intended lifecycle | Whether the examined result survives that lifecycle |

Suppose the shared save logic passes its tests and the button looks enabled on both desktop platforms. On one platform a transparent overlay still intercepts pointer input. Calling the save handler directly bypasses the problem.

Enter a distinctive edit and activate the actual control using the affected input method. If no submission occurs, compare the ordinary keyboard shortcut where supported. A successful shortcut narrows the investigation toward the activation path. It does not by itself identify an overlay. Inspect which element receives the pointer event before assigning the cause.

If the task only concerns the button's alignment, visual inspection at the affected size may settle it. If the task concerns restoration after restart, a screenshot of a success message leaves that obligation open. Exercise the relevant path where authorized and distinguish each platform actually examined.

## Saving across a restart

Consider an application that must preserve a document's contents after the user saves it and reopens the application.

```typescript
test("saves a document", async () => {
    const document = createDocument("Report");

    document.content = "Quarterly results";

    await repository.save(document);

    expect(document.content).toBe("Quarterly results");
});
```

The test examines a value assigned before the save operation.

Replacing the save implementation with an operation that performs no work could leave the test passing.

The assertion establishes that the supplied object's contents remain available in memory. It provides little evidence that the document was persisted.

A more appropriate observation might retrieve the document through a newly opened repository.

```typescript
test("saved contents survive reopening", async () => {
    const repository = await openRepository(storagePath);
    const document = createDocument("Report");

    document.content = "Quarterly results";

    await repository.save(document);
    await repository.close();

    const reopened = await openRepository(storagePath);
    const saved = await reopened.find(document.id);

    expect(saved.content).toBe("Quarterly results");

    await reopened.close();
});
```

Establish whether reopening the repository retrieves persisted information or continues to use shared in-memory state.

An orderly close may also complete pending writes. If the requirement concerns what is available immediately after saving, examine that point separately.

If the obligation concerns surviving process termination, interrupted writes or application-level restoration, determine whether the repository-level check establishes the relevant behavior or whether further evidence is required.

A focused test of the in-memory update may remain useful alongside verification of persistence.

## Parallel subtests and captured values

Consider a historical example involving parallel subtests in Go.

```go
values := []int{1, 2, 4, 6}

for _, value := range values {
    t.Run("even", func(t *testing.T) {
        t.Parallel()

        if value%2 != 0 {
            t.Fatal("unexpected odd value")
        }
    })
}
```

Under the older Go loop-variable semantics, each closure could refer to the same loop variable.

The parallel subtests resume after the loop completes. At that point, the variable contains its final value.

```text
Intended inputs:  1, 2, 4, 6
Examined inputs:  6, 6, 6, 6
```

Four subtests execute successfully even though one of the intended inputs is odd.

If the original collection instead contains `0, 2, 4, 6`, all four intended inputs satisfy the condition. The defective verification still examines only the final value.

A correct overall result can therefore conceal missing examination of the individual cases.

Go introduced different semantics for loop-declared variables in packages using the newer language version beginning with Go 1.22. Determine which semantics apply before diagnosing this particular implementation.

Examine comparable situations involving shared mutable fixtures, deferred callbacks, parameterized tests, generated registrations and reused objects.

Establish which values and conditions actually reach the operation and its consequential assertions.

## When a pipeline hides a failure

Consider a verification command that records its output through a shell pipeline.

```bash
make test 2>&1 | tee test-output.txt
```

Under Bash's ordinary pipeline behavior without `pipefail`, the pipeline's exit status comes from the last command.

The logging command may succeed even when the test runner fails.

| Test runner | Logging command | Reported pipeline status |
|---|---|---|
| Success | Success | Success |
| Failure | Success | Success |

The underlying failure remains visible in the output while the surrounding automation reports success.

Where the script uses Bash and the intended behavior is to propagate a failure from the pipeline, the appropriate configuration may include:

```bash
set -o pipefail

make test 2>&1 | tee test-output.txt
```

Establish the behavior of the shell and execution environment actually used. Other shells, wrappers and automation systems may provide different mechanisms for preserving results.

Where appropriate, use a known successful and unsuccessful command to establish whether the surrounding mechanism distinguishes their outcomes.

Correcting failure propagation and correcting the underlying test failure are separate responsibilities.

After repairing the pipeline, a previously successful job may correctly report a failure. Examine that failure according to the original task.

Apply the same reasoning to scripts that catch exceptions, ignore exit codes, permit missing checks, aggregate partial results or conditionally exclude jobs.

## Which records were exported

Consider an export operation required to produce exactly two records in a specified order.

```python
expected = ["A", "B"]

actual = export_records(records)

for received, wanted in zip(actual, expected):
    assert received == wanted
```

Ordinary Python `zip` stops when the shortest input is exhausted.

An empty result avoids every assertion. A truncated result can satisfy every comparison that occurs. Additional records can remain unexamined.

| Actual result | Comparisons performed | Check result |
|---|---:|---|
| `["A", "B"]` | 2 | Pass |
| `[]` | 0 | Pass |
| `["A"]` | 1 | Pass |
| `["A", "B", "B"]` | 2 | Pass |
| `["A", "X"]` | 2 | Fail |

The check can detect incorrect values among the records it compares. It cannot establish that the complete result was produced.

When the operation returns a list and exact sequence equality is required, a simpler comparison establishes the relevant properties.

```python
assert actual == ["A", "B"]
```

If ordering is unrestricted, choose a comparison that preserves the required identities and multiplicities while permitting legitimate variation.

Consider a similar assertion.

```typescript
expect(results.every(record => record.active)).toBe(true);
```

An empty collection satisfies this condition.

That may be appropriate when the claim concerns the exclusion of inactive records. It provides insufficient evidence that known active records were returned.

Determine whether the contract requires inclusion, exclusion or both.

## When whitespace matters

Consider a formatting change adapted from a jsoup implementation.

The requested behavior concerns the placement and indentation of elements in formatted HTML.

The expected output is:

```html
<div>
 One <a href="/">Two</a>
</div>
```

The implementation produces:

```html
<div>One <a href="/">Two</a></div>
```

A test that removes line breaks and indentation before comparing these representations can treat them as equivalent.

```typescript
expect(stripNewlines(actual)).toBe(stripNewlines(expected));
```

The transformation removes the very information that distinguishes correct and incorrect formatting.

An exact comparison may be appropriate when the formatting is specified.

If the operation instead promises equivalent document structure while permitting different formatting, examining the parsed structure may be more appropriate.

Apply the same reasoning when converting lists to sets, discarding metadata, comparing only aggregate totals or accepting numerical tolerances.

Establish why the discarded information is irrelevant to the claim before excluding it from verification.

Preserve legitimate implementation freedom. Strengthen a comparison when it misses consequential differences without introducing additional requirements that the contract does not establish.

## A transaction supplied by the test

Consider an operation that retrieves a record with a database lock before modifying it.

```python
def reserve_item(item_id):
    item = Item.objects.select_for_update().get(id=item_id)

    item.reserved = True
    item.save()
```

Suppose the operation is responsible for establishing the transaction required by the database's locking behavior.

A test might exercise it as follows.

```python
class ReservationTests(TestCase):
    def test_reservation(self):
        item = create_item()

        reserve_item(item.id)

        item.refresh_from_db()

        self.assertTrue(item.reserved)
```

In a framework such as Django, the standard `TestCase` can automatically surround the test with a transaction.

The test may therefore provide the transaction that the application failed to establish.

A database backend without support for the requested locking operation may also allow the query to execute without applying the intended lock.

Determine which responsibility needs examination.

| Required behavior | Relevant verification |
|---|---|
| The operation establishes its own transaction. | Exercise the operation through a normal caller without an enclosing transaction. |
| The caller must provide an active transaction. | Supply that prerequisite and examine the relevant caller paths. |
| Competing operations must respect the lock. | Exercise competing operations under conditions that support the required locking behavior. |

The appropriate verification depends on the ownership of the transaction and the guarantees of the selected backend.

Examine comparable situations involving automatic initialization, preconfigured permissions, fixture-created resources, injected dependencies and state established outside ordinary application execution.

## What the notification double establishes

Consider a service that publishes a document and requests a notification.

```typescript
async function publishDocument(document: Document) {
    await storage.publish(document);

    await notifications.send({
        documentId: document.id,
        type: "published"
    });
}
```

A test may configure the storage dependency to succeed and observe whether the service requests a notification.

```typescript
storage.publish.mockResolvedValue(undefined);

await publishDocument(document);

expect(storage.publish).toHaveBeenCalledWith(document);
expect(notifications.send).toHaveBeenCalled();
```

This supplies evidence about the service's interaction with its dependencies under simulated successful conditions.

It leaves other properties unexamined, including whether the notification contains the correct information, whether publication completes before notification and whether the published document is available to its consumer.

Where ordering matters, a controlled pending publication can establish whether notification is requested prematurely. Where storage failure matters, a controlled failure can exercise the service's response without requiring an actual storage outage.

A test that configures a substitute to produce the desired outcome may establish how the application responds to that outcome. It cannot independently establish that the replaced component produces it.

Use substitutes when they preserve the relevant behavior and make important circumstances practical to examine.

Where necessary, establish that the substitute's behavior remains consistent with the applicable interface or independently examine the real integration.

## Rejecting the right input

Consider an importer required to reject malformed records.

```typescript
test("rejects malformed records", async () => {
    try {
        await importRecord(malformedRecord);
    } catch (error) {
        expect(error.message).toContain("Malformed record");
    }
});
```

If the importer unexpectedly accepts the record, the exception handler never executes and the test can pass.

Use an assertion that requires the expected failure.

```typescript
await expect(
    importRecord(malformedRecord)
).rejects.toThrow("Malformed record");
```

Where the exact message is not an established guarantee, examine an appropriate error category, structured reason or observable failure outcome.

An unrelated exception during setup or execution may also satisfy an overly broad expectation that an operation throws.

Establish whether the operation reached the condition responsible for the expected rejection.

## Detecting an unwanted write

Suppose a save operation must reject documents without a title and prevent them from being written.

A check examining only whether the storage operation was called can accept several incorrect implementations.

| Candidate behavior | No write observed for invalid input | Required rejection established | Valid input saved |
|---|---|---|---|
| Correct validation | Yes | Yes | Yes |
| Silently return for every document | Yes | No | No |
| Reject every document for an unrelated reason | Yes | No | No |
| Write before rejecting every document | No | Yes | No |

The absence of a write alone leaves several obligations unresolved.

Where relevant, examine the rejection reason, the absence of the prohibited effect and a corresponding valid operation that should reach storage.

A positive case can also establish that the observation mechanism is attached to a functioning path.

When verifying that an effect does not occur, establish that the implementation had an opportunity to produce it, that the observation could detect it and that the relevant interval was examined.

## When an assertion runs too early

Compare two checks of an asynchronous document load.

```typescript
test("loads the requested document", () => {
    loadDocument(id).then(document => {
        expect(document.id).toBe(id);
    });
});
```

The test may complete before the callback executes.

Connect completion of the test to completion of the operation and its assertion.

```typescript
test("loads the requested document", async () => {
    const document = await loadDocument(id);

    expect(document.id).toBe(id);
});
```

Establish what completion of the awaited operation means. Deferred callbacks, queued work, retries and cleanup may continue after an initiating operation returns.

An assertion that no success notification has been sent immediately after starting an export provides little evidence about whether a notification will be sent after an export failure.

Exercise the relevant failure and examine the notification boundary after the application has had the opportunity to respond.

Where further work may remain scheduled, determine which pending operations or retained state can influence the conclusion.

Limit claims about absence to the circumstances and interval that the observation can establish.

## An archive that only looks complete

For example, consider an archive operation that changes the document's state, updates persistent storage and removes the document from a search index.

```typescript
async function archiveDocument(document: Document) {
    document.archived = true;

    await repository.update(document);

    await searchIndex.remove(document.id);
}
```

A test makes the following observation.

```typescript
await archiveDocument(document);

expect(document.archived).toBe(true);
```

The assertion can succeed if both the repository update and the search index removal are omitted.

It remains useful for establishing the in-memory state change.

If the archive operation also promises persistent removal from ordinary listings and exclusion from search results, determine where those responsibilities are verified.

A separate existing integration test may already establish them.

Where appropriate and authorized, challenge a check using an existing defective implementation, a known failing case, an earlier revision, an isolated controlled variation or a focused temporary change.

Establish whether the check detects the intended failure and whether it succeeds again under the correct circumstances.

A failure caused by an unrelated compilation error, unavailable resource or invalid setup does not establish that the verification detected the behavioral difference.

Keep controlled changes isolated and reversible. Preserve existing work and restore any temporary variations before completing the task.

## Checking a storage migration

Consider a storage migration whose original test retrieves a saved document and examines its contents.

```typescript
const saved = await storage.load(document.id);

expect(saved.title).toBe(document.title);
expect(saved.content).toBe(document.content);
expect(saved.revision).toBe(document.revision);
```

A revised test exercises the replacement interface.

```typescript
const result = await storage.save(document);

expect(result.success).toBe(true);
```

The revised test establishes that the operation reports success.

It no longer examines whether the title, contents and revision can be recovered through a subsequent read.

Determine whether those obligations remain applicable, are examined elsewhere or have deliberately changed.

A migration that replaces numeric revisions with opaque tokens may legitimately require revising an exact revision comparison. If preventing conflicting updates remains required, establish how the revised verification examines that behavior.

Preserve evidence for unchanged obligations while allowing legitimate changes in representation and implementation.

Examine removed assertions, altered fixtures, modified tolerances, regenerated snapshots, excluded scenarios and changes to the execution environment when they could weaken the verification.

Consider existing tests that continue passing while losing relevance because the implementation, responsibility or consumer has changed.

A failing test may reveal an implementation defect, an outdated expectation, an unsupported assumption or a problem in the verification mechanism.

Establish the reason for the disagreement before changing either side.

When an expectation legitimately changes, identify the governing requirement or decision that establishes the new behavior.

Avoid resolving a failing check by removing the very distinction it was intended to examine.

## Sorting a changing workload

Consider a benchmark intended to measure sorting previously unsorted collections.

```typescript
const values = generateUnsortedValues();

benchmark(() => {
    values.sort(compareNumbers);
});
```

The first iteration sorts the collection in place. Subsequent iterations may repeatedly sort an already sorted collection.

The measured result may accurately describe the later iterations while providing misleading evidence about the intended workload.

Prepare equivalent inputs for each measurement when the operation modifies its input. Determine whether preparation belongs within the measured interval according to the performance question.

Establish that the operation produces the required result. Skipping work, returning incomplete information or moving work outside the measured interval can produce apparent improvements.

Compare equivalent workloads and account for ordinary variation before attributing a difference to the change.

Distinguish a measurement of one operation from a conclusion about the complete user experience.

## A clock-skew test that fails before the operation begins

A test investigates whether registration works when the application clock is ahead of the database clock.

During setup, the application creates a settings record. The test enables registration through a direct database update.

```sql
UPDATE settings
SET registration_enabled = true,
    updated_at = clock_timestamp();
```

The database requires the update time to be at least the creation time. The application created the record using its faster clock.

The update fails before registration begins.

Inspect the production settings operation. Suppose it already preserves the ordering of these timestamps. The fixture has omitted a guarantee provided by the actual writer.

Use the production operation where practical, or preserve its relevant invariant in the fixture.

```sql
UPDATE settings
SET registration_enabled = true,
    updated_at = GREATEST(updated_at, clock_timestamp());
```

Confirm that setup succeeds, that registration executes under the intended clock difference and that the original registration assertions remain effective.

If production performs the same failing update, correcting only the fixture conceals a real defect.

A successful focused test establishes the behavior it exercised. Other operations involving timestamps require their own evidence when their guarantees differ.
