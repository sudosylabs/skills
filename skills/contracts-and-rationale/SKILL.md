---
name: contracts-and-rationale
description: Preserve caller guarantees and non-obvious reasons in interfaces, tests, comments or documentation when otherwise a maintainer might misuse an operation or remove a necessary constraint.
---

# Contracts and Rationale

Identify the decision a future reader must make. Put the missing knowledge where they will need it. Keep the promises people rely on separate from details the implementation is free to change.

Distinguish knowledge already communicated by names, types, representations and straightforward implementation from knowledge that requires an additional explanation.

## Establish what the software promises

Identify the behavior consumers are entitled to rely on and the responsibilities they must fulfill.

Consider an operation that finds a matching element.

```python
def find_index(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index

    return None
```

The implementation returns the first matching index.

Several different contracts could describe an operation implemented this way.

- Return the index of any matching element, or `None` when no match exists.
- Return the index of the first matching element, or `None` when no match exists.
- Given a collection containing exactly one matching element, return its index.

The implementation satisfies each contract under its respective conditions.

An implementation that searches backward could satisfy the first and third contracts while violating the second when multiple matches exist.

Determine which behavior consumers require before documenting the operation, changing its implementation or writing tests that depend on the position of the returned match.

Describing the current search direction as a guarantee could unnecessarily restrict future implementations. Omitting the first-match requirement when consumers depend on it could permit an incorrect replacement.

Where a property is deliberately left unspecified, communicate that freedom when callers could reasonably assume a stronger guarantee.

Do not conclude that a property is unspecified solely because existing documentation fails to mention it.

An undocumented property may be an established obligation, an observed dependency, an incidental implementation detail or an unresolved question. Investigate the distinction when it affects the work.

When introducing a new interface, establish the guarantees its actual consumers need. Preserve freedom over implementation choices that those consumers have no reason to depend on.

## Communicate contracts at the point of use

Describe the relationships between inputs, results, effects and failure conditions when understanding the individual values is insufficient.

Consider a reading operation with an interface resembling Go's `io.Reader`.

```go
Read(buffer []byte) (n int, err error)
```

The signature establishes that the operation receives a buffer and returns a count and an error.

It does not establish whether valid data and an error can be returned together.

Suppose the contract permits a read to return the final bytes of a stream together with an end-of-file indication.

A consumer that handles the error first can discard valid data.

```go
n, err := reader.Read(buffer)

if err != nil {
    return err
}

consume(buffer[:n])
```

The consumer needs to account for the bytes returned before acting on the error.

```go
n, err := reader.Read(buffer)

if n > 0 {
    consume(buffer[:n])
}

if err != nil {
    return err
}
```

A description that merely repeats the parameter and return types would leave the important relationship unexplained.

A useful contract establishes that the first `n` bytes contain valid data even when the operation also returns an error, and that callers must account for those bytes.

