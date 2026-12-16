# Finding Validation · supplementary examples

These constructed cases show how changing one fact can change the assessment of a finding. The import and collection examples draw on real language and tool behavior. Use the evidence available in the project to determine which circumstances apply.

Choose a case by the question you need to resolve.

- [A configuration loader called on every request](#a-configuration-loader-called-on-every-request)
- [Preferences lost during an upgrade](#preferences-lost-during-an-upgrade)
- [An apparently unused public import](#an-apparently-unused-public-import)
- [A suspicious collection lookup](#a-suspicious-collection-lookup)
- [A quantity validation finding across revisions](#a-quantity-validation-finding-across-revisions)
- [A module accused of having too many responsibilities](#a-module-accused-of-having-too-many-responsibilities)
- [An export failure attributed to record count](#an-export-failure-attributed-to-record-count)
- [A failure reported independently by several reviewers](#a-failure-reported-independently-by-several-reviewers)
- [An alert that remains visible](#an-alert-that-remains-visible)
- [A division by zero](#a-division-by-zero)
- [An unused import that no longer exists](#an-unused-import-that-no-longer-exists)
- [A simplification that changes control flow](#a-simplification-that-changes-control-flow)
- [Why a connection is duplicated](#why-a-connection-is-duplicated)
- [Several findings about an export](#several-findings-about-an-export)

## A configuration loader called on every request

> Every request reads the configuration file. Move configuration loading to startup.

The reviewer points to the request handler.

```python
def handle_request(request):
    return process(request, load_configuration())
```

Follow the call to the operation that reads the file.

```python
from functools import cache

@cache
def load_configuration():
    return read_configuration_file()
```

Suppose one long-lived worker handles three sequential requests. All three calls succeed and nothing clears the cache. Counting calls to the wrapper gives three. Counting calls to `read_configuration_file` gives one.

The proposed change would move the first read earlier. It would leave the number of reads in this example unchanged and might move a configuration error from the first request to startup.

Now suppose the application clears the cache when it receives a configuration change notification. Change a setting between the second and third requests, deliver the notification and check the value the third request actually uses. A second read may be necessary to honor the refresh guarantee. A startup snapshot could leave the old value in use.

If the worker instead clears the cache at the start of every request, the original observation can hold. Establish what triggers invalidation and whether workers persist across requests before estimating the cost. The sequential observation alone establishes no guarantee about concurrent first calls or separate processes.

## Preferences lost during an upgrade

> Upgrading resets the user's preference for displaying line numbers.

The current version persists the setting across restarts on a clean installation. The investigator closes the finding.

Recover the value written by the previous version. Suppose the old version stores `line_numbers`, the current version reads `show_line_numbers`, and the default is enabled. The first launch migrates the old value.

```python
def migrate(settings):
    if settings.get("line_numbers"):
        settings["show_line_numbers"] = settings["line_numbers"]
```

A user who explicitly disabled line numbers stored `False`. That value causes the migration to skip the assignment. Reading the new key with a default of `True` restores line numbers.

Use a profile saved by the earlier release with the option disabled. Preserve an untouched copy so each upgrade attempt begins before the first launch. Check the displayed preference immediately after the upgrade and again after restarting. Compare an enabled profile and one without a saved preference.

| Previous preference | Required after upgrade | Result with this migration |
|---|---|---|
| Disabled | Disabled | Enabled |
| Enabled | Enabled | Enabled |
| Never set | Current default | Enabled |

The failure affects users who explicitly disabled the option. The enabled case can conceal an entirely missing migration because it agrees with the default.

If the older format permits only booleans and the destination is absent, checking for presence of the source key preserves both explicit choices. If both keys can coexist, establish which value takes precedence before overwriting either.

A check of the migration function establishes the mechanism. Confirm that the affected release actually invokes it on the supported upgrade path before attributing the reported incident to that mechanism.

## An apparently unused public import

A diagnostic flags the only line in `reports/__init__.py`.

```python
from .document import Document
```

No statement in that file reads `Document`. The package guide tells users to write:

```python
from reports import Document
```

Inspect the published package and its supported import paths. In this example the initializer is the only place that exposes the class under the package name. Removing the line breaks the documented import even though tests that import directly from `reports.document` continue to pass.

Try the consumer's import in a fresh interpreter against the built package. An existing interpreter may retain a binding from the previous import. If the two paths promise the same class, check their identity as well.

When the public name is intentional, keeping it is justified. The project may already use an explicit re-export to express that intention.

```python
from .document import Document as Document
```

Now suppose a private test utility retains an import after its last use was removed. It exposes no supported alias and importing the module performs no required initialization. Removing that binding is appropriate.

Local non-use is common to both cases. The commitment to consumers changes the decision. See [Ruff's discussion of fix safety in package initializers](https://docs.astral.sh/ruff/rules/unused-import/#fix-safety).

## A suspicious collection lookup

> The lookup uses the wrong method. Replace `contains` with `containsKey`.

```java
Hashtable<String, String> countries = new Hashtable<>();
countries.put("FR", "France");
countries.put("NG", "Nigeria");

boolean found = countries.contains(input);
```

The [Java Hashtable contract](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Hashtable.html#contains(java.lang.Object)) establishes that `contains` searches values. Trace the origin of `input` and what the caller does with the answer.

| Input | `contains` | `containsKey` | `containsValue` |
|---|---|---|---|
| `"FR"` | false | true | false |
| `"France"` | true | false | true |
| `"Unknown"` | false | false | false |

If the operation validates a country code before looking up its display name, the current implementation rejects a supported code. The proposed correction addresses that failure.

If the operation checks whether a display name appears in the list, the current result is correct. Changing to `containsKey` would reject the name. An explicit `containsValue` could make the intent clearer.

An unknown input produces the same result under all three choices. A test containing only invalid input would provide little evidence for choosing among them.

## A quantity validation finding across revisions

An earlier review raised two concerns about an order form.

- Q1 reported that a negative integer could be submitted.
- Q2 reported that the order accepted zero units.

The accepted rule requires a strictly positive integer. Follow the submitted value to the operation that records the order. Suppose no further check changes the result.

| Revision | Manual entry | Import |
|---|---|---|
| A | Accepts every integer | Unavailable |
| B | Rejects values below zero | Unavailable |
| C | Rejects values below one | Unavailable |
| D | Retains the check from C | Writes parsed integers directly |

At B, submitting `-1` fails as required. Q1 was addressed for the available operation. Zero still succeeds, so Q2 remains open. Calling the entire correction ineffective would discard the evidence for Q1.

At C, try `-1`, `0` and `1`. Rejection of the first two and acceptance of the third support resolution of both findings for manual entry.

At D, the original form continues to work. A supported import can record either invalid quantity. The previous defect in the form remains corrected while the broader guarantee has been lost through a new entry point.

Report the affected path and the revision that introduced it. Verify the import independently, including whether invalid rows reach storage. Reopening the form and repeating its original test would miss the problem.

If the import actually goes through a shared order constructor that enforces the rule before recording anything, the apparently missing check in the parser alone cannot establish that an invalid order is stored.

## A module accused of having too many responsibilities

> The invoice module calculates totals, prepares documents and arranges delivery. Split it into three services.

Follow a representative change. Suppose the last two delivery methods required separate edits to a fee calculation, a document description and a dispatch operation. Three changed locations alone say little about the burden. Each output may have its own legitimate work.

Examine what the contributor had to decide in each place. Suppose the three operations independently infer whether physical delivery is required. The most recent addition, delivery by courier, triggers dispatch and a fee while the document still says the invoice will arrive by email.

Recover the intended delivery promise. Compare the fee, the document a customer receives and the actual dispatch for courier delivery and for email. Determine whether the contradictory description comes from a repeated policy decision or simply an obsolete piece of copy.

If each operation independently decides the delivery mode from the same inputs, a single decision passed to the three consumers may remove the inconsistency. Three new services could preserve all three interpretations and add communication between them.

If the operations already consume one decision and only the wording is wrong, correct the wording. If the three operations remain easy to change together and fulfill their obligations, the original recommendation has yet to establish a problem.

A useful finding identifies the decision that contributors must reconstruct, the consequence of disagreement and the work a correction should eliminate. Leave the choice of deployment or module boundaries open until the evidence bears on it.

## An export failure attributed to record count

> CSV exports break above 1,000 records. Increase the export limit.

The reporter supplies a working file of 1,000 records and a broken file of 1,001. The final record also introduces the first line break inside a note.

Suppose the writer constructs each row by joining values directly.

```python
def write_row(record):
    return ",".join(record) + "\r\n"
```

Use the same fields, identifiers and consumer throughout the comparison. Change the note on the last record at each size between `"first second"` and `"first\nsecond"`. Keep the remaining fields free of commas, quotes and line breaks.

| Records | Single-line note | Note containing a line break |
|---:|---|---|
| 1,000 | Round trip preserves the records | The note becomes part of two rows |
| 1,001 | Round trip preserves the records | The note becomes part of two rows |

Compare the parsed records and individual field values with the originals using a CSV reader that supports quoted multiline fields. Counting physical lines alone would also flag a correctly quoted multiline field.

The 1,001-record success contradicts the reported threshold as a sufficient cause. The smaller failure shows the threshold is unnecessary for this defect. The writer emits an unquoted line break inside a field.

Preserve the serialization finding. Increasing an export limit would leave it intact. Verify an appropriate CSV writer against the same examples, including the contents of the multiline note.

If an independent truncation remains after correcting the serialization, examine that separately using identifiers around the suspected boundary. Avoid claiming that every possible size-related problem has been ruled out.

## A failure reported independently by several reviewers

Three reviewers describe the same incident.

- R1 reports that a customer received two receipts for one order.
- R2 concludes that the order was charged twice because the two receipts show the same amount.
- R3 recommends disabling retries because a retry log appears between the receipts.

Recover the evidence behind each report. Suppose all three reviewers started from the same screenshot. R3 also examined a log, but its retry belongs to the receipt delivery operation.

For this constructed case, correlate the order reference with the completed payment records and delivery history for the same interval.

| Observation | Evidence |
|---|---|
| Order 42 | One completed order |
| Payment for order 42 | One settled charge in the complete payment history |
| Receipt for order 42 | Two deliveries of the same receipt to the same recipient |
| Delivery retry | First delivery acknowledged by the provider, acknowledgment lost before the sender recorded it |

R1 is supported. R2's inference is contradicted for this order. R3 correctly identifies a retry, but removing retries would also prevent recovery when an attempt genuinely fails before delivery.

Examine how repeated delivery attempts for the same receipt are recognized and what the provider guarantees. Preserve recovery from a failed first attempt when evaluating a correction.

If the payment history is incomplete, report that limitation. If it instead contains two settled charges attributable to the same purchase, preserve the payment finding separately even if receipt delivery also has a defect.

The three reviewers contributed different claims. Account for each one and identify which observations independently support it.

## An alert that remains visible

Consider an application that displays an instructional alert explaining how to select a region of a chart.

The chart and the alert independently read a dismissal preference stored under the same key.

The chart updates that preference when a user makes their first selection.

```javascript
function Chart() {
  const [, setDismissed] = useStoredPreference(
    "selection-help",
    false
  );

  function handleSelection(region) {
    selectRegion(region);
    setDismissed(true);
  }

  return <Plot onSelect={handleSelection} />;
}
```

The alert reads the preference through another instance of the same hook.

```javascript
function SelectionHelp() {
  const [dismissed] = useStoredPreference(
    "selection-help",
    false
  );

  if (dismissed) {
    return null;
  }

  return <Alert>Drag to select a region.</Alert>;
}
```

Suppose each hook instance initializes its own state from persistent storage and updates that state when its own setter is called.

A reviewer raises the following concern.

> Selecting a region updates persistent storage without updating the alert's state. The alert remains visible. Introduce shared state so that it disappears immediately.

The observation about independent state is supported by the implementation.

Whether the reported behavior constitutes a defect depends on the intended interaction.

Suppose the accepted requirement is to avoid displaying the instruction on subsequent visits after the user has learned how to select a region.

The alert may remain visible during the current visit while the implementation fulfills that requirement.

Examine whether the preference is persisted, whether the next visit respects it and whether users who have yet to make a selection still receive the instruction.

Introducing live synchronization would change the current interaction and add coordination that the established requirement does not demand.

If the requirement explicitly calls for immediate dismissal upon selection, the same observation supports a different conclusion.

This distinction arose in [Sentry's review of chart selection instructions](https://github.com/getsentry/sentry/pull/105249#discussion_r2631979974), where the [intended behavior concerned the next load](https://github.com/getsentry/sentry/pull/105249#discussion_r2631984196).

An explanation that behavior is intentional can clarify the governing expectation. Examine its authority and consistency with other applicable commitments before treating it as decisive.

When the relevant sources leave a consequential choice unsettled, identify the unresolved decision. Avoid manufacturing a requirement to justify or dismiss the criticism.

## A division by zero

Consider a helper that calculates an average.

```python
def average(values):
    return sum(values) / len(values)
```

A reviewer reports that an empty collection causes division by zero.

That observation is correct when the helper receives an empty collection.

Suppose its only caller is:

```python
def summarize(values):
    if not values:
        return None

    return average(values)
```

If `average` is an internal helper whose callers are responsible for supplying a nonempty collection, the existing caller establishes its precondition.

The isolated behavior does not establish a reachable failure in this operation.

Now consider another caller.

```python
def summarize_import(records):
    accepted = [
        record.value
        for record in records
        if record.valid
    ]

    return average(accepted)
```

An import containing records can still produce an empty collection when every record is rejected.

Establish whether that circumstance is permitted by the preceding validation and what the import operation is expected to do when no records are accepted.

If the circumstance is possible, the finding identifies a reachable failure.

The appropriate correction may belong in the import operation, which has enough context to explain that no valid records remain.

Changing `average` to return zero would introduce a mathematical interpretation that its consumers may have no reason to expect.

The existence of a protected caller does not establish that every caller is protected. The existence of an operation that fails when invoked outside its contract does not establish that a supported consumer can encounter that failure.

Consider public interfaces, existing data, supported configurations and other genuine entry points when determining the applicable scope.

Avoid extending the investigation into hypothetical callers or unsupported circumstances solely to preserve a finding.

## An unused import that no longer exists

Consider an [unused import identified during review of an OpenHands change](https://github.com/OpenHands/OpenHands/pull/5493#discussion_r1892559719).

The relevant file passed through several revisions.

The [original revision](https://github.com/OpenHands/OpenHands/blob/0dd919bacf10677f8885e78aef43259251334202/frontend/test-utils.tsx) did not contain the reported namespace import.

A [revision examined during review](https://github.com/OpenHands/OpenHands/blob/cb59cb396fdb1f5320b956609fb5c25542910a7e/frontend/test-utils.tsx#L5) introduced the following binding.

```typescript
import * as router from "react-router";
```

The implementation did not use the imported `router` binding.

The [final revision of the change](https://github.com/OpenHands/OpenHands/blob/9e9e308c86238cacab59be43d6bdc3bb87e1dd5e/frontend/test-utils.tsx) no longer contained that import.

Examining only the original revision or the final revision could lead to the conclusion that the reviewer reported a nonexistent problem.

Examining the relevant history supports a more accurate assessment.

> The unused import was present in the reviewed revision. It has been removed in the latest revision examined. No additional correction is necessary.

The remaining references to the module in mocking code do not establish use of the removed namespace binding.

Identify which particular binding, operation or behavior the finding concerns before acting on related occurrences.

## A simplification that changes control flow

Consider the following Rust implementation.

```rust
let mut result = 0;

match item {
    Some(_) => {
        if mode == 0 {
            result = 1;
        }
    }
    _ if mode == 1 => result = 2,
    _ => {}
}
```

A diagnostic suggests moving the nested condition into a match guard.

```rust
let mut result = 0;

match item {
    Some(_) if mode == 0 => result = 1,
    _ if mode == 1 => result = 2,
    _ => {}
}
```

The proposed implementation eliminates a level of nesting.

Consider `item = Some("document")` and `mode = 1`.

In the original implementation, the first arm matches. Its inner condition fails, leaving `result` equal to zero.

In the proposed implementation, the first guard fails. Matching continues to the next arm, which assigns two to `result`.

| Input | Original | Proposed |
|---|---:|---:|
| `Some("document")`, mode `0` | 1 | 1 |
| `Some("document")`, mode `1` | 0 | 2 |
| `None`, mode `1` | 2 | 2 |

The proposed transformation changes behavior under an ordinary input.

The distinction follows from the [language's match guard semantics](https://doc.rust-lang.org/reference/expressions/match-expr.html#r-expr.match.guard.next) and arose in a [reported Clippy diagnostic](https://github.com/rust-lang/rust-clippy/issues/16875).

Reject the transformation when the original behavior must be preserved.

A similar transformation in another implementation may be appropriate when failure of the guard cannot select an alternative behavior or introduce another observable effect.

Establish whether the relevant circumstances apply before generalizing the conclusion to other occurrences.

## Why a connection is duplicated

Consider a component that establishes a connection when a user enters a room.

```javascript
useEffect(() => {
  const connection = createConnection(roomId);
  connection.connect();
}, [roomId]);
```

A reviewer observes that the effect executes twice during development and recommends storing a flag to prevent repeated execution.

React's development checks can deliberately exercise effect setup and cleanup more than once. The additional execution alone does not establish that the corresponding production interaction creates duplicate connections.

Examine the responsibility for the connection and the lifecycle it is expected to follow.

Suppose the connection belongs to the mounted component and must be released when the user leaves the room.

Consider an ordinary interaction without the additional development execution.

| Operation | Expected live connections | Without disconnection |
|---|---:|---:|
| Enter the room | 1 | 1 |
| Leave the room | 0 | 1 |
| Return to the room | 1 | 2 |

Assuming each setup creates a separate connection that remains active until disconnected, the implementation fails to release the resource when its ownership ends.

A flag that suppresses another setup may conceal the original observation while leaving the lifecycle defect unresolved.

An appropriate correction under this ownership model is:

```javascript
useEffect(() => {
  const connection = createConnection(roomId);
  connection.connect();

  return () => connection.disconnect();
}, [roomId]);
```

Examine leaving the room, returning to it and changing the selected room. Establish that previously owned connections are released and that the required connection remains available.

A connection deliberately shared across the application may have a different owner and lifetime. Establish those responsibilities before placing cleanup in a particular component.

This distinction is illustrated in React's [Strict Mode behavior](https://react.dev/reference/react/StrictMode#fixing-bugs-found-by-re-running-effects-in-development) and [guidance on synchronizing with effects](https://react.dev/learn/synchronizing-with-effects#how-to-handle-the-effect-firing-twice-in-development).

Preserve the genuine lifecycle concern while revising the diagnosis and rejecting the proposed suppression.

## Several findings about an export

Consider three findings from an audit.

1. Exporting a customer's records omits records after the first page.
2. The exported record count differs from the total displayed in the application.
3. An export can include records belonging to another customer.

Suppose the export operation retrieves records through a paginated query and writes the returned records directly into a file.

An investigation establishes that the export processes only the first page while the application displays the total number of matching records.

The first two findings have a shared explanation.

A correction that retrieves all matching pages may resolve both. Verify the exported contents and the corresponding count.

The third finding concerns whether the export respects the customer's data boundary.

Even if all three findings identify the same query, retrieving additional pages does not establish that every returned record belongs to the intended customer.

Examine the selection criteria, the scope applied to subsequent pages and the records that reach the exported file.

The third finding may prove valid, be contradicted by an existing guarantee or remain unresolved. Preserve its separate conclusion.

Avoid counting the first two symptoms as independent defects merely because different reviewers described them differently. Avoid treating the third obligation as satisfied by correcting pagination.
