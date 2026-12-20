---
name: adaptive-layout
description: Adapt an interface when resizing, translation, text enlargement or changing data can hide information, move targets, lose working context or make actions unreachable.
---

# Adaptive Layout

Design for the range of content and conditions the product supports. Establish what must remain recognizable, readable, distinguishable and operable as available space changes.

Identify which dimensions belong to the content, which follow the environment and which can absorb additional or reduced space. Preserve meaningful relationships when adapting the arrangement.

Examine the conditions that challenge the layout. A design demonstrated with convenient text, a single window size or a single language may conceal failures in ordinary use.

## Recover what has to survive

Start with the person's task and current state. Identify which object they are examining, which information distinguishes it, which decisions are pending and how they can continue or leave. Preserve those responsibilities as the arrangement changes. They may require different visible regions at different sizes.

A person opens the second recording in a list and begins writing notes. The window widens enough to display list and detail simultaneously. An implementation recreates the list with its first item selected while retaining the second recording's title and draft.

Both panes can look correct in isolation. Inspect which item an edit would affect. Compare the selected identity, the displayed content, the focus destination and the underlying draft before and after the change. See [the working list and detail example](references/visual-comparisons.md#try-the-transition).

## Find the constraint that changes the arrangement

Examine the space available to the actual component. A wide desktop can contain a narrow inspector. A tablet can present two applications at once. A virtual keyboard, side panel or persistent notice can reduce usable space without changing the physical display.

Identify which elements can wrap, which can move, which should stay together and which work requires simultaneous visibility. Preserve meaningful reading widths. Give an expanding work surface the space it can use. Compare [a reader and a review workbench](references/visual-comparisons.md#where-extra-space-goes).

A change in arrangement should follow a real constraint. Inspect widths on both sides of the transition. A menu that fits at a common phone width and a common desktop width may collide with its title just before the layout changes. A row can grow taller when a panel expands if the new layout introduces another column.

To choose an initial transition, put the longest ordinary recording name and its metadata beside an editor with a real note. Narrow the available area. When the list becomes difficult to scan, try redistributing space and wrapping before hiding it. Compare the cost of returning to the list with the cost of leaving too little room to edit. Frequent comparisons between recordings may justify keeping both panes visible longer.

Examine the actual input methods separately. Display dimensions cannot establish whether a person uses a pointer, touch, keyboard, voice or assistive technology. Keep necessary actions reachable if hover, gestures or shortcuts are unavailable. See [a narrow desktop window](references/examples.md#a-narrow-desktop-window).

## Let content challenge the design

Consider the same setting in two languages.

```text
Ask before receiving files
Vor dem Empfang von Dateien nachfragen
```

In a local measurement using Helvetica Neue at 14 points, the first occupied about 156 points and the second 265. A label budget of 220 accommodates only one. At 22 points even the English example exceeded that budget. These strings illustrate expansion. Check the actual product translation, font and renderer.

Before shrinking the text, try wrapping the label, moving the control or giving the group more width. Preserve the association between label, value, explanation and action. Check the neighboring setting after the first row grows. A value that must be compared across several rows may benefit from keeping a common edge or moving to a different arrangement. See [the wrapping exercise](references/visual-comparisons.md#what-survives-enlargement).

Check direction, script and meaningful break opportunities. A device name can mix scripts. A path can include a single component longer than the available width. Preserve correct character order and access to the actual value. Avoid inserting characters into the value merely to control its appearance.

```text
Project proposal - final.pdf
Project proposal - final.docx
Project proposal - final - signed.pdf
```

Reducing all three to “Project proposal…” preserves a tidy layout but discards the information needed to choose. A distinguishing suffix, a second line or a separate type column may help. Middle truncation can still hide a difference in the middle. Preserve a means to inspect the complete value through the relevant interaction methods. See [two indistinguishable destinations](references/examples.md#two-indistinguishable-destinations).

## Preserve access through enlargement

A replacement dialog grows its heading and paragraph with the system preference. Its fixed height now conceals the buttons. The text visibly enlarged, yet the person cannot decline the replacement.

Let the surface grow where possible. When height is constrained, establish where scrolling belongs and how someone discovers the rest of the information. Check whether fixed actions obscure fields, focus indicators, error messages or the consequences of the decision. Verify the last reachable action and the way back. See [the action behind the keyboard](references/examples.md#the-action-behind-the-keyboard) and [when horizontal movement belongs](references/examples.md#when-horizontal-movement-belongs).

Distinguish browser zoom, text-only changes, native scaling preferences and changes to spacing. Apply the relevant requirements and account for platform behavior. A nonlinear scaling curve or fallback face can change one role more than another. A single enlarged screenshot cannot establish all those cases.

## Follow state across the boundary

Separate durable identity, current selection, navigation history, transient focus and unsaved content. Give each an owner whose lifetime covers the workflow. A layout can choose which panes to show without creating a new operation each time a pane appears.

When hiding a focused region, give someone a meaningful destination. When a temporary surface closes, restore access to the initiating object if it still exists. Keep an alternative route when navigation collapses. If a previously selected object disappears or loses authorization, reconcile the new state before exposing retained information. See [a disappearing selection](references/examples.md#a-disappearing-selection).

Live updates can change geometry while the person is acting. A longer countdown pushes a nearby button. A newly inserted request protects the existing approval rows but displaces the active transfer below. Check what now occupies the intended target's position. See [a changing number](references/examples.md#a-changing-number).

## Verify the relationship at risk

Choose representative conditions that distinguish the likely mistakes. Combine changes when they interact. For example, translation and text enlargement together can expose clipping when each alone fits. Keep other conditions constant when identifying the cause. See [the four combinations](references/visual-comparisons.md#when-two-changes-meet).

Compare real content and relevant controls at the same size before and after a correction. For changing layouts, resize the same running instance in both directions. Check what is visible, which action receives input, what happens to a draft and where someone returns. A screenshot from a fresh instance at each width cannot establish continuity.

Use a focused comparison when it settles the decision. Preserve existing behavior when supported variation already works. Record consequential environments or interactions that remain unexamined without inventing requirements for unsupported configurations.
