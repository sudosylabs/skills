# Platform Conventions · studies

## Compare editing capabilities

Open [Field notes](../assets/editing.html). These local exercises use fictional records and run in memory. B deliberately imitates an editing surface. Use only sample text.

![A plain browser input and two visually similar rounded fields. Only the last rounded field uses the browser editor.](../assets/editing.png)

Select “dawn” using the platform's editing keys, type “dusk” and undo. Try moving to the beginning and inserting a character. Clear C and check where focus returns. Compare the records below the fields. Tab to both Recordings destinations and try Enter. Inspect available browser actions, including opening the destination separately.

Chromium exposed all three as textboxes and both destinations as links. B appended a character despite an attempt to move to the beginning. A and C supported replacing the selection. The imitation has no selection model. The link imitation has no actual destination address. See [observed browser semantics](browser-observations.md). The study does not implement search, native input methods or an alternative editor.

## Resolve the command

Open [Relay](../assets/windows.html). Choose Dunes in Studio, activate Office without changing its selection and use Stop selected. Audio should stop. Reset and repeat with the global-selection fault enabled. Inspect both records.

![The selected Audio job remains at 38 percent while the globally remembered Dunes job has stopped in another window.](../assets/wrong-window.png)

![With the active window used as context, Audio stops and Dunes stays at 25 percent.](../assets/right-window.png)

With the fault off, use the row command for Map while Audio remains selected. Check both jobs. Capture a checkpoint. Close both simulated windows, advance jobs and reopen. Compare the running values with Restore checkpoint. Restoring replaces the progress records with the earlier snapshot, including earlier decisions. This is a deliberately bounded reconstruction exercise. It does not launch another process or demonstrate actual platform menu behavior.

## Compare the same operation

Open [Porter](../assets/approval.html). Run each offer in the list. Switch to list and detail. Inspect each offer, continue and return. Check that focus returns to its initiating item. Each attempt starts with the same input facts.

![Two Archive.zip offers in a list. Office schedules 40 MB on offer 41 and requests approval on offer 42.](../assets/list.png)

![A compact detail page for offer 42 reaches the same approval decision.](../assets/compact.png)

| Offer | Established contract | Receiver observation per attempt |
| --- | --- | --- |
| 41 | Existing approval and 60 MB already received | Schedule 40 MB, no fresh approval |
| 42 | Different identity, no grant | Schedule zero, request approval |

Enable the name-matching fault. Both presentations now agree on the wrong result for 42. Check the independent expectations above before treating agreement as success. These views share one simulated policy and journal. They demonstrate the need for a common expectation, without proving independent native clients conform.