Treat ownership, lifetime and validity with the same care. A returned value may be an independent copy, a reference to shared state or [a view whose contents remain valid only until a subsequent operation](references/examples.md#a-returned-buffer-that-becomes-invalid-on-the-next-read).

Establish what successful completion means, what can occur on failure, [what information remains usable](references/examples.md#a-snapshot-that-excludes-pending-changes) and which responsibilities belong to the caller.

A receipt for an edit may describe the revision that command produced, even if a newer revision exists. Say whether “changed” describes the original command or this execution. Give a retry example when callers could confuse the two. A short contract can prevent callers from publishing a second notification or replacing newer state with an old receipt.

Specify units and origins when values are easy to misinterpret. See [where a payload begins](references/examples.md#where-a-payload-begins).

## Preserve consequential implementation knowledge

Explain [non-obvious invariants](references/examples.md#a-size-field-with-a-special-encoded-value), dependencies, ordering requirements and constraints where a contributor needs them to understand or modify the implementation.

A batch rename moves rows to temporary names before writing their final paths. A reader might remove that extra write unless they know that uniqueness is checked per row, that swaps must work and that valid input cannot occupy those temporary names. Preserve that reason beside the write. A test exchanging two names can show what breaks if the step disappears.

When implementation details matter to different readers, keep the guarantee near the interface and the mechanism near the code. See [a cache with two audiences](references/examples.md#two-readers-of-a-cache) and [a search invariant](references/examples.md#what-a-search-preserves).

When modifying an implementation, examine apparently redundant operations, retained values, unusual ordering and deliberate omissions before removing them. Establish whether they fulfill a responsibility that is difficult to recognize locally.

Do not assume that an unusual implementation is intentional simply because an explanation can be imagined for it.

[Improve names, representations, relationships and control flow](references/examples.md#a-precise-name-that-makes-a-comment-unnecessary) when doing so can remove unnecessary explanation.

## Preserve the reasoning behind consequential decisions

Consider an operation that populates a shared cache.

```typescript
async function getOrCreate(key: string) {
    if (cache.exists(key)) {
        return cache.read(key);
    }

    return withLock(key, () => {
        if (cache.exists(key)) {
            return cache.read(key);
        }

        return populateCache(key);
    });
}
```

The repeated existence check may appear redundant.

A comment that identifies the second check provides little additional information.

```typescript
// Check whether the cache exists again.
```

A general warning also leaves important questions unanswered.

```typescript
// Avoid a race condition.
```

Where multiple workers can populate the same entry and the lock coordinates those workers, explain the interaction that justifies the second check.

```typescript
// Another worker may populate this entry while we wait
// for the lock. Recheck before computing it ourselves.
if (cache.exists(key)) {
    return cache.read(key);
}
```

The explanation establishes why the earlier observation may no longer be valid and why the check belongs after acquiring the lock.

It also gives a future maintainer enough information to reconsider the check if the cache begins providing equivalent coordination internally.

Preserve the conditions under which a decision remains appropriate. Identify changes that would warrant reconsideration when those conditions are consequential and likely to be overlooked.

Keep routine decisions proportionate. An ordinary implementation choice may require no separate explanation when its purpose and consequences are already apparent.

## Distinguish established reasoning from inference

Distinguish the historical reason for introducing a mechanism from a current reason for retaining it.

When the reason affects a change, consult a governing requirement, a recorded decision, relevant history or an actual consumer. A test, a comment and a design note can all repeat the same guess.

Do not invent requirements, rejected alternatives, performance claims, compatibility obligations, issue references or historical motivations to make an explanation appear complete.

A batch size of 100 may be a measured optimum, a service limit or an initial guess. Look for an applicable decision, test or measurement before asserting a reason. If none survives, state the current constraint and leave its history open. See [what a constant can establish](references/examples.md#what-a-batch-limit-can-establish).

When making a new decision, preserve the reasoning that actually informed it. Distinguish alternatives evaluated during the work from possibilities identified afterward.

Where an alternative was rejected for a particular reason, preserve that reason when the alternative is likely to be reconsidered.

Distinguish a limitation of the problem from one imposed by an earlier dependency. For example, if a client once required serial uploads to preserve ordering, say which guarantee a replacement would have to provide before parallel uploads became reasonable.

## Use examples and tests to communicate behavior

[An interaction count](references/examples.md#a-test-that-verifies-an-internal-interaction) may be incidental when several implementations produce the required result. It may be consequential when the operation makes externally visible submissions or must respect an established resource limit.

Where an example combines several interface rules, make their interaction visible.

Consider an operation whose offset is the zero-based position of the first record to return and whose limit is the maximum number of records to return.

```text
Available records: A, B, C, D, E

listRecords(0, 2) → A, B
listRecords(2, 2) → C, D
listRecords(4, 2) → E
listRecords(5, 2) → no records
```

The examples distinguish a count from an ending position and demonstrate what happens when fewer records remain than requested.

They establish nothing about unsupported inputs, concurrent modifications or ordering across separate requests unless those properties are independently established.

Use executable examples where the project supports them and execution helps maintain their accuracy.

Verify that examples demonstrate the behavior they claim to communicate. [An example may compile successfully](references/examples.md#a-usage-example-that-compiles-but-teaches-incorrect-behavior) while relying on an incorrect assumption.

Choose examples that would change under a plausible misunderstanding. Check [whether a test promises a particular implementation](references/examples.md#the-order-of-a-returned-collection).

## Choose where the knowledge belongs

Put a caller obligation at the interface, an ordering trap beside the operation and a shared decision where contributors already look for design history. A test can demonstrate a boundary case that would be awkward to describe. Keep one authoritative statement of the rule and point to it when another audience needs it.

Consider whether [a short local explanation](references/examples.md#a-local-explanation-versus-a-shared-design-decision) is sufficient or whether the reasoning needs a more substantial authoritative location.

A reference to an issue, commit or external discussion can preserve useful supporting evidence. Include the relevant constraint and consequence locally when the reader would otherwise have to reconstruct the entire discussion to understand the decision.

Read the explanation without opening the link. A contributor should still know why a second check exists, which change it protects against and when it can be removed.

Consider who must act on the information and when they will need it. A contributor maintaining an invariant, a caller recovering a request and an operator upgrading an installation may require different explanations of the same decision.

Keep necessary operational guidance accessible through the project's established distribution and documentation practices. An explanation available only in a private discussion, temporary report or local working directory cannot reliably serve people who receive the software independently.

Describe any conditions under which the guidance ceases to apply so that temporary instructions can be retired responsibly.

See [an upgrade instruction that never reaches the operator](references/examples.md#an-upgrade-instruction-that-never-reaches-the-operator).

Avoid introducing additional documentation systems, decision records or maintenance procedures for information that existing project mechanisms can adequately preserve.

## Keep explanations consistent with the software

When changing an operation, identify the contracts, examples, tests, comments and instructions that communicate the affected behavior.

[A disagreement between documentation and implementation](references/examples.md#a-documented-exception-that-disagrees-with-implementation) may indicate an implementation defect, outdated documentation, an incorrect expectation or an unresolved decision.

Follow each affected promise through generated interfaces, examples and dependent callers. If a disagreement survives, identify who relies on which behavior before changing either side. See [an import contract that diverged](references/examples.md#an-import-contract-that-diverged).

Consider another implementation that meets the intended contract. Would the explanation and its tests permit it? Keep the detail if a consumer relies on it. If it simply describes one implementation, avoid turning it into a new promise.

Stop when the intended reader can use or safely change the operation, tell what would break a promise and find the reason behind a surprising restriction. Leave obvious mechanics to the code.
