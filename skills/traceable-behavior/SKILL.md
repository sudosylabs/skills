---
name: traceable-behavior
description: Make an operation discoverable across components or time when registrations, deferred work, retries, cancellation or overwritten results obscure what happened or where to change it.
---

# Traceable Behavior

Start from something a contributor can recognize, such as a menu label, a saved record or a notification. Follow one real operation to the consequence the consumer cares about. When the evidence already explains the path, concentrate on making the hard relationship recoverable for the next reader.

## Make features discoverable

The terminology used to describe a feature may differ from the terminology used internally to implement it. Preserve recognizable connections between them.

Use established project conventions for naming, organization, registration and navigation. Place implementation where contributors familiar with those conventions would reasonably expect to find it.

Consider an application that supports archiving documents through a menu and a keyboard shortcut.

```typescript
menu.add("Archive", () => executeCommand("document.archive"));

shortcuts.bind("Ctrl+Shift+A", "document.archive");
```

A contributor who finds either entry point can identify the command responsible for the operation.

An existing command registration mechanism might establish the connection to its implementation.

```typescript
commands.register("document.archive", archiveDocument);
```

The contributor can follow the command to `archiveDocument` and determine which entry points share its behavior.

If the project [generates command registrations from declarations](references/examples.md#changing-generated-code), make the relationship between the declaration and its generated behavior discoverable. Preserve the authoritative declaration instead of maintaining an additional manual mapping.

A change to the keyboard shortcut should be distinguishable from a change to the meaning of archiving a document.

## Make the operation understandable as a whole

Distinguish what an individual component does from the role it plays in the larger operation.

Trace the decision as well as the calls. In [an undo operation](references/examples.md#what-an-undo-operation-should-count), the reader needs to know whether a counter measures user actions or outstanding changes. Follow the counter to the code that uses it to decide whether to save.

When adapting an existing implementation, establish which parts of its behavior apply to the new operation before reproducing them.

## Make relationships across boundaries discoverable

Where behavior crosses an implementation boundary, make it possible to determine what initiates the interaction, how the participating components are selected, what information passes between them and which consequences follow.

Pay particular attention to relationships that ordinary source navigation may not reveal, including dynamically selected implementations, framework callbacks, event subscriptions, generated code and configuration-dependent behavior.

Distinguish an available implementation from one that participates in the operation being examined. [Registration, configuration, initialization and runtime conditions](references/examples.md#an-implementation-that-is-never-registered) may determine which implementation actually executes.

Keep a protocol's response to a missing value separate from the meaning of that value in the underlying operation. See [two fallbacks with different responsibilities](references/examples.md#two-fallbacks-in-an-editor).

## Follow consequential state and data

Identify where information that influences the behavior is established, transformed, persisted, observed and replaced.

Consider relationships communicated through shared state, storage, caches, configuration and derived values, particularly when the operation producing a change does not directly invoke the operation observing it.

For example, saving a record may update the database, send an invalidation and cause a view to fetch it again. A caller searching for a direct call from the writer to the view will find none. Make the shared record identity, the event and the refresh path easy to locate from either end. Check what happens when the view already holds a newer value.

Distinguish [changing a value](references/examples.md#two-ways-of-updating-the-same-record) from making that change visible to a particular consumer.

Consider a form whose submission button should be enabled when the form is valid and a submission is not already pending.

An implementation might update the button in response to several events.

```typescript
onValidationChanged(updateSubmitButton);
onSubmissionStarted(updateSubmitButton);
onSubmissionFinished(updateSubmitButton);
```

Understanding the button's behavior requires determining which changes invoke `updateSubmitButton`, how its result is calculated and whether every relevant change reaches it.

Where the framework supports derived values, the relationship may be expressed directly.

```typescript
const canSubmit = computed(() =>
    form.isValid && !submission.isPending
);
```

A contributor can determine what influences the button's availability without reconstructing the sequence of events used internally to recompute it.

The event-driven implementation may remain appropriate when the operation has additional consequences, requires explicit scheduling or participates in an established interaction that a derived value cannot express.

Choose the form that makes the relevant dependency understandable while preserving the required behavior.

Consider [when consumers observe updated information](references/examples.md#a-configuration-change-that-appears-ineffective), whether they retain earlier values and what causes those values to be refreshed or replaced.

## Make ordering and timing understandable

Distinguish when an operation is declared, registered, initiated, executed and completed wherever these moments differ.

Where behavior depends on one operation preceding another, establish [what provides that ordering](references/examples.md#an-operation-inside-a-transaction).

A notification queued before a write commits can prompt a reader to fetch old data. Where callers rely on committed state, identify the mechanism that orders these effects and what happens if delivery fails. Compare [declaration and execution order](references/examples.md#when-declarations-run-and-when-reports-are-ready).

Establish what returning from a function, resolving a promise, receiving a response or completing a callback means for the consumer.

Allow readers to stop following an operation at a boundary whose guarantees establish what they need to know. Expose implementation details when they materially affect the surrounding behavior or the change being made.

### Establish when a decision applies

When behavior depends on changing conditions, establish which observation governs the decision and when that observation must be made.

A condition can change while an operation waits, even when nobody modifies the underlying record. A scheduled start can arrive, a lease can expire or a deadline can pass.

Distinguish the time an operation was requested, the time a fact became effective, the time a decision was made and the time its outcome was recorded where those distinctions affect behavior.

Establish which participant can reliably determine the relevant condition. Different participants may observe different times, revisions or states. A timestamp that correctly records an event may be unsuitable for deciding whether another operation is currently permitted.

Preserve deliberate snapshots and historical observations. Use a fresh observation where the operation depends on current conditions. Establish how long that observation remains sufficient and what provides the required coordination.

A worker waits for exclusive access to a resource before starting a job. Its permission to start expires during the wait.

A check performed before waiting cannot establish permission at the eventual start if the contract requires permission at that instant.

A report requested for the end of yesterday presents a different requirement. Replacing the report's cutoff with the current time would change the question it answers.

See [a decision that changes while waiting](references/examples.md#a-decision-that-changes-while-waiting).

## Preserve the identity of an operation over time

Distinguish information captured when work begins from information observed when it completes.

Consider an editor that permits a user to continue editing while a document is being saved.

```typescript
async function saveDocument() {
    await storage.save(editor.content);

    editor.markSaved();
}
```

Individually, the operations appear straightforward.

Consider the following sequence.

```text
Revision 12 is submitted for saving.
The user makes another edit.
The editor now contains revision 13.
Saving revision 12 succeeds.
The editor marks itself as saved.
```

The successful save establishes something about revision 12. The editor now contains revision 13.

Where the editor already maintains revisions, the relationship might be expressed more precisely.

```typescript
async function saveDocument() {
    const snapshot = editor.snapshot();

    await storage.save(snapshot.content);

    editor.recordSavedRevision(snapshot.revision);
}
```

The acknowledgment is associated with the revision submitted for saving. The editor can determine its current status according to its established revision-tracking rules.

If the system permits overlapping saves, establish how their completion order affects the persisted document and the editor's understanding of its state. Recording revision identifiers alone does not establish which write ultimately persists.

An editor that prevents modification while saving may have no need for this additional distinction.

## Follow a retry across later changes

Suppose a save based on revision 12 succeeds at 13, but its reply is lost. A colleague edits the document at 14. An authorized retry with the same command identity should recover the original receipt if that is the contract. Returning 14 as the outcome of the save invents history. Applying the change to 14 could overwrite the colleague's work.

Keep the submitted values, expected revision and retry identity together. Recheck current authority before disclosing a retained outcome. Evaluate a new change against authoritative state. Keep the client's newer view when an older receipt arrives.

Establish whether the original target must still exist for a completed outcome to be recovered. A later deletion, replacement or expiration may prevent a new operation while leaving an earlier result meaningful.

Distinguish permission to perform a new operation from permission to retrieve information about an earlier one. Apply the relevant disclosure rules before returning retained information.

See [recovering an outcome after the target disappears](references/examples.md#recovering-an-outcome-after-the-target-disappears).

Follow each consequential interruption. What might have completed, what evidence survives and how can someone recover? A timeout while committing leaves a different question from a confirmed rollback. A missing update on screen can also mean [a later refresh replaced it](references/examples.md#a-notification-overwritten-by-refresh).

## Make lifetimes and incomplete work understandable

Identify what keeps the work active, what can end it, how completion or failure is observed and what happens when its result is no longer needed.

If closing a window should stop its background task, follow the close action through cancellation to the last possible write. If the task is supposed to survive the window, locate the owner that will report a failure and release its resources.

A registration may remain active after the operation that established it has finished. [Repeated initialization](references/examples.md#a-listener-registered-repeatedly) may introduce additional registrations. A resource may still be in use after its initiating context has requested cancellation.

Distinguish requesting cancellation, preventing further work, waiting for termination, releasing resources and reversing completed effects when those distinctions influence behavior.

Cancellation may leave completed effects intact. Failure may occur after part of an operation succeeds. [Retrying an operation](references/examples.md#an-operation-that-partially-succeeds) may repeat consequences that have already occurred.

Check [who can release temporary resources](references/examples.md#cancelling-an-export) before adding cleanup. A request to stop and a guarantee that the worker has stopped can arrive at different times.

## Keep related behavior comparable

Keep corresponding stages recognizable when operations share behavior. Preserve deliberate differences in ordering, effects and guarantees.

For example, [saving a document and saving it under another name](references/examples.md#save-and-save-as) may share serialization and persistence while differing in destination selection, overwrite confirmation and whether the active document changes identity.

A contributor changing serialization should be able to identify where that change applies. A contributor changing destination selection should be able to determine which operations are affected.

Consider whether the implementation makes an intentional difference distinguishable from an accidentally omitted operation.

## Improve traceability proportionately

Identify the particular relationship a reader would struggle to discover or reconstruct before changing the implementation.

Consider whether the implementation requires a contributor to repeatedly reconstruct a relationship that the software could establish or enforce directly.

Avoid introducing speculative execution paths, lifecycle mechanisms or abstractions to accommodate interactions unsupported by the project's requirements or behavior.

When examining an interaction reveals an existing defect, distinguish the behavior-preserving improvement from the correction. Resolve each according to the authorized scope of the work.

Follow a realistic modification through the implementation. Determine whether a contributor can identify where the change belongs, which related behavior it affects and which independent behavior should remain unchanged.

Examine which details the contributor can safely ignore and which require unnecessary investigation.

When evaluating a proposed improvement, identify what the contributor can now discover, understand or modify that previously required unnecessary reconstruction.

Retain an existing implementation when its relationships are already understandable and its boundaries provide the guarantees readers need.

Stop when the identified comprehension difficulty has been resolved.
