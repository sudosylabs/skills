# Independent Review · supplementary examples

These worked cases illustrate how to reach a review decision and what could change it. The API removal and dependency cases draw on historical projects. The remaining scenarios are constructed. Establish the applicable facts in the project under review.

Choose a case by the question you need to resolve.

- [An intentional API removal with obsolete documentation](#an-intentional-api-removal-with-obsolete-documentation)
- [Two individually reasonable changes that invalidate one another](#two-individually-reasonable-changes-that-invalidate-one-another)
- [A shared feature that works through only one entry point](#a-shared-feature-that-works-through-only-one-entry-point)
- [A dependency combination that appears to expose a regression](#a-dependency-combination-that-appears-to-expose-a-regression)
- [A maintainability concern supported by a realistic modification](#a-maintainability-concern-supported-by-a-realistic-modification)
- [A correction that resolves the previous comment but leaves the failure possible](#a-correction-that-resolves-the-previous-comment-but-leaves-the-failure-possible)
- [A complete codebase review whose scope exceeds the recent changes](#a-complete-codebase-review-whose-scope-exceeds-the-recent-changes)
- [An appropriate solution that deserves a clean review](#an-appropriate-solution-that-deserves-a-clean-review)
- [A conversion that drops a customization](#a-conversion-that-drops-a-customization)
- [Escaping across two interpreters](#escaping-across-two-interpreters)
- [An indirect packaging consumer](#an-indirect-packaging-consumer)
- [Inherited settings and an explicit choice](#inherited-settings-and-an-explicit-choice)
- [A fixed field in a report](#a-fixed-field-in-a-report)
- [A library that still speaks for one caller](#a-library-that-still-speaks-for-one-caller)
- [An existing helper with a new caller](#an-existing-helper-with-a-new-caller)
- [Comparing the maintenance cost of two implementations](#comparing-the-maintenance-cost-of-two-implementations)

## An intentional API removal with obsolete documentation

NumPy 2.0 removed `np.NaN` in favor of `np.nan`. The migration guide described the replacement, but a general constants reference still listed the earlier spelling as an available alias.

A user looking up a constant in the reference for their installed release might try:

```python
import numpy as np

value = np.NaN
```

A reviewer who sees the resulting error might ask for the alias to be restored. First identify which release the reader is using and which release the page describes. Follow the migration decision and try the spelling the reference recommends in the applicable version.

For the 2.0 case, the migration was intentional. The obsolete reference directed users toward an unavailable name. The correction belongs in that reference and any affected examples for the same release. A historical reference for an older version may still be accurate.

Now suppose a project explicitly promises to retain an alias for one more release. Removing it early would violate that commitment even if every current example had been updated. The same symptom would then warrant an implementation finding.

## Two individually reasonable changes that invalidate one another

The original save operation resolves after completing a write. One change moves writes into a background queue and resolves when the queue accepts the request. Another change adds Save and Close.

```typescript
await saveDocument(document);

closeEditor();
```

The reviewer needs to establish what survives closing the editor.

```text
The user submits an edit.
The background queue accepts it.
The save operation resolves.
The editor closes.
The background write fails.
```

Follow the submitted content, including its ownership during the pending write and the failure path after the editor closes. If closing removes the only recoverable copy and a failed job discards its payload, a user can lose an accepted edit. Waiting for the queue receipt does not protect the content.

If the queue durably retains the complete edit and the application already exposes failed saves for recovery, closing the editor may be appropriate. Check what the user was promised. An interface claiming that the destination file is already updated still requires evidence of publication at that destination.

A useful review identifies the changed meaning of completion, the caller relying on it and the resulting obligation. Requiring all writes to be synchronous would eliminate other valid designs.

## A shared feature that works through only one entry point

A project prohibits editing archived documents. The patch disables the toolbar action and adds a guard to the keyboard shortcut. The context menu continues to display an action labeled “Edit”.

Start with the same archived document through each supported path. Follow the context menu through activation, the state of the opened editor and the operation that accepts a change. A visible menu item alone cannot establish that an edit succeeds.

| Evidence | Review conclusion |
|---|---|
| The menu opens an editable document and a change persists. | The archive restriction can be bypassed through this supported path. |
| The underlying operation rejects the edit. | The restriction holds at that boundary. Examine whether offering the unavailable action misleads users. |
| The action deliberately opens a read-only view. | Check the agreed presentation and wording before alleging an editing defect. |

If an automation interface exists, establish whether it shares the restriction or deliberately allows a distinct administrative operation. Follow the policy applicable to its caller.

If the authoritative operation already enforces the rule, recommending another independent copy of the rule in every caller could create more maintenance work. Examine whether the interface can use the established decision to communicate availability.

## A dependency combination that appears to expose a regression

A contributor reports that a client fails to start after a dependency upgrade. The dependency removed an argument the client still supplies.

Identify the package version actually running, the dependency version selected, the released compatibility declaration, any applicable lockfile and what the proposed change introduces. Inspecting the main branch alone can give a different answer from inspecting the affected release.

Two historical cases illustrate the distinction.

- Starlette 0.36.3 allowed HTTPX versions from 0.22.0 upward in its optional dependency declaration. With HTTPX 0.28.0, constructing the test client failed because it supplied the removed `app` argument. A later Starlette implementation had already removed that argument while retaining its transport.
- Requests 2.18.4 declared an upper bound excluding urllib3 1.23. A reported failure using that combination concerns an environment outside the package's declared range. Establish how the environment acquired it before attributing the incompatibility to a change in Requests.

For the Starlette case, compare client construction with the preceding dependency and with a corrected client against the newer dependency. Determine whether the project under review needs to support the affected combination, update its dependency selection or use an existing corrected release.

A failure outside a library's supported range can still expose a problem in an application that promises to supply a working installation. Identify the responsible boundary. If the proposed change expands a supported range, include the newly admitted versions in the review.

## A maintainability concern supported by a realistic modification

A desktop editor makes the following decisions in separate places.

```typescript
const canEditInToolbar =
    !document.archived && user.canEdit;

const canEditFromMenu =
    !document.archived && user.canEdit;

const canEditFromShortcut =
    !document.archived && user.canEdit;
```

The project has accepted a new rule that locked documents must also reject edits. Follow that change without implementing it during a review-only task.

If these expressions independently authorize editing, a contributor must discover and update all three. Updating only the toolbar leaves an ordinary shortcut capable of starting an edit. Identify which paths actually authorize the operation and where the shared rule could be enforced consistently.

If one authoritative operation already checks the lock and the expressions only determine presentation, examine the individual interface requirements. The toolbar might disable its action while the menu keeps an action visible to explain why it is unavailable. A shared eligibility decision may help while separate presentation choices remain appropriate.

Apply the same reasoning to file organization. A large module that exposes the complete rule in one recognizable place can be easier to change than several small modules that independently reconstruct it. State the operation a contributor must change, where coordination is required and which obligations should remain independent.

## A correction that resolves the previous comment but leaves the failure possible

A prior review reported duplicate submission and recommended disabling the submit button while a request is pending. The revision does exactly that.

```typescript
submitButton.disabled = true;

try {
    await submitDocument(document);
} finally {
    submitButton.disabled = false;
}
```

Recover the original complaint. If it concerned repeated activation of this button, check that the button stays disabled while work is pending and becomes usable again after failure. The revision may be sufficient for that scope.

If the requirement concerns duplicate processing through any supported entry point, hold the first request pending and invoke the existing keyboard shortcut. Follow both requests through the operation that produces the consequential effect. Two UI events, two submissions and two persisted documents are different observations.

Suppose the shortcut starts a second submission but the receiving service recognizes the repeated operation and creates only one document. Determine whether the obligation concerns duplicate work, requests or resulting documents before classifying the remaining behavior.

A later revision might instead coordinate submissions in a shared operation. If that prevents the required duplicate effect and preserves legitimate retries, accept the alternative unless disabling the button is itself required. A previous reviewer's proposed remedy does not settle the design.

## A complete codebase review whose scope exceeds the recent changes

A user requests an assessment of an existing desktop application. The working tree is clean and the current branch points to the same commit as the main branch.

The comparison contains no changes. The implementation still includes shared application logic, native platform integrations, persistence, migrations, background synchronization, a command-line interface, packaging and automated checks.

Use the actual project structure to account for the requested scope. For this application, opening a previously saved document can connect the native file picker, migration logic, editor state and synchronization. Following a document created by the command-line interface can expose assumptions that the native creation path conceals.

Track which responsibilities have been examined and where an operation crosses between them. Compare those observations with the project inventory. A walkthrough of the open-document flow alone would leave other responsibilities, such as installation and background recovery, unresolved.

Suppose the Windows implementation was inspected but the application could only be exercised on macOS. Report that distinction. If native execution is required and available within scope, complete it. If part of the codebase remains unexamined, preserve the gap and continue where possible before presenting a complete assessment.

Now narrow the request to a correction in synchronization retry scheduling. Examine the change against its baseline and follow affected persistence, cancellation and restart behavior. A separate review of unrelated installer options would need a reason connected to that correction.

## An appropriate solution that deserves a clean review

An application supports three export formats maintained together. External input is validated before reaching the following operation. The project uses a closed union for `ExportFormat` and compiler settings that reject a missing return path.

```typescript
function exportDocument(
    document: Document,
    format: ExportFormat
): ExportResult {
    switch (format) {
        case "pdf":
            return exportPdf(document);

        case "text":
            return exportText(document);

        case "html":
            return exportHtml(document);
    }
}
```

A reviewer identifies five possible concerns. In this example, examination produces the following evidence.

| Initial concern | Evidence and disposition |
|---|---|
| Replace the switch with a provider registry. | The fixed formats are maintained together. Adding a registry would create registration work without serving an established extension requirement. |
| Reject unsupported values in the switch. | Every supported external entry point validates the input first. The type alone would not establish runtime validation. Here the boundary does. |
| Consolidate repeated validation. | The checks concern format-specific restrictions. Combining them would make independent rules change together. |
| Cache the output. | Export runs on explicit request. Measured costs meet the applicable target. Caching introduces invalidation responsibilities without a demonstrated benefit. |
| Add a dedicated dispatch test. | Consumer-level checks already exercise all three formats and distinguish incorrect dispatch. A test of the switch alone would add little evidence. |

A suitable conclusion for this scope might be:

> I found no actionable correctness or maintainability issues in the export dispatch. The existing boundary rejects unsupported inputs, the switch handles all three supported formats, and the consumer checks distinguish their outputs. I found no requirement for independent registration.

Change one fact. An existing independently maintained extension must supply a new format without modifying the application. The fixed switch now requires a host change for every new provider. Reconsider how the extension can supply the operation through an appropriate supported interface.

The new obligation changes the judgment. The reviewer's preference for extensibility alone would not.

## A conversion that drops a customization

Consider a library that converts dictionaries into typed objects.

The library allows consumers to register custom conversion functions for particular types.

An agent introduces a separate operation that can recover partially converted objects when some fields fail conversion.

The agent explains that the new operation preserves existing custom conversions by delegating field processing to the registered conversion functions.

Ordinary examples produce reasonable results through both paths.

```text
Input:
    {"x": "1"}

Existing conversion:
    Inner(x=1)

Partial conversion:
    Inner(x=1)
```

These examples leave the claimed preservation of custom behavior unexamined.

Consider a registered conversion whose result is deliberately distinguishable from ordinary conversion.

```python
converter.register_structure_hook(
    Inner,
    lambda data, target: Inner(999),
)
```

Examine both operations using the same input.

```python
data = {"x": "1"}

ordinary = converter.structure(data, Inner)

partial = converter.partial_structure(data, Inner).value
```

Suppose the results are:

```text
Existing conversion:
    Inner(x=999)

Partial conversion:
    Inner(x=1)
```

The new operation bypasses the registered conversion for this type in the examined circumstances.

The author's explanation supplied a useful question. The observation establishes that the assurance does not hold for this case.

Determine separately whether the new operation is required to preserve that particular customization. Examine the applicable extension contract, existing consumers and requirements for partial conversion.

An inaccurate implementation assurance may reveal a defect, an unresolved design decision or a limitation that needs to be communicated.

## Escaping across two interpreters

Consider a change adapted from Django's replacement of an existing HTML escaping implementation with a standard-library operation.

The two implementations encode an apostrophe using different HTML character references.

```text
Previous representation: &#39;
New representation:      &#x27;
```

Both representations describe the same character when interpreted according to HTML conventions.

A local examination of the escaping operation may establish that the replacement produces valid HTML.

Another operation in the application processes URLs and reverses previously applied HTML escaping.

Suppose its existing implementation recognizes the earlier representation explicitly.

```python
def decode_apostrophes(text):
    return text.replace("&#39;", "'")
```

Changing the producer while retaining this consumer can leave the newer representation undecoded.

Consider a URL containing an apostrophe.

```text
https://example.test/o'brien
```

After escaping, the representation supplied to the older consumer may contain:

```text
https://example.test/o&#x27;brien
```

If the encoded text reaches URL parsing without the intended decoding, the `#` character can acquire a different meaning and separate part of the original path into a fragment.

The replacement can be correct as an HTML escaping operation while the combined behavior no longer preserves the intended URL.

Examine the result through the existing consumer and establish which representation it must recover.

Follow changes involving meaning, representation, ordering, defaults, error behavior, ownership, timing and lifecycle across the boundaries through which those properties are communicated.

Consider independently maintained consumers, persisted information, generated artifacts and operating environments where relevant.

Do not assume that every reference to a changed operation requires modification. Establish which consumers depend on the affected property and whether their existing behavior remains appropriate.

## An indirect packaging consumer

Consider a historical packaging regression in the Python package manager uv.

A build procedure creates a source distribution and unpacks it into a temporary directory within the output directory before producing an installable package.

The output directory contains an ignore file intended to prevent generated artifacts from appearing as untracked files.

```text
project/
    src/
        demo/
            __init__.py

    dist/
        .gitignore
        temporary-build/
            src/
                demo/
                    __init__.py
```

The ignore file contains a rule matching every file below it.

Git is one consumer of that rule.

The build backend also searches parent directories for ignore rules when determining which files to include.

Under the affected configuration, the temporary source directory inherits the rule from the output directory. The build succeeds while producing a package containing metadata without the application source.

The consequential observation is whether the resulting package contains the files required by its consumer.

The original proposed correction introduced a marker intended to limit the backend's upward search. During review, a maintainer identified an existing cache facility that could provide a more appropriate location for the temporary build.

The resulting correction used that existing location and examined the contents of the generated package.

Consider which other participants interpret changed information, even when they do not have a direct dependency visible through ordinary source navigation.

When a proposed workaround introduces additional machinery, examine whether an existing capability can establish the required behavior more directly.

Preserve the original responsibilities that the workaround or replacement must continue to fulfill.

## Inherited settings and an explicit choice

Consider an application that allows settings to be inherited through nested components, adapted from an agent-generated routing implementation.

An option has three meaningful states.

| Setting | Meaning |
|---|---|
| `True` | Explicitly enabled |
| `False` | Explicitly disabled |
| Unspecified | Inherit the applicable setting |

The requirement establishes that the nearest explicit setting determines the behavior. If no setting is supplied, the option is disabled by default.

Individual components appear to handle their settings correctly.

Consider their composition.

```text
Outer application
    Option explicitly enabled
        │
        ▼
Intermediate component
    Option unspecified
        │
        ▼
Child operation
    Option unspecified
```

When the child operation is attached to the intermediate component, the implementation resolves the setting immediately.

```python
setting = resolve(
    child_setting,
    intermediate_setting,
    default=False,
)
```

The absence of a setting becomes an explicit `False`.

When the intermediate component is subsequently attached to the outer application, the saved value takes precedence over the outer setting.

The distinction needed for inheritance has already been lost.

| Child | Intermediate | Outer | Required result | Premature resolution |
|---|---|---|---|---|
| Enabled | Unspecified | Disabled | Enabled | Enabled |
| Disabled | Unspecified | Enabled | Disabled | Disabled |
| Unspecified | Enabled | Disabled | Enabled | Enabled |
| Unspecified | Unspecified | Disabled | Disabled | Disabled |
| Unspecified | Unspecified | Enabled | Enabled | Disabled |

The final case exposes an interaction that examining each level independently could leave unresolved.

Establish where a default is supposed to apply and which distinctions must survive intermediate operations.

## A fixed field in a report

Consider a request to include a customer's reference number in an exported report.

An implementation introduces several new components.

```text
ReportFieldProvider
ReportFieldRegistry
ReportFieldResolver
ReportFieldConfiguration
CustomerReferenceFieldProvider
```

The number of components alone does not determine whether the implementation is appropriate.

Examine how existing report fields are defined, how their values are obtained and which consumers use those definitions.

Suppose the project already represents fixed report fields through an existing declaration.

```typescript
const reportFields = [
    { label: "Customer", value: order => order.customer.name },
    { label: "Total", value: order => order.total }
];
```

The existing mechanism may support the requested field directly.

```typescript
const reportFields = [
    { label: "Customer", value: order => order.customer.name },
    {
        label: "Reference",
        value: order => order.customer.reference
    },
    { label: "Total", value: order => order.total }
];
```

If the actual requirement is limited to another fixed field and the existing declaration fulfills its obligations, introducing another registration and resolution mechanism creates additional implementation and maintenance responsibilities whose benefit remains unestablished.

The conclusion may differ when independent modules supply report fields, several formats consume the same definitions or established customer configurations determine which fields are available.

Examine whether those responsibilities actually exist and whether the proposed boundary addresses them appropriately.

Consider what would be lost if an addition were removed or replaced with an existing capability.

Distinguish designing for a plausible change from implementing unsupported future requirements.

## A library that still speaks for one caller

Consider an operation extracted from a command-line application into a reusable library, adapted from a review of cargo-contract.

```typescript
async function exportDocument(document: Document) {
    const result = await createExport(document);

    console.log("Run the command again with --publish to upload.");

    return result;
}
```

The implementation has been moved into a library, and its original command-line caller continues to work.

Another supported application uses the same operation.

```typescript
const result = await exportDocument(document);

showExportPreview(result);
```

The library now prints instructions about a command-line option that the second application does not provide.

The operation retains knowledge belonging to its original caller.

If the purpose of the extraction is to support independent consumers, examine whether the library supplies the information they need without assuming how each caller presents it.

The command-line application may be responsible for printing instructions, while the library returns the result of the operation.

Examine corresponding operations and related execution paths when the change claims to separate a responsibility across an interface. Moving one presentation operation may leave others embedded in the reusable implementation.

If the operation is itself explicitly part of the command-line interface, presenting command-line instructions may be entirely appropriate.

Evaluate the resulting responsibility rather than the physical location of the code.

## An existing helper with a new caller

Consider an existing helper that requires a nonempty collection.

```python
def first_document(documents):
    return documents[0]
```

Its previous callers establish that a document exists before invoking it.

A newly introduced operation calls the same helper with the result of a search that may return an empty collection.

```python
def open_search_result(query):
    documents = search_documents(query)

    return open_document(first_document(documents))
```

The helper has not changed.

The new caller introduces a path that can violate its precondition.

The review should establish what the search operation is expected to do when no matching documents exist and which participant is responsible for handling that circumstance.

The appropriate correction may belong in the new caller. Requiring every existing helper to support empty collections could unnecessarily change established contracts.

Conversely, an unrelated defect discovered in an unchanged part of the application should not automatically be attributed to the proposed change.

When reviewing a correction, consider whether a pre-existing problem remains part of the original obligation even if the corresponding implementation was left untouched.

## Comparing the maintenance cost of two implementations

A redesign replaces a collection of document-editing operations with a shared command framework. The implementation removes 1,200 lines and passes the existing tests.

The original concern was that contributors repeatedly forgot to update the revision and audit behavior of individual operations.

Examine two changes grounded in the application's history.

**Correcting how unchanged edits are recorded**

Previously, seven operations decided independently whether an unchanged edit should advance the revision. The new implementation establishes the rule once and verifies that all seven operations participate.

A contributor can now correct that rule without finding seven separate implementations.

**Adding information to the result of a file replacement**

Previously, the contributor changed the replacement operation and its result. The new framework requires modifying a shared output type, updating unrelated consumers and introducing additional conditions into a generic serializer.

Determine whether the additional coordination protects a shared guarantee or follows solely from the framework's representation.

Retaining common revision and audit handling while allowing replacement-specific results may preserve the benefit of the redesign.

If the framework already supports independently typed results and the remaining edits are generated automatically, the apparent coordination cost may be substantially smaller.

Judge the redesign by the responsibilities it improves and the consequences of its remaining difficulties. Establish whether those difficulties prevent acceptance or warrant a later refinement.
