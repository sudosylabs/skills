# Adaptive Layout · comparisons

## Try the transition

Open [Field notes](../assets/recordings.html) in a browser. This self-contained HTML exercise runs local JavaScript and uses no network or persistent storage. Inspect the source before running unfamiliar code. Only this exercise implements interaction. The remaining captures are visual specimens.

1. Begin in a narrow window. Select **Ferry interview**, the second recording. Type a short note.
2. Keep the editor focused. Widen the same window until both panes appear. The checkmark, heading and draft should still refer to Ferry interview.
3. Edit a different recording, then narrow the window. Return to the list. Focus should return to that recording. Reopen Ferry interview and compare the earlier draft.
4. Try crossing the boundary while navigating the list. The narrow layout should retain the list when focus was there. Distinguish the focused destination from the selected one.
5. Reload deliberately. Drafts should be gone. Persistence across reload would be a different promise.

![Narrow view of Ferry interview with a draft about the evening crossing and a return command.](../assets/notes-phone.png)

![Widening reveals Ferry interview selected beside the same draft.](../assets/notes-wide.png)

The demo retains one editor and a map of drafts keyed by recording identity. The 46rem boundary was chosen to exercise continuity. It has no claim to be the optimum for this editor. At a 16 px browser default compare 736 with 737 CSS pixels. At 737 the list gets about 236 pixels before internal padding and the editor pane gets about 501. Try a longer title, compare the cost of losing simultaneous access and choose the production boundary from that evidence. Test just below and above the actual boundary in your environment. The two captures illustrate a pair of states. Try the steps to establish how they relate.

## What survives enlargement

![The middle dialog clips its decision and actions as type grows. The final dialog grows to show the same wording and actions.](../assets/dialog.png)

[Dialog source](../assets/dialog.html). B intentionally clips content. C preserves it in the available height. Try a short viewport separately before claiming the action is reachable.

![An English switch label fits. Enlarged German is truncated in B and wraps completely in C.](../assets/translation.png)

[Translation source](../assets/translation.html). Compare B and C for wrapping alone. A changes both size and language. Distinguish this stress example from the measured translation in the primary text.

## When two changes meet

![English and German fit at ordinary size. Enlarged English fits. Enlarged German loses the verb until wrapping is allowed above the next setting.](../assets/combined.png)

In the [combined study](../assets/combined.html) each label gets 320 CSS pixels. Keep the switch, gap and Arial face fixed. Compare across each row for language and down each column for size.

| Single-line advance in this render | 16 px | 21 px |
| --- | ---: | ---: |
| English | 178 | 233 |
| German | 302 | 397 |

Testing the first row and first column would miss the failure. In the last view wrapping restores “nachfragen” and the neighboring setting moves down with its own switch. Check both affiliations and the room left below. These are local browser measurements and illustrative translations.

## Where extra space goes

![Folio removes the permanent contents column and leaves Contents available at the top.](../assets/folio-narrow.png)

![The wide reader regains an outline but keeps the text column bounded.](../assets/folio-reading.png)

![The same wide window lets the article grow to the remaining space. Lines extend farther across the window.](../assets/folio-wide.png)

Compare the repeated return to the left edge. The narrower reading column can be useful on a wide display. A workbench has a different reason to use the available width.

![Relay at 800 pixels gives the frame the available width and provides Sources and Inspector commands.](../assets/relay-narrow.png)

![At 1120 pixels the source list and inspector are persistent and the same frame has 752 pixels of stage width.](../assets/relay-single.png)

The wider window actually gives this picture **less** width. The gain is simultaneous inspection. If the assignment requires maximizing the preview across that transition, reconsider when the panels open. These screenshots do not prove that the controls open panels or preserve selection.

## Inspect the studies

Use CSS pixel widths of 926 for the dialog, 460 for translation and 904 for the combined study. Resize the interactive exercise separately. Open the static HTML at 100% zoom and inspect the full page. The fixed renders preserve the original comparison when local fonts or available space differ. Board headings and frames explain the alternatives and are separate from the product.
