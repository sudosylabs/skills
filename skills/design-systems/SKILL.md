---
name: design-systems
description: Decide what UI behavior, styles, assets and components to share, how to evolve their contracts and when to simplify an existing design system without losing guarantees.
---

# Design Systems

Identify the decisions people need to repeat reliably, the mistakes a shared implementation can prevent and the choices that must remain available to a feature or platform.

Start with existing capabilities. Share a component, style, asset, specification or behavioral example when it makes a real responsibility easier to preserve. Keep independent decisions free to evolve. A small application can have a coherent design system without a separate component framework.

## Find the correction that should travel

Inspect real uses in context. If one instance were wrong, where else would the same correction be required? What would someone need to discover, understand and coordinate to make it? Consider a nearby change that should affect only one use.

A missing keyboard focus indicator can require a correction across ordinary controls. A smaller gap between toolbar commands may have no bearing on dialog actions. Both gaps happen to be 12 today. Giving them one mutable role couples two decisions. A numerical scale can still offer 12 to both.

Try [three ways of distributing a change](references/specimens.md#change-one-relationship). Distinguish an available value, a meaning shared by several consumers, a component choice and a local drawing adjustment. Give an additional name or layer a reason. If changing a theme requires revisiting every consumer, consider a shared role. If following a single setting requires five equivalent names, reconsider the indirection.

## Give the control a useful contract

An ordinary button can supply activation, focus, disabled presentation and consistent geometry. The feature establishes which transfer is affected, whether stopping is permitted and what happens after a request. The enforcing authority must still reject an unauthorized change.

```text
Button               Activate this supplied action
Transfer list        Resolve this selected operation
Transfer service     Decide whether stopping can still take effect
```

If several surfaces need one transfer-specific decision, a shared Stop action can preserve the target, pending behavior and wording. Avoid adding transfer identifiers and retry policy to every button. Conversely, duplicating consequential checks across unrelated handlers leaves a correction easy to miss. See [a specialized action](references/examples.md#a-specialized-action).

Compose an established control before replacing its editing, input or accessible behavior. A reusable status row may own the association of label, control and optional explanation. A surrounding page determines the relevant heading level, grouping and reading order. An ordinary setting with no useful description should leave neither filler nor a blank reserved line.

Inspect [three settings implementations](references/specimens.md#compare-real-consumers). A component may appear visually correct despite losing a description, exposing the wrong action or treating pending as effective. Change one preference while another is awaiting a response. Revisit the affected target and confirm what actually survived.

## Separate state by lifetime

A saved preference, pending request, unfinished input, selection and native focus can have different owners. Determine which must survive rebuilding a row, moving between panes or restoring an operation. Preserve the subject as data changes. Avoid copying a value into a shared component when the feature remains authoritative and the copy has no independent purpose.

A text field may legitimately own transient editing state. A feature draft can outlive that field. Inspect the result of canceling, submitting and receiving a later update before consolidating the two. See [a reusable editor](references/examples.md#a-reusable-editor).

## Choose a form of reuse

Four platform clients can share the distinction between resuming an approved offer and creating a new one. Independent views can use the same expected outcomes and scenario inputs. The smallest useful shared artifact may be a table. See [shared behavior across clients](references/examples.md#shared-behavior-across-clients).

Consider shared assets when the drawing should change everywhere, tokens when values need coordinated distribution, and a shared component when an interaction or composition guarantee must travel. A generator or exchange format must repay its upkeep in actual coordination work. Check what happens when an output is stale or a consumer cannot upgrade. See [a token pipeline](references/examples.md#a-token-pipeline).

Preserve legitimate differences. Investigate compensating overrides before turning them into permanent variants. A local workaround can reveal duplicated padding or incorrect ownership upstream. A genuinely different operating density may justify an intentional variation. See [an extra compact mode](references/examples.md#an-extra-compact-mode).

## Simplify through a real change

Take one representative operation through the existing code. Identify what each layer contributes, who consumes it and where a change must be repeated. Compare a simpler version against the same behavior and the same subsequent modification. Count the decisions someone has to coordinate and the guarantees at risk. File and line counts are clues.

In [the notification exercise](references/specimens.md#maintain-the-same-feature), both versions acquire an independent sound preference. A local schema with one renderer adds coordination without an independent consumer. Keep the existing checkbox contract and the feature's enforcement even if the schema disappears. Exercise the version that removes too much.

Before removing an established boundary, check actual clients, migration cost, public commitments and supported exceptions. Preserve the behavior that made the abstraction useful even when its current structure is unnecessary. See [a shared package migration](references/examples.md#a-shared-package-migration).

When a local change is understandable, appropriate in its context and unlikely to require coordinated correction elsewhere, leave it local. Avoid designing a library for speculative consumers. Finish when ordinary use preserves the intended experience and a justified exception has a safe place to live.
