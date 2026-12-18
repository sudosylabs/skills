---
name: independent-review
description: Review a design, change or codebase against its original purpose. Look for missed obligations, interacting failures and real maintenance costs when deciding whether work is acceptable.
---

# Independent Review

Establish what the user asked to have reviewed and which decision the review informs. A review of an existing criticism can be limited to that claim. An independent assessment of the whole solution must also look for what the author and previous reviewers missed.

Examine the strongest reasonable interpretation of the proposed solution before criticizing it. Identify the responsibility a seemingly unusual choice may fulfill, the constraint it may respect and the consequence of removing it. Establish whether those reasons actually apply without inventing justifications on the author's behalf.

Ground criticism in applicable requirements, actual consumers, supported circumstances and credible consequences.

A review may legitimately conclude that the implementation is appropriate and no further change is justified.

## Establish the purpose and boundaries of the review

When reviewing the current codebase as a whole, establish [a coverage strategy](references/examples.md#a-complete-codebase-review-whose-scope-exceeds-the-recent-changes) appropriate to the project's organization, responsibilities and supported workflows.

An empty diff against the current branch can answer a question about pending changes while saying nothing about the health of the project. State the actual revision, scope and omissions.

Use the requested scope to determine what must be covered. Use consequences, uncertainty and relevant dependencies to determine where deeper examination is warranted.

For substantial reviews, keep track of the areas examined, important relationships between them and outstanding work. Reconcile the completed examination with the requested scope before presenting the review as complete.

If you review components separately, reconnect the paths that depend on each other. Establish how the integrated change affects unchanged callers and which conditions make those interactions possible.

Respect explicit boundaries on investigation, execution and modification. A request to review or explain work does not independently authorize changing it.

## Recover the objective independently

Revisit the original request, governing requirements, accepted decisions and relevant existing behavior.

For example, consider the following request.

> Allow users to archive documents so they disappear from their workspace while remaining accessible through the archive.

The implementation introduces an archive operation.

```typescript
async function archiveDocument(id: DocumentId) {
    await repository.update(id, {
        archived: true
    });
}
```

The workspace excludes archived documents.

```typescript
async function listWorkspaceDocuments() {
    return repository.find({
        archived: false
    });
}
```

Tests establish that archiving changes the document's state, removes it from the workspace and leaves ordinary documents visible.

The original request also requires users to retrieve archived documents through the archive.

Determine whether an existing archive operation supplies that capability, whether it includes the newly archived document and whether the user can reach it through the supported interface.

If an existing archive view already fulfills that responsibility, requiring another archive implementation would introduce unnecessary work.

If the document disappears from the workspace and no supported operation allows the user to retrieve it through the archive, the solution leaves an explicit obligation unfulfilled.

The missing behavior may have no corresponding line in the proposed change.

The author's explanation is a useful lead. Check it against the actual behavior. A change calling the expected function can still omit required inputs, as in [a conversion that drops a customization](references/examples.md#a-conversion-that-drops-a-customization). Apply the same scrutiny to your own earlier judgments.

Consider the conditions that select different execution paths, including configuration, defaults, [supported environments](references/examples.md#a-dependency-combination-that-appears-to-expose-a-regression), failure handling and lifecycle transitions.

A function may exist without being registered. A configured option may never reach the component that consumes it. A correct operation may be available through one interface while [another supported entry point bypasses it](references/examples.md#a-shared-feature-that-works-through-only-one-entry-point).

Use existing abstractions and established guarantees to limit unnecessary investigation. Follow an implementation further when the relevant guarantee is uncertain, contradicted or affected by the proposed change.

## Examine missing obligations

Examine the ordinary workflow independently of the exceptional circumstances emphasized during development.

Consider an installation procedure supporting several operating systems and configuration options, adapted from the development of nextest's installation scripts.

The test suite examines numerous situations.

```text
Install a particular version.
Choose an alternative installation directory.
Handle an unsupported platform.
Handle an unavailable release.
Recover from an interrupted download.
Handle a timeout.
Reject an incomplete installation script.
```

The amount of verification suggests considerable attention to failure handling and configuration.

A new user following the ordinary installation instructions may supply none of these options.

Examine what happens when the user invokes the installer without additional arguments.

Determine whether it selects the appropriate release and platform, chooses the intended destination, installs the expected executable and provides the result described by the installation instructions.

In the original account, the ordinary no-option installation had been omitted from the automated verification despite extensive coverage of alternative options.

The omission established a verification gap. It did not independently establish that the ordinary installation was defective.

Distinguish the absence of an implementation from the absence of evidence about an existing implementation.

Consider whether the proposed solution makes the original operation unnecessarily difficult to perform, even when the underlying capability technically exists. Examine what an actual consumer must know, supply, coordinate or repeat to achieve the requested outcome.

Examine relevant entry points, default behavior, failure and recovery paths, existing data, installation and upgrade procedures, and [supporting instructions](references/examples.md#an-intentional-api-removal-with-obsolete-documentation) where these contribute to the obligation.

## Follow consequences beyond the changed implementation

Follow the property that changed until you reach a consumer that depends on it or a boundary that secures it. See [escaping across two interpreters](references/examples.md#escaping-across-two-interpreters) and [a packaging regression](references/examples.md#an-indirect-packaging-consumer).

Do not assume that every reference to a changed operation requires modification. Establish which consumers depend on the affected property and whether their existing behavior remains appropriate.

## Evaluate the combined effect of the work

A draft accepts 64 KiB of instructions. A retry system retains up to 64 KiB for the whole command result. Returning the full draft inside that result exceeds the limit before accounting for other fields. Try the largest supported input through the complete operation. A check at either limit in isolation can pass.

Other combinations change meaning without exceeding a limit. See [inherited settings](references/examples.md#inherited-settings-and-an-explicit-choice).

Consider comparable interactions between [background persistence and application shutdown](references/examples.md#two-individually-reasonable-changes-that-invalidate-one-another), retries and previously completed effects, configuration inheritance and explicit overrides, or shared state and independent consumers.

## Examine necessity and proportionality

Ask what obligation would be lost if the new machinery were removed. Compare [a fixed report field and a registry](references/examples.md#a-fixed-field-in-a-report). A larger change can be worthwhile if it eliminates a repeated burden. A smaller one can leave every caller to handle that burden.

## Evaluate comprehension and maintainability

Treat file size, repetition, complexity metrics, unfamiliar structure and the number of dependencies as reasons to investigate.

Determine what becomes unnecessarily difficult to understand, use, verify or modify.

A large file may contain a cohesive implementation. A collection of small files may distribute a single decision across many locations.

Follow [a realistic operation or modification](references/examples.md#a-maintainability-concern-supported-by-a-realistic-modification) through the system.

Identify where a contributor must rediscover a rule, coordinate related changes, remember an undocumented constraint or understand responsibilities unrelated to the change.

When maintainability is an objective of a redesign, compare the work required to make a representative change before and after it. Identify what a contributor must discover, understand, modify and verify. Establish where an omission could escape detection and where apparently local changes affect unrelated behavior.

Include work transferred to configuration, registration, generated artifacts, deployment, tests or other contributors. Distinguish mechanical obligations enforced by tools from decisions a contributor must remember and reproduce.

Changes in file counts, function lengths, dependency counts or lines of code can help locate differences. Explain which responsibility became easier to understand, enforce or change.

See [comparing the maintenance cost of two implementations](references/examples.md#comparing-the-maintenance-cost-of-two-implementations).

A history of corrections across several independent writers can establish a shared maintenance problem. Check whether a correction reaches all relevant paths and whether an independent variation stays local. Distinguish shared policy from generated files, genuine public contracts and deliberately independent checks.

A single file move and a batch of moves might already share the same path planner. The batch validates against the tree left by earlier moves and commits once. A single move can return the moved entry. Keep the planner and separate outcomes if a rule change reaches both and a change to the batch response affects only the batch. Consolidating both workflows further could hide those differences.

Look for knowledge that survived an extraction in the wrong place. See [a library with a command-line assumption](references/examples.md#a-library-that-still-speaks-for-one-caller).

A runtime failure need not have occurred before a consequential maintenance difficulty can be identified. A realistic modification that requires unnecessary coordination or recovery of hidden knowledge can provide sufficient evidence.

Separate project conventions, substantive difficulties and personal preferences. Explain which relationship creates extra work and how the proposed improvement reduces it. Identify any responsibility the simpler arrangement still needs to fulfill.

## Challenge correctness and the supporting evidence

Ask which mistake the proposed tests could share with the implementation. Use the original requirement, an independent observation or a case that separates the two interpretations. Reuse an existing trace unless the part it assumes is precisely what you need to check.

Select realistic cases that distinguish the required behavior from plausible errors.

A removed assertion may reflect an obsolete expectation. It may also remove the only verification of an obligation that remains required.

Consider whether the previous and revised verification would distinguish the consequential difference.

Avoid requiring execution of a defect when an applicable and unavoidable consequence is already established through inspection.

Distinguish an implementation error, an inadequate check, an unsupported expectation and an unresolved question.

A verification gap may prevent a confident conclusion about acceptance without independently establishing that the implementation is defective.

“I could not find a check that an interrupted upload preserves the destination” and “an interrupted upload corrupts the destination” need different evidence. Examine the actual failure path before making the second claim.

## Establish the relationship between a finding and the work

Determine whether an identified problem is introduced by the work, exposed through a new interaction, aggravated by the change, left unresolved within the requested scope or independent of it.

Check whether a change made a [previously unreachable condition possible](references/examples.md#an-existing-helper-with-a-new-caller).

## Review corrections and subsequent revisions

When reviewing a correction, recover the original problem and determine which obligation the change was intended to restore.

Examine [whether the original failure remains possible](references/examples.md#a-correction-that-resolves-the-previous-comment-but-leaves-the-failure-possible), whether the correction preserves neighboring behavior and whether it introduces additional responsibilities or unintended consequences.

Review the current revision. A comment can disappear because the code moved, a symptom was suppressed or the test stopped observing the failure. Accept a different correction when it meets the obligation. If the request covers previous findings, account for each concern and identify what remains open.

A revision can address every previous comment while introducing another consequential problem.

Avoid requiring an unrestricted repetition of unaffected review work when the previous evidence remains applicable and the request concerns a bounded correction.

## Establish and prioritize review findings

Treat a suspected problem as a claim requiring examination.

Identify the applicable obligation, affected consumer, conditions, consequence and evidence. Consider what would invalidate the concern, including an existing safeguard or a change to the requirement.

Distinguish confirmed defects, credible risks, missing verification, unresolved decisions and optional improvements.

An unsupported possibility should not acquire the significance of an established failure merely because its imagined consequence would be severe.

A credible risk may deserve attention before a failure is observed when the applicable conditions, mechanism and consequences are sufficiently established.

Consider the following review comment.

> Potential race condition in `saveDocument`. Use a mutex.

The comment leaves the competing operations, relevant state, practical consequence and basis for the proposed correction unclear.

Suppose the implementation permits editing during an asynchronous save and clears the unsaved indicator whenever a save completes.

Describe the actual failure and what would prevent it.

> **An earlier save can clear the unsaved indicator for a newer edit.**
>
> `saveDocument` submits the current contents and marks the editor as saved when the request completes. The editor remains editable while the request is pending.
>
> If the user creates revision 13 while revision 12 is being saved, completion of revision 12 clears the indicator even though revision 13 has never been submitted.
>
> Associate the acknowledgment with the submitted revision, or preserve an equivalent guarantee that newer edits remain marked as unsaved.

Examine whether the stated sequence is possible and whether another mechanism already preserves the required distinction before presenting the concern.

Prioritize findings according to their consequences, reachability, significance to the task and the confidence supported by the evidence.

Preserve distinct consequences or independently necessary corrections when grouping them would conceal important work.

## Communicate the review and conclude

Distinguish the required outcome from a preferred implementation. Leave room for another approach that fulfills the same obligation.

Give the reader a location or reproduction when it helps them verify the concern. Consolidate symptoms of a shared cause while preserving distinct consequences and corrections.

Keep straightforward findings concise.

> `parseDate()` receives the display string here, although its contract requires the original ISO value. Dates formatted according to the user's locale can fail to parse.

Distinguish defects that compromise acceptance, ordinary follow-up work and optional improvements. Explain why a remaining concern changes the acceptance decision when recommending further work.

During a subsequent review, verify the corrections and examine their consequences. Reopen previously accepted areas when the change affects them, the earlier evidence is inadequate or new information challenges the conclusion.

Avoid making acceptance depend on resolving every unrelated weakness discovered during the review. An appropriate solution can coexist with opportunities for further improvement.

Recognize when no actionable problem has been established. [A clean review is a legitimate outcome](references/examples.md#an-appropriate-solution-that-deserves-a-clean-review).

Conclude when the requested scope has been adequately examined, consequential questions have been resolved or accurately bounded, and further investigation is unlikely to materially change the assessment.
