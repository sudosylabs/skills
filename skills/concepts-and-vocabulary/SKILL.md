---
name: concepts-and-vocabulary
description: Choose or revise names when a reader could mistake a value’s role, units, ownership, timing or the effect of an operation. Check names in use before renaming.
---

# Concepts and Vocabulary

Read a declaration with a representative caller. What would a newcomer believe they can do with the value or rely on after the call? Establish that fact before naming it.

## Establish the concept

Identify the underlying concept, its role in the operation, and its relationship to the surrounding information and behavior.

Choose words that express those distinctions, then construct a name appropriate to the language, project and intended audience.

Consider two values involved in determining an operation's timeout.

```typescript
const timeout = config.timeout ?? defaultTimeout;
const timeout2 = Math.min(timeout, maximumTimeout);
```

Both values represent durations, but they serve different roles.

```typescript
const requestedTimeout =
  config.timeout ?? defaultTimeout;

const effectiveTimeout =
  Math.min(requestedTimeout, maximumTimeout);
```

The names communicate which value is selected before applying the limit and which value governs execution.

If the distinction between an explicitly requested timeout and a defaulted timeout matters, preserve that distinction as well. A name suggesting an explicit request may be misleading when the value was supplied automatically.

## Understand the existing vocabulary

Examine how the project, its users and its surrounding ecosystem describe the concepts involved.

Use established domain terminology when it accurately represents the behavior. Preserve familiar language conventions, mathematical notation and technical vocabulary where they help the intended reader recognize a concept.

For example, an application may use the terms workspace, project and session. These may describe the same concept inconsistently, or they may represent different scopes, identities and lifetimes.

Establish their meanings through the behavior and relationships they represent. Preserve meaningful distinctions and resolve unnecessary inconsistencies within the authorized scope.

Introduce a new term when it identifies a meaningful distinction the existing vocabulary cannot express adequately. Establish what the term means, how it differs from related concepts, and whether someone familiar with the problem would recognize the responsibility it describes.

Follow the same concept through the user interface, public contract and implementation. A label such as “version” might refer to a published document or to the current edit counter. When publishing and editing advance them differently, use distinct terms at the places where someone must choose. Translate at a boundary when the external vocabulary is fixed.

## Express roles and relationships

Consider whether the reader needs to distinguish [their origin, destination](references/examples.md#names-that-depend-on-the-callers-perspective), authority, [units](references/examples.md#identical-representations-with-different-units), representation, lifecycle or point in time.

Values of the same type may serve materially different purposes.

```typescript
function transfer(
  firstDeviceId: string,
  secondDeviceId: string
)
```

The parameters identify devices, but their relationship remains unclear.

```typescript
function transfer(
  sourceDeviceId: string,
  destinationDeviceId: string
)
```

The direction of the operation is now apparent from the declaration.

Examine the [corresponding call sites](references/examples.md#an-ambiguous-boolean-argument). Where the language, existing contract and surrounding code permit, make the relationship apparent where callers supply the values.

When a value changes meaning during an operation, consider whether a separate name would make that transition easier to follow.

For example, `updatePostgresUserRow` may accurately describe an operation responsible for modifying a particular database representation. A caller concerned with updating a user's profile may have no reason to know which database performs the operation. At that level, `updateProfile` may communicate the responsibility more accurately.

## Communicate the behavior of operations

Distinguish calculations, observations, requests, mutations, scheduling and completion when those differences affect how the operation should be used.

Consider what this call promises.

```typescript
await saveDocument(document);
```

A caller may reasonably expect the document to have been saved when the operation completes.

If completion only means the write was queued, make that visible at the call site.

```typescript
await enqueueDocumentWrite(document);
```

Establish the actual contract before choosing the name. An operation that internally uses a queue but waits for successful persistence may still appropriately be called `saveDocument`.

Express the behavior available to the caller. Keep internal implementation choices out of the name when they do not affect that behavior.

Apply the same reasoning to operations that retrieve information, create resources, modify existing values, initiate background work or return partial results.

## Make conditions and states understandable

Distinguish observed facts, calculated conditions, permissions, capabilities, intentions and completed actions.

Consider the evidence used to name this condition.

```typescript
const isConnected = device.lastSeenAt !== null;
```

The presence of a previous observation establishes that the device has been seen. It does not necessarily establish a current connection.

If the operation requires historical information, a name such as `hasBeenSeen` may be appropriate.

If it requires current connectivity, the underlying condition may be insufficient. Renaming the variable would leave the behavioral problem unresolved.

If a retry returns `changed: true`, clarify whose action changed state. “The original save changed the document” and “this request wrote the document again” imply different notification behavior. Name the original result and the replay separately.

## Evaluate names in context

Use concise names when the surrounding context establishes their meaning. Provide additional information when a name travels across a wider scope or appears alongside similar concepts that must be distinguished.

For example, `x` and `y` may be immediately recognizable in a coordinate calculation. Expanding them into lengthy descriptions of coordinates may introduce unnecessary reading effort.

[Remove words that merely repeat information](references/examples.md#words-that-add-length-without-adding-meaning) already established by the surrounding scope, type or operation, unless that repetition prevents a realistic misunderstanding.

## Recognize the limits of naming

A clearer name can expose an existing concept. It cannot establish a guarantee that the implementation does not provide or recover information that the representation has discarded.

When a name is difficult to choose, investigate whether the underlying concept is unclear, the operation combines unrelated responsibilities, or a single value represents several different meanings.

A single “transfer” value might stand for the file being sent, the current attempt and an earlier delivery receipt. Calling it `TransferContext` leaves the reader to work out which attempt a cancellation affects. Recover the distinction before naming it.

For example, repeatedly expanding a function name to describe validation, persistence, notification and synchronization may indicate that the responsibilities of the operation need examination.

It may also represent a legitimate higher-level operation with a recognizable domain meaning. Establish which interpretation applies before restructuring the code.

## Rename responsibly

Preserve existing names that communicate their meaning adequately. A personal preference for another word, a longer description or a different naming convention is insufficient justification for introducing change. Establish what misunderstanding the proposed vocabulary resolves.

Examine the consumers and representations affected by the rename. Consider public interfaces, [named arguments](references/examples.md#a-descriptive-rename-that-breaks-consumers), persistent fields, serialization, configuration, generated code and indirect references where relevant.

Distinguish internal vocabulary from externally required terminology. An internal name may be improved while an existing external representation remains unchanged.

Keep terminology consistent across the relevant operation without expanding a focused task into unrelated repository-wide renaming.

Verify that the revised names accurately express their meanings at the points where readers encounter them and that the change preserves the intended behavior.
