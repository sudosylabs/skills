---
name: accessible-interaction
description: Design equivalent ways to identify, operate and recover a task through keyboard, pointer, touch, speech, magnification and assistive technology, including feedback, grouping and alternatives to gestures or sound.
---

# Accessible Interaction

Establish what someone needs to perceive, understand, operate and recover at each consequential point in the task. Consider which information or capabilities would disappear if a particular visual, physical or sensory interaction were unavailable.

Start with the same product outcome. Preserve the subject, scope, authority, precision and opportunities to reconsider. A second route that silently changes one of them deserves examination.

## Design one complete encounter

Take a representative object. How does someone find it, identify its current state, choose the intended operation, learn the result and continue? Consider a person encountering one control at a time, someone seeing only part of the window and someone who cannot sustain a precise gesture.

```text
Field notes.pdf to Office     Sending · 64%     Details    Stop
Field notes.pdf to Laptop     Sending · 25%     Details    Stop
```

Combining a whole row into one accessible object can conceal the secondary actions. If the combined default stops the transfer, someone trying to inspect it can change the wrong thing. Exposing every drawing and text fragment as an independent stop can make the relationship difficult to reconstruct.

Try a named group for each transfer. Keep the destination with the file, the progress value inspectable and Details and Stop independently invocable. A native list may supply a primary selection action and named secondary actions instead. Inspect what that environment exposes. Try [three transfer representations](references/specimens.md#inspect-or-stop).

## Preserve identity through composition

Use controls that already express the required role and behavior. Expose relevant name, value, state, relationships and available actions. Keep the visible command recognizable within its accessible name. “Stop sending Field notes.pdf to Laptop” preserves both the visible word Stop and the destination. Check whether a parent already supplies that context and whether the same command is understandable outside the group.

A page can choose the semantic level of its headings while a component supplies a shared appearance. A repeated card cannot always know where it sits in the document. Check the composed reading order and navigation. See [a heading inside a card](references/examples.md#a-heading-inside-a-card) and [a repeated voice command](references/examples.md#a-repeated-voice-command).

Keep focus recognizable and reachable. Check entering a temporary surface, changing the result and leaving it. If an action disables itself or removes its row, give the next interaction a meaningful destination. A focus highlight drawn by the application alone cannot establish platform focus.

## Offer a workable alternative

A marker can move by dragging. Provide an appropriate route for someone who cannot drag, such as selecting a value and choosing Move. A keyboard alternative alone leaves the person using a single pointer without a drag alternative. Consider the applicable requirements and exceptions, including whether the gesture is essential. For web work see [WCAG guidance on dragging](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html).

Compare the precision available, target bounds, required movement, time pressure and cost of correction. Try the same position by drag, step controls and typed value. Check the resulting marker and its undo history. A convenient alternative for a one-minute recording may be laborious for a two-hour one. See [the marker exercise](references/specimens.md#move-the-same-marker) and [a long recording](references/examples.md#a-long-recording).

Consider shortcuts, switch access and alternative ways to activate commands. Avoid requiring hover to expose a consequential choice. Keep a discoverable path when a gesture or chord is unavailable. Test at the same width with different inputs rather than inferring the device from layout.

## Keep the result within reach

A person magnifying the Save control may miss a message at the other end of a window. Keep a relevant result near the activity or provide a persistent way to inspect it. Preserve unfinished input after a failed save. Explain how to correct it without relying on color or a disappearing message.

Make progress available for inspection. Announce meaningful changes when appropriate without interrupting other work for every sample. Identify the affected object. Check whether native feedback already supplies the information before adding a second announcement. See [progress without a stream of interruptions](references/examples.md#progress-without-a-stream-of-interruptions).

A sound may attract attention. An outstanding request needs an equivalent route when the sound is missed. A decorative chime accompanying an already apparent result may add no information to recover. Try [the constrained view and sensory cases](references/specimens.md#find-the-result).

## Reduce memory and timing demands

Keep necessary information available while the person can act on it. A pairing code such as 041 728 must retain all six digits, including its initial zero. Identify its valid lifetime and how to obtain a replacement. Preserve appropriate secrecy, authority and expiry. Offer copying only where permitted. See [a timed decision](references/examples.md#a-timed-decision).

Check relevant enlargement, contrast settings, reading direction and reduced motion. If a transition is skipped, preserve the destination, focus, state and success or failure information.

## Check the actual route

Trace representative input to the affected object, then follow the result back through the interface. Distinguish application state, framework semantics, platform exposure, assistive interaction and observed human use. Inspect the layer that could invalidate the claim. Preserve any discrepancy and its consequence. See [the missing focus](references/examples.md#the-missing-focus).

When an established control and its composition already support the task, preserve them. Avoid extra announcements, duplicated focus targets or a second separate interface that someone must keep in sync. State any consequential route that remains unverified.
