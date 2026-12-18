---
name: abstraction-and-ownership
description: Decide where rules, state and resource lifetimes belong. Evaluate duplication, coupling and interface guarantees when adding a feature, copying a pattern or separating responsibilities.
---

# Abstraction and Ownership

Start with a supported operation. Identify the decisions it makes, who has the information and authority to make them, and what callers must know for correct use.

## Establish ownership

Identify where relevant knowledge, rules, state and behavior already reside. Examine existing consumers, representations, conventions and extension mechanisms before introducing another owner.

Distinguish defining a rule, evaluating it, communicating its consequences and enforcing it. These activities may belong to different parts of the system.

Consider an application that prevents overlapping reservations for the same room.

The interface can display availability and explain why a requested interval is unavailable. The application can express the reservation policy. Establishing that two overlapping reservations cannot both succeed requires enforcing the rule where competing changes can be coordinated.

Checking availability before saving a reservation may leave a period during which another reservation can be accepted.

Establish the guarantee at a point capable of maintaining it under the supported operating conditions. Preserve earlier checks when they serve a distinct purpose, such as providing immediate feedback.

Identify when a responsibility requires [coordination between several participants](references/examples.md#a-shared-responsibility-implemented-independently-at-every-layer). Make the division of responsibilities and the guarantees between them explicit.

## Decide what must survive failure

Identify what must commit together and what must survive the other's failure. If an audit must record even an interrupted attempt, creating its only record inside the transaction that can roll back loses that evidence. Where the obligation covers only committed changes, a single transaction may be exactly right.

Consider an operation that publishes a document.

Recording the published revision and updating the publication state may need to succeed together. Sending a notification and refreshing a search index may have different completion and recovery requirements.

If publication must remain successful when notification delivery fails, coupling publication success to delivery introduces an unnecessary dependency. If the system guarantees that every publication produces a notification, simply scheduling notification work after publication may leave an opportunity for that work to be lost.

Establish which obligations must be secured as part of publication and which may be fulfilled independently afterward.

Avoid concentrating unrelated behavior in a central component merely to establish a single owner.

## Distinguish shared knowledge from similar code

Identify which corrections must reach every implementation and which changes should remain independent. Consider whether the implementations share a rule, a mechanism, a representation, an incidental sequence of operations, or only a superficial resemblance.

Consider two operations that currently permit editing and deleting a document only while it is a draft.

```typescript
function canEditDocument(document: Document) {
  return document.status === "draft";
}

function canDeleteDocument(document: Document) {
  return document.status === "draft";
}
```

Their implementations are identical. Whether they express the same policy depends on the rules governing editing and deletion.

If an established immutability rule governs both operations, sharing that rule can ensure consistent behavior. If editing and deletion have independent permissions and reasons to change, preserve their separate decisions.

The meaning of a draft may still be shared even when the policies governing the two operations remain independent.

Extract the common responsibility that the evidence supports. Preserve meaningful differences between consumers.

Distinguish a single authoritative definition from a single executable implementation. Independently maintained implementations can share a specification, data contract or conformance suite when sharing executable code would introduce inappropriate coupling or undermine their independence.

When separate implementations are intentional, establish how corrections to shared rules will reach the affected implementations and how their agreement can be verified.

Recognize that independent implementations may be necessary when one exists to verify the correctness of another.

## Reconsider a pattern before copying it

Consider a service with several commands for editing a draft. Adding last-editor attribution required every policy writer to update both the stored row and the returned value. When a new policy is added, copying a working handler would duplicate that obligation again.

Give the accepted edit one place to establish the revision, time and editor. Keep the rule that an execution profile must still be usable with the operation that requires it. A help policy has no reason to know about execution profiles. If text edits and policy edits persist different fields, they can share the transition without sharing every storage detail.

Look for this evidence in actual corrections and change history. A precedent can fit its original use and become costly when repeated. A similar-looking sequence with independent reasons to change may remain clearer in each caller.

## Design abstractions around their consumers

For example, consider an operation that saves a document.

```typescript
const writer = await storage.open(document.id);

await writer.begin();
await writer.writeMetadata(document.metadata);
await writer.writeContents(document.contents);
await writer.updateIndex();
await writer.commit();
await writer.close();
```

If every caller must perform the same sequence, understand the same failure behavior and coordinate the same cleanup, an operation that establishes those guarantees internally may be more useful.

```typescript
await storage.saveDocument(document);
```

Establish what successful completion means and how failure is communicated. The simpler call is valuable when its implementation fulfills the responsibilities its callers previously had to manage.

If a caller needs to save multiple documents within one transaction, preserve the ability to coordinate that larger operation at an appropriate boundary.

A single consumer can justify an abstraction when it expresses an important concept, protects an invariant, isolates a difficult responsibility or makes the surrounding operation easier to understand.

An operation that forwards a call may preserve a stable contract, isolate an independently changing dependency or provide a meaningful domain operation. When it serves no such purpose and requires the reader to navigate elsewhere to understand the same behavior, reconsider whether it earns its place.

Prefer an explicit sequence when readers can see the effects and callers can reliably meet the obligations. A callback can earn its place when the enclosing operation must control a lifetime or ordering, such as running a policy check under a transaction's locks. Keep the feature decision visible. If callers have to reconstruct a framework to learn when their code runs, reconsider the boundary.

## Preserve meaningful behavioral distinctions

Establish the guarantees consumers depend on, including relevant inputs, outputs, ordering, completion, failure behavior, consistency, side effects and resource ownership.

Examine whether implementations intended to share an interface satisfy those guarantees under the circumstances in which they will be used.

Two operations may expose identical signatures while providing materially different behavior. An operation that returns after persisting a document and one that returns after scheduling its persistence communicate different guarantees to their consumers.

Represent those differences explicitly when they affect how callers must behave.

Avoid forcing unrelated implementations into a common interface that requires callers to discover which implementation they received and compensate for its particular behavior.

Preserve distinctions that consumers need to make correct decisions. Keep implementation details private when consumers have no reason to depend on them.

Try substituting one implementation at a real call site. A sender may release its source file after the receiver confirms a durable save. A transport that only queues a path still needs the file after the call returns. If both expose the same send operation, what evidence allows the caller to release it? A receipt or a separate completion operation may express the distinction. If every implementation already guarantees durable delivery, callers can ignore the queue.

## Organize state and resource lifetimes

Identify the authoritative representation of each independently changing fact. Distinguish current state, derived information, cached representations and historical snapshots.

Establish how other representations remain consistent, how stale information is recognized, and which operations are permitted to change the authoritative state.

[Place state at a scope capable of maintaining the relationships it must coordinate](references/examples.md#state-that-requires-coordination). Keep independent state local to the responsibilities that require it.

Establish who acquires a resource, who may use it, whether ownership is transferred, and who is responsible for ending its lifetime.

Consider a function that processes an open file supplied by its caller. The caller may intend to perform additional operations using the same file. Closing it inside the processing function would end a lifetime that the caller expects to control.

When the function opens a file solely to perform its own operation, it will ordinarily be responsible for closing it. A different arrangement is appropriate when the contract explicitly transfers ownership.

## Examine dependencies and change locality

Identify [dependencies expressed through shared assumptions](references/examples.md#hidden-dependencies-through-representation) as well as direct calls and imports.

[Keep feature-specific decisions close to the feature that requires them](references/examples.md#moving-feature-specific-decisions-out-of-shared-infrastructure). Preserve the independence of shared mechanisms from the particular consumers that use them.

When [several entry points perform the same underlying operation](references/examples.md#two-input-formats-one-underlying-rule), identify the guarantees that must hold regardless of how the operation was initiated. Keep the responsibilities particular to each entry point separate where their behavior legitimately differs.

Distinguish necessary changes to genuine contracts and their consumers from changes caused by misplaced responsibilities.

Physical separation alone does not establish independence. Organizing code into additional files, directories, packages or services is useful when it improves the relationships between responsibilities and reduces the knowledge required to work with them.

## Reconsider existing abstractions

[Additional flags, exceptions, caller-specific branches](references/examples.md#an-abstraction-that-has-outgrown-its-purpose), repeated conversions and methods that merely forward operations can indicate that an abstraction no longer fits its use. Investigate what each variation represents before deciding how to change it.

When useful, examine the individual behavior each consumer would require without the existing abstraction. Identify what would remain genuinely common and what the abstraction currently forces together.

Consider the knowledge required to use the abstraction correctly. Can a contributor understand an ordinary operation without learning about unrelated capabilities, reconstructing an execution sequence or discovering which combinations of options are meaningful?

Examine where the abstraction places decisions about ordering, failure, repetition and completion. A mechanism can remove repeated code while leaving every caller responsible for understanding the coordination it was intended to provide.

Compare the existing arrangement with explicit operations and smaller shared helpers. Establish which guarantees each alternative enforces, which obligations remain with the caller and how an omission would be detected.

A shared operation can justify substantial internal complexity when its consumers receive a clear and reliable guarantee. Conversely, a small abstraction can impose considerable difficulty when its behavior depends on knowledge scattered among its callers.

Suppose several commands must acquire the same locks in the same order and verify authority after acquiring them. A shared operation that establishes these conditions before invoking a command's mutation can prevent a consequential omission.

If another command needs only the common input validation, routing it through the complete operation may introduce irrelevant callbacks, options and failure behavior. Sharing the validation independently may better express what the commands have in common.

See [choosing between shared orchestration and explicit operations](references/examples.md#choosing-between-shared-orchestration-and-explicit-operations).

Respect the authorized scope of the work. The discovery of a broader architectural problem does not itself authorize a redesign.

## Evaluate the resulting boundaries

Consider a realistic correction that should reach multiple consumers. Identify where it would be made and whether each affected consumer would receive the correction.

Consider a realistic variation that should affect only one consumer. Identify whether the change can remain local without modifying unrelated behavior.

Use existing requirements, consumers, defects and change history to ground these comparisons. Avoid implementing hypothetical features solely to demonstrate extensibility.

Read the design as the person implementing the next supported operation. Which guarantees come with using the boundary? Which decisions remain yours, and what could you accidentally omit? Keep the existing design when it already makes the work clear and safe.
