# Abstraction and Ownership · supplementary examples

## Two input formats, one underlying rule

An application supports structured filters:

```json
{
  "field": "priority",
  "operator": ">=",
  "value": "3"
}
```

A new requirement introduces a command-line representation:

```text
priority>=3
```

The existing implementation already determines supported fields, valid operators and appropriate values.

An agent could implement the complete validation logic again for the command-line representation.

A better approach may be to parse the new syntax into the existing structured representation and delegate the shared decisions to the established operation.

```text
Structured input ─────────────────┐
                                  ▼
                           Filter validation
                                  │
Command-line text → Parse ────────┘
```

If `priority` later acquires a different allowed range, both representations should inherit the correction.

If the command line begins accepting additional whitespace, the structured-input behavior should remain unaffected.

The example is inspired by the later Python cases in the [Needle in the Repo benchmark](https://github.com/ucr-riple/NITR/blob/main/cases/026.inline-filter-entrypoint-reuse-python/TASK.md).

**Teaching objective:** Identify the responsibility introduced by a new entry point and preserve the existing ownership of shared behavior.

## State that requires coordination

An interface contains several expandable panels.

When all panels can expand independently, each panel may maintain its own expanded state.

When only one panel may be expanded at a time, the containing group can maintain which panel is currently active.

Other independent panel behavior can remain local.

**Teaching objective:** The relationship that must be maintained determines the appropriate scope of state ownership.

## An abstraction that has outgrown its purpose

An application introduces a shared operation for producing several document types.

Over time, the operation acquires parameters such as:

```typescript
generateDocument({
  isInvoice: true,
  isReceipt: false,
  includePaymentDetails: true,
  includeRefundDetails: false,
  useLegacyLayout: false,
  allowDraft: true
});
```

Investigate what behavior each consumer actually requires.

Perhaps invoices and receipts have different rules governing their contents and lifecycle. They may still share typography, page rendering and formatting capabilities.

Separate the independent document policies while preserving genuinely shared rendering mechanisms.

If the documents are governed by the same template system and the parameters express established independent options, retaining a common implementation may be appropriate.

**Teaching objective:** When an abstraction accumulates exceptions, recover the original responsibilities before deciding whether to split, narrow or retain it.

This is also influenced by Sandi Metz's [The Wrong Abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction).

## Hidden dependencies through representation

Two components independently construct storage keys using the same naming convention.

Neither directly references the other.

Changing the convention in the writer causes the reader to stop locating previously stored records.

Establish where the representation is defined, which consumers depend on it, and whether it is a private implementation detail or a persistent compatibility commitment.

A shared representation, encoding operation or explicit format contract may establish the necessary agreement.

**Teaching objective:** Recognize coupling that is invisible in the import graph.

## A shared responsibility implemented independently at every layer

A request passes through five operations.

Each independently retries a failing downstream operation up to three total attempts.

Under persistent failure, one original request can result in:

```text
3 × 3 × 3 × 3 × 3 = 243 attempts
```

Each individual retry policy may appear reasonable.

The combined behavior can become destructive to the system's availability.

Investigate which operation understands the overall deadline, which failures are recoverable, which work can safely be repeated and which retries are already provided by underlying dependencies.

The appropriate arrangement depends on those guarantees.

This example is adapted from [Amazon's discussion of timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).

**Teaching objective:** A responsibility repeated across layers can create unintended behavior through composition.

## Moving feature-specific decisions out of shared infrastructure

A shared message dispatcher handles messages from several independent features.

Over time, it acquires feature-specific conditions:

```typescript
if (message.type === "document.updated") {
  // Document-specific behavior
}

if (message.type === "transfer.completed") {
  // Transfer-specific behavior
}

if (message.type === "session.started") {
  // Session-specific behavior
}
```

Adding a feature requires understanding and modifying the dispatcher.

Investigate which responsibilities belong to message delivery and which belong to the individual features.

The dispatcher may legitimately own routing, connection management, delivery ordering and common error handling.

The interpretation of a document update or transfer completion may belong with the corresponding feature.

Preserve shared guarantees when moving behavior. Replacing the conditionals with a registry is only useful if it reduces the knowledge shared infrastructure must possess while maintaining the required behavior.

A centralized dispatch table can remain appropriate when it provides a clear, stable and deliberately centralized view of a small protocol.

**Teaching objective:** Improve feature independence without introducing indirection solely to change the appearance of the architecture.
