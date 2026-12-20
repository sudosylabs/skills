---
name: input-focus-and-selection
description: Resolve which object or environment receives pointer, keyboard, touch, drag or shortcut input when focus, selection, modes, targets or permission change.
---

# Input, Focus and Selection

Identify the object someone intends to act on, the object currently receiving input and the effect that follows. Protect their relationship while the person approaches, presses, moves, releases, changes context or resumes work.

Distinguish observing an object, focusing it, selecting it, activating it and committing an effect. Use established platform and control behavior to decide which transitions belong together.

## Follow one command to its actual target

```text
[x] Report.pdf
[ ] Invoice.pdf     ← keyboard focus
[x] Photos.zip
                         [ Send 2 files ]
```

Which files will Office receive a request for? The answer should survive moving focus to the command itself. A local preview can follow Invoice without replacing the selected files. A range extension may depend on the item where selection began. A refresh can change a row number without changing any of those identities.

Define how the person can recognize and change each relevant fact. Move through the list with the platform's expected keys. Inspect the selected identities, count, focus indicator and actual submitted batch. Try [the file list](references/specimens.md#focus-one-send-two). A simple single-choice control may already express everything through its native behavior. Avoid creating separate representations for distinctions the product never needs.

Preview on focus can be effective for a preloaded theme. Traversing remote destinations should not inadvertently start sessions or direct keystrokes to every visited host. See [inspection and activation](references/examples.md#inspection-and-activation).

## Protect an approaching target

A person approaches Pause on an active transfer. Another request arrives. The first two Allow buttons stay fixed, but a new Allow occupies the old Pause position. Capturing a pointer after the press cannot correct a mistaken initial press. Compare [the live arrival](references/specimens.md#what-received-the-press).

Consider a separate arrival region, stable row positions or deferring reordering while the person interacts. Keep urgent arrivals discoverable. Test adjacent regions after moving a boundary. A change that protects one queue can displace an action underneath it. In triage, deliberate reordering may be essential. See [a changing priority](references/examples.md#a-changing-priority).

Check visible and effective target bounds. Padding, overlapping hit areas, scrolling, a finger obscuring a label and another surface intercepting events can all change the result. Inspect the actual recipient of the action. A stationary pointer can encounter a different command without any new movement.

## Decide when an interaction commits

Follow press, movement, release and interruption. Where activation normally occurs on release, preserve the opportunity to abandon the press. Check release outside, canceled gestures, focus loss and target removal. Pointer capture can retain delivery of movement while dragging. It does not decide which destination is valid or grant authority to complete a command.

For a drag, distinguish the source selection, the current destination and the operation that release would request. Communicate copy, move or replacement before commitment. A position preview may change repeatedly while the underlying record should change only once. Provide a non-dragging pointer route and keyboard access where applicable. Compare the resulting objects, including after a canceled drag. See [a destination picker](references/examples.md#a-destination-picker).

Establish the mapping before changing a drag. Clicking a timeline can select an absolute time. Grabbing a flag establishes a relationship between the pointer and the flag. Keep the original value and apply the pointer's displacement in track units. Otherwise, a slight movement left from the right edge can move the flag right. Try both edges and the center. Check small reversals, bounds, cancellation and release back at the starting point.

An escape gesture implemented for pointer input may leave native keyboard activation unchanged. Test a held Space across both interruption and a layout change. Keep the native behavior when it matches the intended contract. Describe the actual scope of any extra cancellation guarantee.

## Establish the active environment

A person switches from Office to Workstation. The selected tab changes while Office's last picture remains visible. Selection, readiness, visible content, permission to control and the effective input destination can now disagree.

Keep the picture identifiable. A retained frame can help orientation if it is clearly historical and cannot receive unintended input. Otherwise replace it. A new picture alone does not grant control. Establish what the active session can receive before forwarding input. Try [the two simulated computers](references/specimens.md#which-computer-received-it).

Trace a held modifier across switching sessions, revocation, disconnection and leaving the application. Establish how the old receiver stops interpreting the key as held and what the next receiver sees. A release may never arrive after a disconnect. Verify the protocol or platform's actual reset behavior. Do not send an orphan release to another computer simply because it is now selected.

Check available local exits, command scope and entry into modes. A temporary tool held during a gesture can be useful. A durable editing mode may require a persistent cue and an accessible way out. See [a shortcut in a text field](references/examples.md#a-shortcut-in-a-text-field).

When both Shift keys are held, releasing one may leave the logical modifier down. Track the physical contributors where the distinction matters. Send a logical release when the last contributing key leaves, or when the receiving session loses ownership. Avoid transferring a held key into a different session.

Clearing a local owner cannot establish external cleanup. If the last release is lost, determine whether the receiver resets on session end, can be queried or supports reconciliation on reconnect. Keep input suspended while an unsafe state remains unresolved. Compare [release and transport loss](references/specimens.md#when-a-release-goes-missing).

## Return deliberately

When a panel closes, return focus to a meaningful initiating object if it remains. If the object disappeared, choose a predictable nearby destination. Keep the distinction between returning focus and committing another action. See [a removed row](references/examples.md#a-removed-row).

Exercise the real input paths under the supported conditions most likely to change the decision. Verify the receiving object or environment separately from highlighting. When the existing control preserves intent and conventions, keep it. A custom gesture needs a benefit sufficient to justify its additional input, discovery and accessibility obligations.
