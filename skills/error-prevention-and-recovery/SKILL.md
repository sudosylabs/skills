---
name: error-prevention-and-recovery
description: Prevent consequential mistakes and design proportionate validation, confirmation, undo, stopping, retry and resumption when operations can fail, be interrupted or partly complete.
---

# Error Prevention and Recovery

Identify the mistake or interruption someone could realistically encounter, what would be affected and whether the consequence can be reversed. Reduce the likelihood of an error at its source. Preserve useful work and provide a recovery path the operation can actually support.

## Diagnose the mistake

A person deletes a document while reaching for Download. Check placement, target bounds and changes during the approach. A person deliberately chooses Delete believing it removes a shortcut. Clarify the actual operation and affected object. A person typing into the wrong computer needs a reliable way to identify and leave the active mode.

The same confirmation dialog would address these cases poorly. Compare safer placement, a more accurate choice, a preview, a constraint or a reversible result. Consider the cost of the protection on every ordinary use alongside the likelihood, consequence and recoverability of the mistake.

For a reversible archive, an immediate action with a discoverable way to restore can be appropriate. Permanent removal of a shared collection may justify reviewing the affected records and confirming the scope before commitment. Keep an opportunity to abandon the operation. See [three removal decisions](references/specimens.md#choose-the-protection) and [a repeated warning](references/examples.md#a-repeated-warning).

## Preserve the person's answer

Distinguish a known invalid answer from incomplete input, a missing prerequisite and a failure to verify. If a service cannot check an address, avoid telling someone to change a potentially valid address. Explain what remains unknown and preserve the entered value when safe.

Give guidance early enough to prevent costly work. Let someone finish entering a value before interrupting them for an error that may disappear naturally. Identify affected fields and the correction, keep the rest of the form and return to a meaningful point. Revalidate conditions that may have changed. See [an unfinished date](references/examples.md#an-unfinished-date).

## Establish what remains under control

Consider importing 1,000 photographs. The library has accepted 540. One write is outstanding.

```text
Hide             Leave the import running
Stop importing   Request an end to further work
Resume           Continue from a supported checkpoint
Undo import      Reverse eligible changes from this import
```

Offer only the operations the product supports. A stop request can arrive after the next write commits. Communicate that stopping is underway and settle the count from the actual outcome. If the last write wins, the import may have completed. Compare [two possible outcomes at 540 and the final write](references/specimens.md#stop-a-partial-import).

When work continues outside the visible surface, preserve a way to inspect and control it. Decide which identity, permission, progress and draft must survive dismissal or restart. Reopening a window can be distinct from resuming an operation. Check the original job before starting another. See [a request after restart](references/examples.md#a-request-after-restart).

## Choose the safe next operation

After losing a delivery receipt, determine whether the recipient may already have the file. Checking an existing outcome, resuming the same transfer and sending another copy have different consequences. Establish what identifies the original operation, which data is safe to reuse and whether the approval still applies.

A retry can be appropriate when failure occurred before commitment or when repeated attempts reliably resolve to the same effect. If a prior effect remains possible and cannot be inspected, communicate the uncertainty and the cost of trying again. Do not promise safety based on a button label, a local timeout or a missing progress row. See [the second copy](references/examples.md#the-second-copy).

When a folder partly succeeds, preserve the successful items and identify what remains. A command to retry failed items should skip completed work unless the person explicitly intends replacement. Verify the destination after the retry, including pre-existing material.

## Make reversal match the action

One drag can generate hundreds of movements and still represent one choice. Preview the marker during the gesture. Commit on the supported completion event. On cancellation, restore the previous position without creating an undo entry. A move ending where it began may require no history at all.

If another person subsequently edits the marker's note, undoing the position should preserve that independent change. Restoring an old snapshot of the entire record could erase it. If both people edited the same position, establish the conflict rule before promising reversal. See [the marker exercise](references/specimens.md#undo-one-move) and [a later edit](references/examples.md#a-later-edit).

Some effects escape the product. Revoking a link can block further access without withdrawing downloaded material. Make the limit clear before someone relies on the action.

Protect a draft independently of undo history. Someone types 31 seconds without submitting it. Another editor changes the note. The stored position is still 18. Retain the typed 31 and the new note. Decide what should happen if dragging or undo would replace that draft. The example offers a choice to apply or discard it first.

Check the work performed as well as what remains. Two writes to the same name can leave one visible photograph. Compare an independent write journal with the inventory and inspect what the person can still do. A final total alone cannot establish that resumption skipped previously completed work.

## Follow recovery to its result

Exercise a plausible interruption just before and just after the point of consequence. Inspect the resulting objects, retained work and remaining routes. Compare a clean success as well. If the safeguard already protects the real risk without undue cost, preserve it. Avoid adding another confirmation, history system or automatic retry to handle an unsupported possibility.
