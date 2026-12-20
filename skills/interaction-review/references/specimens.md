# Interaction Review · studies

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
