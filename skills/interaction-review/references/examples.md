# Interaction Review · worked examples

- [A retry that sends twice](#a-retry-that-sends-twice)
- [Two presses and twelve holds](#two-presses-and-twelve-holds)
- [Three approvals of one belief](#three-approvals-of-one-belief)
- [The same question for a rehearsal](#the-same-question-for-a-rehearsal)
- [Sometimes it shares with the wrong person](#sometimes-it-shares-with-the-wrong-person)
- [A rollback that went too far](#a-rollback-that-went-too-far)
- [A notice nobody saw](#a-notice-nobody-saw)
- [An offer to close nothing](#an-offer-to-close-nothing)
- [A confirmation worth keeping](#a-confirmation-worth-keeping)
- [A button that never came back](#a-button-that-never-came-back)
- [A flow that needs no more probing](#a-flow-that-needs-no-more-probing)

## A retry that sends twice

A message shows “Couldn't send” with Try again. The reviewer presses it and the message appears. That looks like recovery.

Two different failures produce the same words.

```text
Nothing left the device          The reply was lost
───────────────────────          ──────────────────
Send ──✕                         Send ──────────────▶ delivered
“Couldn't send”                  ✕◀──────────── reply
Try again ─────▶ delivered       “Couldn't send”
                                 Try again ─────────▶ delivered again
Recipient has 1                  Recipient has 2
```

Testing with the network switched off exercises only the left side. Let the request through and drop its answer to reach the right. Inspect the recipient's copy, because the sender's screen looks the same in both.

Report the lost reply as the condition. The message is wrong as well as the result. “Couldn't send” claims knowledge the device does not have. “We don't know whether this arrived” would be true.

A service that recognizes the repeated message and keeps one copy already resolves the duplicate. Confirm that by resending under the same conditions. An identifier in the request is a clue and no proof that the receiver uses it.

## Two presses and twelve holds

A reviewer clicks Submit once and gets one record. A person in a hurry double-clicks.

This is an old and well-documented mistake. [A Trac report](https://trac.edgewall.org/ticket/10138) describes a double click creating two tickets. A maintainer explains that the browser abandons the first request and sends another, while the server completes both. Trac later stopped repeated submission in the form. In [a report about the Evergreen library system](https://bugs.launchpad.net/bugs/1780298), a page for overriding failed holds accepted every press. Twelve clicks could place twelve extra holds. The reporter saw it in Chrome and could not reproduce it in Firefox.

Three lessons for the probe follow.

- **Use the input people use.** A scripted single activation never creates the second press.
- **Follow the unusual branch.** The override page was reached after a first attempt had gone wrong. The main form could pass.
- **Try the supported environments.** One browser's success would have closed a real report.

Count the records afterwards. A button that dims on the first press looks protected even if both requests left before it changed. Guarding the button also leaves a reload, a second window and a lost reply. When duplicates are costly, establish whether the service itself accepts a repeated intention once.

The expectation can reverse. Pressing ＋ twice on a ticket counter should add two. Two quick presses of “Add another guest” may mean two guests. Decide what the second press means here before calling either result a defect.

## Three approvals of one belief

A payment needs three people. One enters it, one checks it and one approves it. All three agree that the principal will stay inside the bank. Reviewing the flow, it is tempting to count the approvals and call the operation well protected.

This happened at Citibank in August 2020. According to [the trial court's findings](https://www.nysd.uscourts.gov/sites/default/files/2021-02/20cv6539%20Citibank%20Opinion.pdf), the software would send the money out unless three separate fields were set. The team believed that one was enough. About $894 million of principal went to lenders along with the intended interest of about $7.8 million.

```text
What everyone believed        What the system would do
──────────────────────        ────────────────────────
PRINCIPAL set                 PRINCIPAL set
→ principal stays here        FRONT, FUND not set
                              → principal is sent out
```

A final warning did appear. It said that funds would leave the bank and asked whether to continue. The court records that it did not state the amount. Some money was meant to leave, so the warning was true, expected and unable to reveal the mistake.

Review the prompt against the mistake it exists to stop.

| The prompt says | Could it surprise someone holding the wrong belief? |
| --- | --- |
| Funds will be sent out of the bank. Continue? | No. They expect some funds to leave. |
| Send $901.8 million to outside lenders? | Yes. They expect about $8 million. |

The second line is this example's suggestion, with the two amounts added together. The court did not test it. The underlying probe applies widely. Enter a plausible mistake, carry it to the last step and ask whether any reviewer would learn something they did not already assume. Extra approvers who see only the inputs repeat the first person's reasoning.

For a transfer between someone's own two accounts, one clear statement of the amount and destination may be all the protection the task needs.

## The same question for a rehearsal

A console can send a drill or a live alert. Choosing either leads to “Are you sure that you want to send this Alert?”

In January 2018 a warning officer in Hawaii sent a live missile alert during a drill. [The FCC's report](https://docs.fcc.gov/public/attachments/DOC-350119A1.pdf) describes that prompt. It was the same for a test and for an alert and gave no chance to review the message. The test and live templates were listed together on one screen.

A careless review would stop there and blame the dialog. The report does not. It found that the officer believed the threat was real, names a misunderstanding of the drill instructions as the primary human error and adds inadequate safeguards. Someone who believes in the attack will answer yes to a better-worded question too.

Keep the two conclusions apart.

- The prompt could not help anyone who had picked the wrong template by accident. That is a weakness of the interface and worth correcting.
- The prompt was not shown to be the cause of this alert. Procedures, staffing and the drill script belong in the account.

The way back deserves equal attention. The agency cancelled the alert about five minutes after sending it. Cancelling stopped further transmission. It did not tell the people who already had the message that it was false. A correction through the same channels went out 38 minutes after the original.

Probe both parts of recovery in any product that tells other people something. Stop it, then look at a device that already received it.

A rehearsal mode whose only effect is on the sender's own screen needs much less. Clear labeling may be enough when a wrong choice reaches nobody.

## Sometimes it shares with the wrong person

A report says that sharing “sometimes picks the wrong person”. Twenty quick attempts all work. It would be easy to write “could not reproduce” and move on.

Turn “sometimes” into a sequence. Ask what can change between seeing a name and pressing Enter. Every keystroke sends a search, and the answers may return in any order.

```text
Typed        m      ma     mar    mari   marie
Asked        1      2      3      4      5
Answered                                 5  → Marie Okafor
             1  → Mara Quist, Marcus Bell, Marie Okafor, Marit Dahl
Enter        Mara Quist
```

On a fast local connection answers return in order, so twenty attempts repeat one favorable case. Hold them and release the last one first. Now the failure happens every time. Operate [the study](specimens.md#an-answer-to-an-earlier-question) to see it.

> Type “marie” and let the answer to “marie” arrive before the answer to “m”. The list returns to four people with Mara Quist highlighted. Enter shares the plan with her. When answers arrive in order, Marie Okafor is chosen.

Now an author can correct it and prove it. Waiting longer after each keystroke makes the sequence rarer and leaves it possible. Ask whether an answer is checked against the current question.

A late answer is harmless where nothing acts on position. A weather panel that briefly shows an older temperature and corrects itself may need nothing.

## A rollback that went too far

A shopping list shows each change at once and saves it in the background. If saving fails, the list returns to its earlier state. The review refuses one change and sees it reversed. That appears to settle recovery.

```typescript
async function change(edit: Edit) {
    const before = list;
    list = apply(list, edit);
    try {
        await save(edit);
    } catch {
        list = before;
    }
}
```

Make two changes before the first answer arrives.

| Event | List shows | Stored |
| --- | --- | --- |
| Start | Milk 1, Eggs 1 | Milk 1, Eggs 1 |
| Milk to 2 | Milk 2, Eggs 1 | Milk 1, Eggs 1 |
| Eggs to 12 | Milk 2, Eggs 12 | Milk 1, Eggs 1 |
| Eggs accepted | Milk 2, Eggs 12 | Milk 1, Eggs 12 |
| Milk refused | Milk 1, **Eggs 1** | Milk 1, Eggs 12 |

The snapshot was taken before both edits. Restoring it removes a change that succeeded. Someone may buy one egg, or enter 12 again.

One refusal was the right first probe and could not reveal this. Two overlapping edits with different outcomes can. Reversing only the refused edit, or reading the stored list again, would each pass.

If the product prevents a second edit until the first is answered, this sequence cannot occur. Confirm that it does, then leave the code alone. Check whether a shopper would accept the wait.

## A notice nobody saw

An export finishes while the person works in another window. A notice appears for four seconds. The file exists, so the operation succeeded.

Return after the notice has gone and try to learn the result from the original page.

```text
Page still says            Page says
“Preparing Spring.zip”     “Spring.zip is in Downloads. Finished 14:12.”

Report the missing         The notice was a convenience.
route to the outcome.      Accept it.
```

Reviewers tend to see every notice because they are waiting for it. Look away on purpose. Start the export, do something else for a minute and come back by the route a person would use.

Making the notice last longer helps someone who was slow to look. It does nothing for someone who was in another room.

## An offer to close nothing

A browser offers Close All Tabs. Pressing it opens a confirmation. With nothing open, the flow still runs.

Firefox for iOS contained this case. During work on [its tab tray](https://github.com/mozilla-mobile/firefox-ios/issues/26413) an engineer noticed that private mode offered to close all tabs when none were open, and that the new wording would read “Close 0 Tab”. The team chose to make the command unavailable when there is nothing to close. Localization also asked for the number to follow the words.

The task was to change a message. The missing case surfaced because the new message had to state a number. Probe a command's smallest amounts deliberately.

| Amount | Question |
| --- | --- |
| None | Should the command be offered at all? |
| One | Does the wording still make sense? |
| Many | Is the number visible before the commitment? |

An unavailable command can also trap someone who cannot tell why. With an empty tab list on screen the reason is plain. A disabled Pay button on a long form needs an explanation.

## A confirmation worth keeping

A reviewer finds the extra step before closing a shared workspace annoying and proposes removing it. Closing disconnects six people and cannot be reversed. The dialog names both facts.

Preserve it unless another protection covers the same mistake. Ask what the person learns at the moment of the pause. Here they may learn that six people are still working.

The same dialog before closing an empty personal workspace teaches nothing. Removing that case is a reasonable suggestion, and it protects the important one. People stop reading a question that is nearly always irrelevant.

Report the observation behind the annoyance. “I was asked four times in ten minutes and nothing was at stake” gives the author a frequency to work with. “Confirmations are bad practice” does not survive the six colleagues.

## A button that never came back

A review found that pressing Save twice created two bookings. The correction disables Save after the first press. The original sequence now passes.

Repeat the neighboring sequences as well.

| Sequence | Before | After |
| --- | --- | --- |
| Save twice, accepted | Two bookings | One |
| Save, refused, choose another time, Save | Works | **Save stays disabled** |
| Save, no answer for a minute | Can try again | **No way forward** |

The defect has become a dead end for exactly the person whose first choice was refused. The failure was moved from a careless press to a careful one.

A correction that holds one request and releases the command on every outcome, including no answer, satisfies all three rows. The last outcome needs care. Offering Save again after a lost reply returns to [a retry that sends twice](#a-retry-that-sends-twice).

Checking only the reported sequence would have accepted this. Checking everything in the product would be out of proportion. The useful neighbors are the other ways the same request can end.

## A flow that needs no more probing

A switch changes the density of a local list. The reviewer toggles it, reverses it quickly, restarts the application and finds the chosen value in place.

> Accepted. The choice applies at once, survives a restart and reverses. It stays on this device, so there is no reply to lose.

No other person or system is involved. Simulating a lost network reply would test something the feature does not use. Adding it can look thorough and delays a sound change.

If the preference later synchronizes between devices, two different choices can meet. That is a reason to look again, at that point and for that question.
