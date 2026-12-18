---
name: compatibility-and-evolution
description: Plan or check a change to an API, format, dependency or extension point when existing consumers, saved information or deployment order could constrain it.
---

# Compatibility and Evolution

Identify who relies on the behavior, how independently they update and which commitments still apply. A compatible change preserves the meaning people depend on, including what happens when older software writes newer information.

## Identify existing commitments

Identify who or what consumes the behavior being changed. Consider relevant callers, integrations, independently released applications, extensions, [automation](references/examples.md#human-readable-output-consumed-by-automation), persisted information and established user workflows.

Distinguish documented guarantees, observed dependencies and incidental implementation details. Investigate the consequences of changing each. An undocumented dependency can have real consequences without requiring the implementation to preserve it indefinitely.

Before exposing a field or operation, identify the commitment it creates. A consumer that only needs the outcome of a change may have no use for a complete internal snapshot. If the consumer must reconstruct that historical state later, a pointer to today's value cannot fulfill the promise.

Establish how consumers are developed, distributed, upgraded and retained. Shared source code or a common repository does not establish that every participant can change at the same time.

When an implementation is private, all affected consumers can be changed together, and no existing data or external commitment requires the previous behavior, [update the affected code directly](references/examples.md#an-unnecessary-compatibility-layer). Avoid introducing compatibility machinery for hypothetical consumers.

## Establish the intended change

Consider an operation that returns every document in a workspace.

```typescript
async function getDocuments(): Promise<Document[]>
```

An additional requirement introduces pagination.

```typescript
async function getDocuments(
  page = 1,
  pageSize = 100
): Promise<Document[]>
```

Existing calls remain valid. However, a consumer that previously retrieved every document for an export may now receive only the first hundred and report a successful but incomplete result.

Establish whether returning the complete collection is an existing guarantee, which consumers depend on it, and how they will obtain the intended result after the change.

Evaluate additions as carefully as removals when existing consumers may depend on the [previous set of values](references/examples.md#introducing-a-new-protocol-state), available operations, accepted inputs or [default behavior](references/examples.md#changing-a-default-without-changing-an-interface).

When [correcting an existing defect](references/examples.md#an-incompatibility-that-should-be-introduced-deliberately), investigate whether consumers depend on the affected behavior and whether preserving it would undermine the correction.

Respect intentional changes to established behavior. When a requested change conflicts with an existing commitment, explain the consequences and establish how the commitment should evolve.

An existing test is evidence of prior behavior. If preserving it imposes a substantial cost, establish the purpose, affected users and authority to change it. For example, an unchanged submission might once have been rejected to avoid recording a modification. If the owner now wants a successful receipt, preserve the editor and revision and make “unchanged” visible to consumers. Change the test deliberately.

## Evaluate compatibility in the required directions

Identify which producers, consumers, versions and representations must interact before, during and after the change.

Consider independently upgraded participants, supported upgrade paths, [skipped releases](references/examples.md#a-persistent-format-migration-that-users-can-skip), delayed messages, retained data and rollback where relevant.

Compatibility with the immediately preceding version may be insufficient when information created by earlier versions remains in use.

Distinguish the ability to compile, load, communicate, interpret information and preserve expected behavior. Evidence establishing one of these properties may leave the others unresolved.

Evaluate the combinations that follow from supported use and deployment conditions. Avoid creating obligations for combinations the system has no reason to support.

## Preserve information and meaning

Consider an application that initially stores documents in the following form.

```json
{
  "title": "Project notes",
  "content": "Initial discussion"
}
```

A newer version introduces annotations.

```json
{
  "title": "Project notes",
  "content": "Initial discussion",
  "annotations": [
    {
      "text": "Review this paragraph",
      "position": 12
    }
  ]
}
```

An older application may successfully open the newer document while ignoring annotations. Saving the document after changing its title may discard every annotation if the application reconstructs the document from the fields it recognizes.

Preserving unfamiliar information may be appropriate when its meaning remains valid. If the older application replaces the document content, existing annotation positions may no longer be meaningful.

Establish what information must survive and which operations can safely be performed by participants with different capabilities.

Establish the meaning of absent, explicit, defaulted and unfamiliar values before introducing conversions or defaults. Supplying a value where information was previously absent can change the meaning of an operation, particularly when updating previously stored information.

Consider an operation that updates an existing user profile.

```json
{
  "displayName": "Alice"
}
```

Suppose the existing profile has the following values.

```json
{
  "displayName": "Alicia",
  "notificationsEnabled": true
}
```

A new implementation introduces a default during input processing.

```typescript
const notificationsEnabled =
  input.notificationsEnabled ?? false;
```

If the operation is intended to preserve unspecified properties, applying this default during the update may silently disable notifications for existing clients that have never supplied the new field.

An absent property may mean that the existing value should be preserved. An explicit `false` may express a deliberate change. An explicit `null` may carry another meaning, depending on the established contract.

A default appropriate when creating a new record may be inappropriate when modifying an existing one.

Preserve these distinctions throughout the operations that interpret and transform the information.

When a representation cannot preserve the required information or behavior, make the limitation explicit. Consider an appropriate conversion, restricted operation, capability requirement or clearly communicated incompatibility.

Preserve the user's working state as well as their files. A temporary project selection can change which workspace opens next. Identify what is remembered, when it is restored and whether an experimental action changes the ordinary workflow beyond its intended scope.

## Design the transition

Consider a change to the format used to store application documents.

Updating the reader and writer together may be sufficient when one application controls the complete transition.

If independently updated applications share the same documents, introducing a writer that produces the new format before the required readers can interpret it may prevent existing consumers from continuing their work.

Where necessary, introduce support for reading the new representation before relying on it for new writes. Establish how existing information will be converted, how intermediate states will be handled, and when the previous representation can be retired.

During transitions that support multiple representations, establish which information is authoritative at each stage, which participants may write each representation, and how conflicting or incomplete updates are resolved. Avoid allowing temporary compatibility mechanisms to create independently evolving versions of the same fact.

Account for interruption, repeated execution, partial completion and recovery where they can affect correctness.

Consider what remains after reverting the implementation. Restoring an earlier executable does not necessarily restore the information, contracts or external effects that existed before a change.

Consider operations that began under the previous implementation and remain unfinished, unacknowledged or eligible for retry when the new implementation takes over.

A transition can preserve stored data while changing the interpretation of a pending operation, a retained outcome or a configuration document. Establish what the new implementation can recognize and what an operator or caller must do when recognition is impossible.

When a coordinated transition is appropriate, make its prerequisites, interruption behavior and recovery procedure available to the people performing it. Avoid introducing permanent compatibility machinery when a bounded transition satisfies the actual commitments.

A service changes how it identifies repeated requests. An operation completed under the previous version may still have a client waiting for its response. Rejecting that client's retry does not establish that the original operation failed.

See [an operation crossing a deployment](references/examples.md#an-operation-crossing-a-deployment).

## Enable independent extension

Consider an existing storage interface.

```typescript
interface DocumentStorage {
  save(document: Document): Promise<void>;
  load(id: string): Promise<Document>;
}
```

A new feature requires searching documents.

Adding a required search operation to this interface imposes a new responsibility on every implementation, including existing implementations that may have no suitable search capability.

If search is an independent capability needed by particular consumers, it may be appropriate to express it separately.

```typescript
interface SearchableDocuments {
  search(query: string): Promise<Document[]>;
}
```

Consumers that require search can depend on that capability without imposing it on every existing storage implementation.

If searching is an essential new guarantee of every supported implementation, establish that guarantee deliberately and provide an appropriate transition for existing participants.

Preserve useful default behavior for consumers that do not require additional capabilities.

Establish how participants discover supported capabilities, how they behave when a capability is unavailable, and how unfamiliar extensions are handled where interoperability requires it.

When extensibility is an established requirement, verify that an independent consumer can exercise the extension mechanism without modifying unrelated internals or depending on undocumented behavior.

For example, follow the work of adding a supported format through the public extension point. If the extension author must also patch a private dispatch table, the advertised extension point leaves part of the work undocumented. An explicit central registration can be appropriate when the project owns all formats and promises no independent extension.

Avoid introducing extension infrastructure solely because additional implementations can be imagined.

## Manage compatibility and deprecation

Establish what each compatibility mechanism preserves, where it applies, and what would justify its continued existence or removal.

Keep compatibility concerns close to the boundary where different representations or behaviors meet. Avoid distributing historical exceptions throughout otherwise unrelated operations.

Before deprecating an operation, establish what consumers should use instead, whether the replacement satisfies their relevant needs, and how they can migrate.

Distinguish discouraging new usage, ending support and removing functionality. Communicating a deprecation does not establish that existing consumers have migrated.

Reassess existing compatibility mechanisms when the work directly affects them. Identify the consumers, representations or transition conditions that still require each mechanism.

When retiring compatibility behavior, examine the available evidence of remaining usage, supported versions, historical data and previous migration commitments.

Account for the limits of that evidence. An absence of observed usage may reflect limited visibility into independently maintained consumers, infrequently accessed information or disconnected installations.

When the obligation ends and removal is authorized, retire the obsolete path and the machinery kept solely for it. If it must stay, make the conditions for reconsidering it discoverable.

Recognize when a long-term compatibility obligation is intentional. Avoid preserving obsolete mechanisms indefinitely simply because the circumstances behind their introduction are no longer understood.

## Verify continuity and change

Establish the relevant behavior before the change. Verify the requested new behavior and the existing guarantees that must remain intact.

Exercise representative consumers through the interfaces they actually use. Where appropriate, retain unchanged consumer code, historical data, previous outputs or independent implementations as evidence of compatibility.

For a saved format, check the relevant sequence of reading, editing, saving and reopening through supported versions. Compare what the consumer can still do with the data. A successful parse alone can miss loss on the next save.

[Trace intentional changes](references/examples.md#an-incomplete-dependency-migration) through affected wrappers, conversions, generated artifacts and consumers. Establish that obsolete behavior has been removed where required and that compatibility mechanisms do not silently restore behavior the change was intended to replace.

A producer starts saving format 3. Its schema still specifies 2. Updating that declaration and checking it against the producer fixes one dependency. If a checked-in client is generated from the schema, use its existing generator and verify the resulting declaration and a representative response. A separately distributed client may still need a coordinated release. Report the boundary you actually checked.

Finish that chain before calling the change complete. Replacing the generator is a separate decision unless it prevents the required correction.

Distinguish demonstrated compatibility from compatibility inferred through inspection. Communicate the versions, operating conditions, consumers and transition paths that remain unverified.

## Communicate the consequences

Explain consequential changes to existing guarantees, including who is affected, what remains supported, what has intentionally changed and what action consumers may need to take.

Keep communication proportionate to the impact of the change. An internal refactoring that preserves observable behavior may require little additional explanation. A change affecting independently maintained consumers or retained information may require migration guidance, release documentation or explicit coordination.
