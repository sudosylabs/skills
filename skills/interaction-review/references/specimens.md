# Interaction Review · studies

- [One demonstration two implementations](#one-demonstration-two-implementations)
- [Compare the sequences](#compare-the-sequences)
- [An answer to an earlier question](#an-answer-to-an-earlier-question)
- [A complete review of one flow](#a-complete-review-of-one-flow)

## One demonstration two implementations

Open [Rooms](../assets/booking.html). The example runs in memory with a fictional booking system. The controls below the product hold each reply until you release it. Their record shows what the booking system stored and how many notices guests received. Treat it as the independent check. A person using the product cannot see it.

Begin with the demonstration. In A choose Change time, 15:00 and Save, then accept the request. Repeat in B.

![Implementation A shows 15:00 and confirms the move. The booking system has 15:00, one request and one guest notice.](../assets/accepted-a.png)

![Implementation B shows the same screen and the same record.](../assets/accepted-b.png)

Write down which of the two you would accept. Now leave while the request is waiting. Reset, choose 15:00, Save, press Escape and refuse the request.

![Implementation A still shows 15:00 with no message. The booking system has 14:00.](../assets/refused-a.png)

![Implementation B shows 14:00 and explains that another booking has 15:00.](../assets/refused-b.png)

## Compare the sequences

| Sequence | A | B |
| --- | --- | --- |
| Choose 15:00, then Close | 14:00, no request | 14:00, no request |
| Save, accept | 15:00, one notice | 15:00, one notice |
| Save, refuse with the panel open | 14:00 and an explanation | 14:00 and an explanation |
| Save, close, refuse | Shows 15:00, stored 14:00 | 14:00 and an explanation |
| Save twice, accept every request | Two requests, two notices | One request, one notice |

The first and third rows matter as much as the failures. They show that abandoning a choice is safe and that refusals are normally handled. The fault needs the closed panel. Without those controls a report might blame every refusal.

Look at A again while its request is waiting. It already shows 15:00 beside “Saving…”. B shows “14:00 · Moving to 15:00”. Showing the wanted value early can suit a reversible local choice. Here another booking can win, so the early value needs a dependable way back.

The example makes one person and one room visible. It does not cover a lost reply, a change made by another person or a restart. The record is part of the page and cannot establish how a real booking service would behave.

## An answer to an earlier question

Open [Folio](../assets/search.html). Each keystroke asks a fictional directory for matching people. Nothing is answered until you release it. Type `marie`, then use Answer oldest until no search remains. Press Enter in the field. Repeat in B. Both share the plan with Marie Okafor.

Reset and type `marie` again. Choose Answer newest once. Marie appears alone. Then choose Answer oldest.

![Implementation A. The field says marie. The list shows Mara Quist, a guest from Northlight Press, highlighted above Marcus Bell, Marie Okafor and Marit Dahl.](../assets/late-a.png)

![Implementation B. The field says marie and the list still shows only Marie Okafor.](../assets/late-b.png)

Press Enter and read the record.

| Sequence | A shares with | B shares with |
| --- | --- | --- |
| Answers in order, then Enter | Marie Okafor | Marie Okafor |
| Newest, then oldest, then Enter | **Mara Quist** | Marie Okafor |
| Answer `mar`, type `ie`, Enter before an answer | **Mara Quist** | Nobody, still searching |

The third sequence needs no reordering. A keeps the earlier people on screen while it searches, and Enter acts on them. Retaining earlier results avoids a flicker and can be a good choice. Here the highlighted one is also the target of a command, so the old answer can be acted on as if it were new. B avoids the mistake by showing nobody. That costs a blank moment at each keystroke. Keeping the earlier people visible and withholding Enter would be another answer.

The screenshots show a list that looks normal. Only the disagreement between the field and the list gives it away, and it is easy to overlook when you expect the search to work. The recorded recipient settles it.

The directory answers in the order you choose. A real one might rarely reorder its answers. Frequency matters to priority. Here one occurrence gives a private plan to another company.

## A complete review of one flow

This is a review of implementation A in [Rooms](../assets/booking.html), from the first reading to the report. The decision is whether the change-time flow can ship.

**The promise.** The label and the confirmation establish the first three lines. The product's notice count makes the fourth checkable.

```text
Saving moves the room or tells me it did not move.
Closing without saving changes nothing.
The time I see is the time that is booked.
Guests hear about a change once.
```

**The probes, and why these.** The operation involves another system that can refuse and other people who are told. That makes refusal, leaving and repetition worth trying. A restart was skipped because this example keeps nothing between loads.

| Probe | Result | Kept? |
| --- | --- | --- |
| Save and accept | Room, record and notice agree | Control |
| Choose a time, Close | Nothing sent | Control |
| Refuse with the panel open | 14:00 and an explanation | Control |
| Close, then refuse | Shows 15:00, stored 14:00 | Finding 1 |
| Save twice, accept both | Two requests, two notices | Finding 2 |
| While waiting, read the row | 15:00 beside “Saving…” | Considered below |
| Choose 14:00 again and Save | Sends a request for no change | Considered below |

**What was left out.** Showing 15:00 early is the mechanism behind the first finding. Reported separately, it would be one fault counted twice. If refusals were always explained, the early value could stay. Saving an unchanged time sends guests a needless notice. It is real, small and has a different cause, so it goes in a note and does not hold the release.

**The report.**

> Do not ship yet. Two sequences break the flow's promise.
>
> 1. **A refusal after closing is lost.** Save 15:00, close the panel, refuse. The row keeps 15:00. The booking is at 14:00. People may arrive an hour late. With the panel open the refusal is explained.
> 2. **A second press notifies guests twice.** Press Save twice and accept both. One change sends two notices.
>
> Also noticed. Saving the unchanged time sends a notice. This can wait.
>
> Not covered. A lost reply, another person's change and a restart. A lost reply matters most, because trying again could repeat the second problem.

B passes both findings' sequences and all three controls. It also sends a request for an unchanged time. The note therefore applies to B too, and a review that looked only for the known difference between A and B would miss it.
