---
name: platform-conventions
description: Choose what to inherit, adapt or replace across platforms when controls, commands, navigation, system integration or lifecycle affect the product’s guarantees.
---

# Platform Conventions

Establish what the product promises and what the surrounding platform already provides. Preserve recognizable concepts, consequential behavior and reliable outcomes. Adapt interaction and presentation to the environment where people will use them.

Before replacing an established capability, identify what it contributes beyond its visible appearance. Include the cost of preserving that behavior, accessibility support and system integration in the decision.

## Separate the operation from its presentation

Start with an outcome that matters. Someone sends three files to Office. Identify the material, recipient, permission, stopping behavior and evidence of delivery. Discover which commitments are already established. Decide where a different entry point or control would help someone use the same operation.

A desktop client may receive files from a selection. A compact client may begin in the recipient's details. Neither client should silently change the approval policy. Compare two offers for Archive.zip.

```text
Offer 41   Previously approved    60 of 100 MB received
Offer 42   New request            Same filename, same peer
```

If approval for 41 survives interruption, resuming it should preserve verified work. That says nothing about authorization for 42. Check the effect at the receiver for each client. Try [the shared scenario](references/specimens.md#compare-the-same-operation).

A common expectation can be preserved through independent views. Share observations, test cases or assets where those are what must agree. Avoid introducing a common presentation hierarchy solely to keep clients consistent.

## Recover what the environment already supplies

Inspect the existing product, control and toolkit in the supported versions. Observe a neighboring control with the same responsibility. Distinguish an operating-system convention from a framework default, an intentional product choice and a historical workaround.

A recording search field needs a distinctive shape and a Clear action. Try styling the existing editor and composing the action beside it. Compare replacing a selection, undo, paste, keyboard navigation, focus indication and the accessible text. Exercise relevant input methods and scripts. A custom field that draws convincing English text may still lose composition, caret or selection behavior. See [the field comparison](references/specimens.md#compare-editing-capabilities).

When the existing control cannot represent the work, identify the missing capability precisely. A timeline may justify custom drawing. Editing its marker label may still use the platform editor. Decide who owns input, focus, accessible representation and state changes across that boundary. See [custom rendering](references/custom-rendering.md).

Check whether older guidance describes a requirement or a past limitation. A current preference query can disprove a note saying integration is absent. It cannot establish that changes propagate to existing windows. See [the stale capability note](references/examples.md#the-stale-capability-note).

## Resolve commands in context

Window A has Dunes selected. Window B is active with Audio selected. Invoking Stop from an application menu may need B's selection. A command opened directly on Map inside B can instead concern Map. Establish the applicable convention and make the target apparent before commitment.

Trace how the command reaches the operation. Check shortcut, toolbar, contextual and accessible activation where supported. Verify what happens when focus enters a text field, another window becomes active, selection changes or a temporary surface closes. The same operation may have several ways to establish its subject. Avoid relying on whichever selection happened to change most recently.

Use the [window exercise](references/specimens.md#resolve-the-command) and the [desktop reference](references/desktop.md) when scope is uncertain. Distinguish native routing from an application simulation.

## Follow the lifetime of the work

Close the surface during an operation. Establish whether the job continues and how someone returns. Separately examine leaving the application, loss of a required resource and termination of the owner. Reopening a window onto a live job does not demonstrate restoration after process death.

An application can receive a file selection without retaining the right to read it throughout background work. Follow access until the final use and release it according to the actual contract. Check what happens when it expires. See [the disappearing source](references/examples.md#the-disappearing-source).

A tablet can gain a keyboard without gaining space. A desktop window can be narrow while the person uses a pointer. Check input methods separately from width. Preserve selection, draft and ongoing work through layout changes and platform navigation. See [mobile and mixed input](references/mobile.md), [a second pane](references/examples.md#a-second-pane) and [browser destinations](references/web.md).

## Choose the smallest sufficient intervention

Compare keeping, styling, composing, extending and replacing the existing capability against the same task. Preserve useful differences between environments. A product-specific obligation can justify a departure when familiar behavior cannot meet it. See [a deliberate departure](references/examples.md#a-deliberate-departure).

Verify the changed guarantee at its actual boundary. If the existing control already achieves the intended result, keep it. Document a consequential platform exception where a future contributor could otherwise undo it. State the untested environment and its consequence without treating an unverified mechanism as missing.
