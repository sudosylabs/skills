---
name: interaction-review
description: Review whether a working interaction does what people can reasonably expect from start to finish, including repeated input, interruption, failure, recovery and return. Use before accepting a flow or when a demo looks right but its behavior is uncertain.
---

# Interaction Review

Establish what someone can reasonably expect from the interaction, then find out whether the product keeps that promise. Follow the operation to its actual effect. Include the points where people hesitate, repeat themselves, leave and return.

A successful demonstration covers one route under favorable timing. Use the review to examine the routes the demonstration skipped.

## Write the promise before operating it

Read the labels, surrounding state and established behavior as someone arriving with a task. Record what they could expect before you learn how the code works.

```text
Change time → 15:00 → Save
The booking moves to 15:00, or I learn that it did not.
Closing the panel does not hide the answer.
Guests hear about the change once.
```

Trace each expectation to a source. A label, a requirement, a platform convention or the product's own neighboring flow can establish one. An expectation you merely prefer is a suggestion. If two sources disagree, report the disagreement instead of choosing quietly.

## Operate the complete route

Use the running product when it is available. Perform the ordinary task first with realistic material and the actual input method. Check three things separately.

- What the person sees.
- What the responsible system recorded.
- What another affected person received.

Agreement between a message and a list proves little if both read the same optimistic value. Inspect the booking system, the recipient's copy or the stored file. If that boundary is out of reach, say the effect was not confirmed.

Reading the code can reveal a suspicious path and establish some failures conclusively. It can also miss a platform behavior that changes the outcome. Report which method supported each conclusion.

## Choose interruptions from the operation

Look for the moments when two facts can disagree. They usually lie between a press and its acknowledgment, between a request and its reply, and between leaving and returning. Ask what could plausibly happen there.

| Moment | A useful probe |
| --- | --- |
| Before commitment | Change the choice, then leave. Did anything escape? |
| While waiting | Press again, close the surface, edit the value. |
| When the answer arrives | Make it a refusal. Deliver it after the surface has closed. |
| After completion | Reopen, undo, repeat. Is it the same object? |

Select the probes that could expose a consequential mistake here. A local appearance switch may need one reversal. A payment or message to other people deserves the second press, the lost reply and the return.

Try [the room booking](references/specimens.md#one-demonstration-two-implementations). Two implementations finish the demonstration with identical screens and records. Close the panel while a change is pending and then refuse it. One explains that the room is still at 14:00. The other keeps showing 15:00 for a booking that never moved.

## Control the sequence

Failures involving timing are easy to miss and easy to misreport. Hold a reply, fail it deliberately or use the product's test environment. Record the order of events. “Sometimes the time is wrong” becomes useful when it reads “refusal arrives after the panel closes”.

Change one condition at a time when looking for a cause. Include a nearby control that should succeed. In the booking example, a refusal with the panel open is reported correctly by both versions. That comparison points to the closed panel and rules out a general failure to handle refusals.

Use test accounts and reversible data. Avoid sending real messages, charging real cards or deleting someone's records to prove a point. If a probe requires that, describe it and leave it unperformed until someone authorizes it.

## Follow the way back

Determine what the person can do from each state you reached. Check whether unfinished input survived, whether trying again repeats a completed effect and whether focus landed somewhere useful. A clear error with no available next step may leave the task just as stuck. See [a retry that sends twice](references/examples.md#a-retry-that-sends-twice).

Return later, from another entry point, without the original message on screen. Someone who missed a brief notice still needs to learn the result. See [a notice nobody saw](references/examples.md#a-notice-nobody-saw).

## Separate a defect from a different choice

Compare the observed result with the recorded promise.

- **A broken expectation.** The sequence, the source of the expectation and the wrong result are established.
- **An unresolved risk.** The path exists but the result could not be observed. State what would settle it.
- **An alternative design.** Another behavior might be pleasant. The present one keeps its promise.

Check for an intentional protection before criticizing friction. A pause before a permanent removal may be doing its job. See [a confirmation worth keeping](references/examples.md#a-confirmation-worth-keeping).

## Report the sequence and the consequence

> **A refused change still appears to have succeeded.**
>
> Choose 15:00, press Save, close the panel and let the booking system refuse. The list shows 15:00 with no message. The booking system has 14:00. Someone could arrive an hour late.
>
> Show the confirmed time and the refusal even when the panel is closed. With the panel open the same refusal is reported correctly.

Anyone should be able to repeat it from that description. Describe the required outcome and leave the mechanism open. Order findings by consequence and by how readily people will reach them.

## Verify the correction and stop

Repeat the original failing sequence, then the ordinary route and the nearby control. A correction that disables Save while waiting must also restore it after a refusal. Look for a correction that moved the failure, such as a message that now appears for the wrong booking.

Finish when the promise holds through the interruptions that matter, or when the remaining gaps are stated with their consequences. Additional probes earn their time by being able to change the decision. See [a flow that needs no more probing](references/examples.md#a-flow-that-needs-no-more-probing).
