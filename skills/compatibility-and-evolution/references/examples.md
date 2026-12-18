# Compatibility and Evolution · supplementary examples

Choose a case by the question you need to resolve.

- [An unnecessary compatibility layer](#an-unnecessary-compatibility-layer)
- [Changing a default without changing an interface](#changing-a-default-without-changing-an-interface)
- [Introducing a new protocol state](#introducing-a-new-protocol-state)
- [A persistent format migration that users can skip](#a-persistent-format-migration-that-users-can-skip)
- [Human-readable output consumed by automation](#human-readable-output-consumed-by-automation)
- [An incomplete dependency migration](#an-incomplete-dependency-migration)
- [An incompatibility that should be introduced deliberately](#an-incompatibility-that-should-be-introduced-deliberately)
- [An operation crossing a deployment](#an-operation-crossing-a-deployment)

## An unnecessary compatibility layer

An internal function is renamed from:

```typescript
getUserById(id)
```

to:

```typescript
findUser(id)
```

The function is private to the application. All callers are known, updated and deployed together. Its name is not used in persistent data, external integrations or dynamic registration.

An agent introduces:

```typescript
function getUserById(id: string) {
  return findUser(id);
}
```

The wrapper serves no established consumer and introduces another operation future maintainers must understand.

Updating the known callers directly is sufficient.

Now consider the same change in a published library consumed by independently maintained applications.

The existing name may need to remain available during a migration period.

**Teaching objective:** Establish a real compatibility obligation before introducing machinery to satisfy it.

## Changing a default without changing an interface

A document export operation includes an optional parameter.

```typescript
exportDocuments({
  includeArchived: false
});
```

Historically, callers omitting the parameter receive only active documents.

A new requirement allows archived documents to be exported.

An agent changes the default to `true`.

Every existing caller continues to compile and execute.

However, scheduled exports and automated reports that previously excluded archived documents now include them.

Determine whether the requested feature is the ability to include archived documents or a deliberate change to the default export policy.

Test both callers that explicitly choose a value and callers that rely on the existing default.

**Teaching objective:** An omitted argument can represent an established behavioral commitment.

## Introducing a new protocol state

A file transfer protocol introduces a `paused` state.

An older client recognizes:

```text
pending
running
completed
failed
```

Its existing implementation treats every unrecognized state as a failure.

Simply adding the new value to the shared protocol definition does not establish that previously released clients understand it.

Investigate which versions must interact and what an older client can safely communicate or perform when encountering a paused transfer.

Mapping `paused` to `running` may also be misleading if the older client subsequently expects progress or permits operations that are no longer valid.

Depending on the requirements, the new state may require capability detection, a deliberate restriction, an appropriate representation for older clients or a coordinated upgrade.

**Teaching objective:** Establish the behavioral consequences of unfamiliar information before selecting a compatibility strategy.

## A persistent format migration that users can skip

An application previously stored preferences in a legacy format.

Version 2 introduces support for a new representation and migrates existing preferences when the application starts.

Version 3 removes the legacy reader because the migration was released several months earlier.

A user upgrades directly from version 1 to version 3.

Their preferences remain in the original representation because version 2 was never executed.

Investigate whether intermediate releases are guaranteed to run, which upgrade paths the application supports, and whether existing information remains recoverable.

This example is inspired by Mozilla's [migration instructions for Firefox extensions](https://blog.mozilla.org/addons/2017/09/08/last-chance-migrate-user-data/). The replacement extension mechanism could not read legacy preferences directly, so the opportunity to transfer that information depended on an earlier implementation still being available.

**Teaching objective:** Releasing a migration does not establish that the migration has occurred.

## Human-readable output consumed by automation

A command-line tool currently prints:

```text
Processed 42 files
```

A new release changes it to:

```text
42 files processed successfully
```

For a human reader, the information appears equivalent.

An existing script extracts the file count from the second word of the original output.

The script now produces incorrect results.

Investigate whether the output is intended for automation, whether existing consumers rely on its structure, and whether a stable machine-readable interface already exists.

Git's [`status --porcelain`](https://git-scm.com/docs/git-status) is a useful real-world example. It provides an output format intended for scripts, while the ordinary human-readable format remains free to evolve.

A stable machine-readable representation can preserve automation without permanently constraining presentation.

**Teaching objective:** Distinguish human-facing presentation from data that consumers treat as an interface.

## An incomplete dependency migration

An upgraded dependency changes identifiers from a representation limited to smaller values to one capable of representing larger identifiers.

The agent updates the direct API call and the application's public response type.

An internal helper continues converting identifiers into the previous representation.

The application builds. Existing tests use small identifiers and pass.

A sufficiently large identifier is truncated or rejected.

Trace the representation through the operations that receive, transform, store and return it. Verify values that distinguish the previous representation from the new one.

If preserving the previous restriction was intentional, establish how the application communicates that limitation instead of silently losing information.

This example is inspired by the GitLab client migration examined in [DepBench](https://arxiv.org/html/2608.30300v3#S4).

**Teaching objective:** Verify that an intended migration reaches every relevant representation and consumer.

## An incompatibility that should be introduced deliberately

An application historically interprets invalid document records as empty documents.

This allowed older versions to continue opening files with malformed data, but it can also cause users to overwrite existing information without realizing that loading had failed.

The proposed change reports an explicit loading error and preserves the original document.

An existing integration expects an empty document whenever loading fails.

Preserving the earlier behavior would continue the risk of silent data loss.

Investigate the affected integrations, introduce an appropriate recovery path, explain the behavioral change and establish how existing consumers can adapt.

Updating the affected expectation may be part of the intended correction.

**Teaching objective:** Compatibility is one engineering obligation among others. Preserving historical behavior can conflict with correctness and the user's actual interests.

## An operation crossing a deployment

A service imports documents and records the outcome associated with each request identifier.

A new version changes the representation of retained outcomes. Existing documents remain readable, and the database schema requires no migration.

An import completes immediately before deployment. The client loses the response and retries after the new version starts.

Establish whether the new version can identify the earlier import and recover its outcome. An unrecognized request could cause a duplicate import. Rejecting the request could leave the client unable to determine whether the document exists.

If independently updated clients are entitled to recover outcomes for seven days, preserve that capability for the promised interval or provide an equivalent recovery mechanism.

If the system is an internal development installation whose participants can stop together, a coordinated transition may be sufficient. Stop new submissions, identify unresolved operations, reconcile their outcomes against durable records and establish how processing resumes.

Describe what happens if the transition is interrupted or the previous implementation must be restored.

Verify that the selected transition preserves the commitments that actually apply. The absence of a database migration establishes little about pending operations, configuration compatibility or recovery.
