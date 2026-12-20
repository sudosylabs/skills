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

Write it first because the implementation is persuasive. After reading that Save stores a local value and sends a request, “it saved locally” starts to sound like success. The person was told the booking moved.

## Operate the complete route

Use the running product when it is available. Perform the ordinary task first with realistic material and the actual input method. Check three things separately.

- What the person sees.
- What the responsible system recorded.
- What another affected person received.

Agreement between a message and a list proves little if both read the same optimistic value. Inspect the booking system, the recipient's copy or the stored file. If that boundary is out of reach, say the effect was not confirmed.

Several people agreeing proves little when they share one belief about the system. In a real payment, three people approved a transfer none of them intended. See [three approvals of one belief](references/examples.md#three-approvals-of-one-belief).

Reading the code can reveal a suspicious path and establish some failures conclusively. It can also miss a platform behavior that changes the outcome. Report which method supported each conclusion.

## Choose interruptions from the operation

Look for the moments when two facts can disagree. They usually lie between a press and its acknowledgment, between a request and its reply, and between leaving and returning. Ask what could plausibly happen there.

| Moment | A useful probe | The mistake it can expose |
| --- | --- | --- |
| Before commitment | Change the choice, then leave | An abandoned choice that escaped |
| At commitment | Press twice. Press Enter and click. | One intention carried out twice |
| While waiting | Edit the value, close the surface, open another item | A reply applied to the wrong thing |
| When the answer arrives | Refuse it. Delay it. Deliver two in reverse. | A lost refusal or an old answer |
| After completion | Reopen, undo, repeat | A result that cannot be found or reversed |
| On return | Start elsewhere, restart, use the empty state | A draft lost or an offer with nothing behind it |

Select the probes that could expose a consequential mistake here. A local appearance switch may need one reversal. A payment or message to other people deserves the second press, the lost reply and the return.

Try the smallest amounts too. A command that works for twelve items may make an empty promise for none. See [an offer to close nothing](references/examples.md#an-offer-to-close-nothing).

Try [the room booking](references/specimens.md#one-demonstration-two-implementations). Two implementations finish the demonstration with identical screens and records. Close the panel while a change is pending and then refuse it. One explains that the room is still at 14:00. The other keeps showing 15:00 for a booking that never moved.

Then try [a search whose answers arrive late](references/specimens.md#an-answer-to-an-earlier-question). Nothing fails and no message is missing. The highlighted person changes after the right one was already on screen, and Enter shares a document with a guest from another company.

## Control the sequence

Failures involving timing are easy to miss and easy to misreport. Hold a reply, fail it deliberately or use the product's test environment. Record the order of events. “Sometimes the time is wrong” becomes useful when it reads “refusal arrives after the panel closes”. See [sometimes it shares with the wrong person](references/examples.md#sometimes-it-shares-with-the-wrong-person).

Change one condition at a time when looking for a cause. Include a nearby control that should succeed. In the booking example, a refusal with the panel open is reported correctly by both versions. That comparison points to the closed panel and rules out a general failure to handle refusals.

Repeating an uncontrolled attempt twenty times can produce twenty fast replies. It establishes that fast replies work.

Use test accounts and reversible data. Avoid sending real messages, charging real cards or deleting someone's records to prove a point. If a probe requires that, describe it and leave it unperformed until someone authorizes it.

## Examine the moment of commitment

Read the final prompt as if the person has misunderstood the situation. Could it correct them? A confirmation that repeats their intention, or asks the same question for a rehearsal and the real thing, will be answered from the belief they already hold.

Look for the particulars that would surprise someone who is about to make a mistake. They may be the amount, the recipients, the object or the irreversibility. See [the same question for a rehearsal](references/examples.md#the-same-question-for-a-rehearsal).

Check for an intentional protection before criticizing friction. A pause before a permanent removal may be doing its job. See [a confirmation worth keeping](references/examples.md#a-confirmation-worth-keeping).

## Follow the way back

Determine what the person can do from each state you reached. Check whether unfinished input survived, whether trying again repeats a completed effect and whether focus landed somewhere useful. A clear error with no available next step may leave the task just as stuck. See [a retry that sends twice](references/examples.md#a-retry-that-sends-twice).

Distinguish stopping from correcting. Cancel can prevent further copies of a message while everyone who received one still believes it.

Examine what a failure restores. An early value that returns to a saved snapshot can also erase a later change that succeeded. See [a rollback that went too far](references/examples.md#a-rollback-that-went-too-far).

Return later, from another entry point, without the original message on screen. Someone who missed a brief notice still needs to learn the result. See [a notice nobody saw](references/examples.md#a-notice-nobody-saw).

## Separate a defect from a different choice

Compare the observed result with the recorded promise.

- **A broken expectation.** The sequence, the source of the expectation and the wrong result are established.
- **An unresolved risk.** The path exists but the result could not be observed. State what would settle it.
- **An alternative design.** Another behavior might be pleasant. The present one keeps its promise.

Try to defeat the finding before reporting it. The service may recognize a repeated request and keep one result. The list may correct itself a moment later. A second press may be a deliberate second act. See [two presses and twelve holds](references/examples.md#two-presses-and-twelve-holds).

## Report the sequence and the consequence

> **A refused change still appears to have succeeded.**
>
> Choose 15:00, press Save, close the panel and let the booking system refuse. The list shows 15:00 with no message. The booking system has 14:00. Someone could arrive an hour late.
>
> Show the confirmed time and the refusal even when the panel is closed. With the panel open the same refusal is reported correctly.

Anyone should be able to repeat it from that description. Describe the required outcome and leave the mechanism open. Order findings by consequence and by how readily people will reach them. A rare sequence that shares private material can outrank a common one that flickers.

## Verify the correction and stop

Repeat the original failing sequence, then the ordinary route and the nearby control. Look for a correction that moved the failure. See [a button that never came back](references/examples.md#a-button-that-never-came-back).

Finish when the promise holds through the interruptions that matter, or when the remaining gaps are stated with their consequences. Additional probes earn their time by being able to change the decision. See [a flow that needs no more probing](references/examples.md#a-flow-that-needs-no-more-probing) and [a complete review of one flow](references/specimens.md#a-complete-review-of-one-flow).
