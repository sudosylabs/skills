---
name: data-representation-and-invariants
description: Choose data structures and boundary conversions when valid states, identity, missing values or invariants could be lost during editing, storage, retries or concurrent use.
---

# Data Representation and Invariants

Start with a decision the program must make. Which two inputs or histories would require different behavior? Follow them through each conversion and find the first point where they become indistinguishable.

Distinguish the information itself from [the representation chosen to store, transmit or display it](references/examples.md#an-allocated-buffer-and-its-meaningful-contents).

Consider an implementation that stores transfer information in several collections.

```typescript
const filenames: string[] = [];
const fileSizes: number[] = [];
const transferStatuses: string[] = [];
const destinationPaths: string[] = [];
```

The relationship between corresponding elements exists through their position. Every operation that inserts, removes, reorders or modifies elements must preserve that relationship.

If these values describe individual transfers and are ordinarily consumed together, a representation that groups them may express their relationship more directly.

```typescript
type Transfer = {
  filename: string;
  sizeBytes: number;
  status: TransferStatus;
  destinationPath: string;
};

const transfers: Transfer[] = [];
```

When performance, storage or interoperability requirements justify separate collections, establish how their correspondence is maintained. Make the mapping, ordering and length requirements understandable to those responsible for modifying them.

## Establish the invariants

Establish the source of each consequential constraint. Distinguish domain requirements, representation requirements, established contracts and assumptions that have yet to be verified.

Determine when each property must hold, which operations establish it, which operations may invalidate it, and which consumers rely on it.

Distinguish properties of individual values from relationships between values, permitted state transitions and guarantees involving other participants.

A time interval may require its end to occur after its start. A booking may additionally be subject to a maximum duration. Preventing overlapping bookings for the same room requires knowledge of other reservations and coordination between competing changes.

A representation that establishes one of these properties does not necessarily establish the others.

Avoid introducing restrictions solely because they simplify the implementation or make a particular representation more convenient.

## Represent valid states and relationships

Consider an application loading a user profile.

```typescript
type ProfileState =
  | { kind: "loading" }
  | { kind: "success"; profile: Profile }
  | { kind: "failure"; error: Error };
```

This representation may be appropriate when loading begins without existing information and the operation produces either a profile or an error.

If the application continues displaying an existing profile while refreshing it, the availability of a profile and the activity of fetching it are separate facts.

A failed refresh may also leave a previously loaded profile available.

```typescript
type FetchState =
  | { kind: "idle" }
  | { kind: "fetching" }
  | { kind: "failed"; error: Error };

type ProfileState = {
  profile: Profile | null;
  fetch: FetchState;
};
```

The second representation permits combinations the first cannot express. Whether those combinations are appropriate depends on the actual lifecycle and requirements.

Examine the circumstances in which each state is entered, what information is available in that state, and which subsequent operations are permitted.

Preserve legitimate combinations even when they are uncommon. Avoid combining independent facts into a single sequence of states solely to reduce the number of fields.

## Distinguish submitting, changing and replaying

For a replacement request, an omitted policy can mean invalid input while an explicitly disabled policy is a valid change. Decoding both into the same default value loses the distinction before validation. Check required fields at the boundary. In a partial edit the contract may instead use omission to preserve the current value and an empty string to clear it.

A successful command can leave state unchanged. A retry can return evidence of an earlier change. If the caller needs both facts, keep them distinct.

| Original command changed data | This request is a replay | What should happen now |
|---|---|---|
| Yes | No | Notify after commit |
| No | No | Leave revision, editor and time alone |
| Yes | Yes | Return the original receipt without notifying again |
| No | Yes | Return the unchanged receipt |

Here all four combinations are meaningful. Where combinations are impossible, choose a representation that rules them out. Keep the distinction between an attempt, a committed result and what an observer knows. A timeout alone cannot populate a definitive failure field.

## Preserve information through transformations

Establish [which information and distinctions must survive](references/examples.md#information-lost-through-time-conversion) parsing, conversion, normalization, aggregation, formatting and storage.

Consider whether downstream operations will need to [reconstruct information](references/examples.md#reconstructing-structured-information-from-a-display-value) that is already available in a more useful form.

For example, a search operation may know the path and line number of each match.

```typescript
const result = `${path}:${line}`;
```

This may be sufficient for displaying a result. A consumer that needs to open the corresponding file must recover the path and line number from the formatted text.

If a path can contain the separator, that recovery may be ambiguous.

```typescript
const result = {
  path,
  line
};
```

Keeping the values distinct allows consumers to use them independently and leaves formatting to the operation responsible for presentation.

Preserve the differences between [missing, unknown, empty, defaulted and explicitly supplied values](references/examples.md#an-arbitrary-sentinel-value) when those differences affect behavior.

## Carry established knowledge forward

When an operation establishes a property that subsequent operations depend on, consider how the result can preserve that knowledge.

Consider an operation that requires at least one recipient.

```typescript
function deliverBatch(recipients: Recipient[]) {
  const first = recipients[0];

  // ...
}
```

A previous operation may have established that the collection is nonempty, but the representation does not communicate that guarantee to this consumer.

Where several operations depend on nonemptiness, a representation such as the following may help preserve the distinction.

```typescript
type NonEmpty<T> = readonly [T, ...T[]];
```

```typescript
function deliverBatch(recipients: NonEmpty<Recipient>) {
  const first = recipients[0];

  // ...
}
```

Establish how incoming data acquires that representation and how the required property remains valid.

Distinguish properties communicated by a representation from properties enforced by its construction and permitted operations.

Consider a numeric alias.

```typescript
type PositiveInteger = number;
```

The name communicates an intended restriction. The alias alone does not prevent negative or fractional values.

An unchecked assertion that a value satisfies a particular type does not independently establish that the underlying information satisfies the claimed condition.

Identify the paths through which invalid information could enter or become observable. Consider construction, deserialization, conversion, mutation and alternative entry points where relevant.

A constructor may reject negative sizes while a stored document bypasses that constructor. Establish which guarantee callers can rely on after each entry point. Keep checks close to the place where untrusted information becomes accepted data.

When a property is needed only within a small operation and remains evident from an immediate check, a local check may be sufficient.

## Distinguish identity, equality and equivalence

Establish what makes two values represent the same entity, the same contents, [the same observation](references/examples.md#a-historical-value-and-a-derived-value) or equivalent information for a particular operation.

Consider two files with the same name, size and contents.

A storage operation may be able to share their underlying content. A document-management application may need to preserve their separate identities, locations and histories. A user may deliberately select both files for transfer.

Identical contents do not necessarily establish identical entities.

Likewise, an entity may retain its identity while its name, location, contents or other properties change.

Examine whether the language's default equality, hashing and ordering behavior corresponds to the meaning required by the operation.

## Account for intermediate states and mutation

Consider a duration input that accepts completed values in the form `HH:MM:SS`.

During editing, the user may pass through each of these values.

```text
""
"1"
"12"
"12:"
"12:3"
"12:30"
"12:30:00"
```

Most of these values cannot represent a completed duration. They can still be legitimate representations of an editing operation in progress.

Preserve incomplete or invalid input when the user needs to inspect, complete or correct it. Establish the requirements for an accepted duration at the appropriate boundary.

Establish which transitions between valid states are permitted, what conditions enable them, and which information must be preserved through the transition.

For example, a transfer may have valid states representing pending, running, completed, failed and cancelled operations.

Whether a failed transfer can return to a running state depends on whether the operation supports resuming the same attempt or requires creating a new one. Whether completion can follow a cancellation request depends on which event has taken effect and the guarantees of the cancellation mechanism.

Examine how modifications affect previously established invariants. Consider [other references to mutable information](references/examples.md#an-invariant-invalidated-through-another-reference), independently changing state, deferred work and operations that may observe intermediate results.

A successful availability check may establish that a resource was available when examined. It does not necessarily establish that the resource remains available when a later operation attempts to use it.

Protect invariants for the period during which consumers rely on them. Reevaluate conditions whose validity can expire.

If a profile must remain usable until an edit commits, checking it when the editor opens gives prompt feedback. Establish the guarantee again where retirement and the edit are coordinated. A display of availability at the time of the earlier check can legitimately use that observation alone.

## Choose a proportionate representation

Preserve the mapping between the representation and the concept it expresses wherever that mapping would otherwise be difficult to recover.

Introduce additional structure when it expresses a meaningful distinction, prevents a credible mistake, preserves necessary information or removes repeated obligations.

Use established language and domain capabilities where they adequately express the required properties. A primitive value, collection or local check can be entirely appropriate when its meaning and constraints are clear.

Weigh the cost of constructing, converting and explaining a new type against how often the rule is relied upon, how easily it can be broken and the consequences of a mistake.

Preserve storage and performance characteristics that serve established requirements. When a specialized representation is necessary, make its interpretation and invariants accessible without requiring every consumer to understand its internal mechanics.

Follow representative values through their creation, transformation, use and modification.

For consequential invariants, consider an invalid situation that must be prevented and an unusual but legitimate situation that must remain possible.

A transfer must not claim durable delivery before receiving the required confirmation. A closed connection with every byte sent and confirmation still unknown can be legitimate. Preserve that uncertainty if it affects recovery.

Examine boundary conditions and [interactions between constraints](references/examples.md#a-database-constraint-that-establishes-less-than-expected). Verify that the mechanisms intended to establish a property actually enforce it under the relevant circumstances.

When an existing representation reveals a behavioral or architectural problem beyond the authorized work, explain the discrepancy and its consequences. Preserve existing contracts and behavior unless changing them is part of the assignment.
