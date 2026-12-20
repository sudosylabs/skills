# Accessibility Review · studies

- [The same report twice](#the-same-report-twice)
- [What the browser exposed](#what-the-browser-exposed)
- [A visible error](#a-visible-error)
- [Keyboard and zoom together](#keyboard-and-zoom-together)
- [Write the conclusion](#write-the-conclusion)

## The same report twice

Open [Porter](../assets/files.html). The example holds three fictional files in memory. No file is sent or deleted. The record below the product lists what was actually removed and runs a small check for unnamed and duplicated button names.

1. In A inspect the three Remove buttons in the browser's accessibility tools. Repeat in B. Compare the names and the name check.
2. Reset A. Tab to the first Remove and press Space. Inspect the name of the focused button and the file beside it.
3. Press Space again. Compare the name you activated with the last file in the record.
4. Repeat in B. Find where focus went and how the result is reported.

![Implementation A after one removal. Focus remains on the first Remove button, now beside Audio.wav. No message is visible.](../assets/removed-a.png)

![Implementation B after one removal. Focus is on the heading, and the page says Removed Map.pdf.](../assets/removed-b.png)

The visible rows are correct in both. A purely visual review finds only the missing message. The wrong names appear in neither picture.

## What the browser exposed

Recorded in headless Chromium 159.0.8154.6 on macOS through Accessibility.getFullAXTree. These are the Remove buttons among the non-ignored nodes. Input used dispatched Space key events.

| Moment | A | B |
| --- | --- | --- |
| At load | Remove Map.pdf, Remove Audio.wav, Remove Notes.txt | The same three names |
| After one Space | Remove Map.pdf (focused), Remove Audio.wav | Remove Audio.wav, Remove Notes.txt |
| Files left | Audio.wav, Notes.txt | Audio.wav, Notes.txt |
| Focus | The button named Remove Map.pdf | The heading, 2 files for Office |
| After a second Space | Audio.wav is also removed | Nothing further is removed |
| Name check throughout | 0 unnamed, 0 duplicated | 0 unnamed, 0 duplicated |

The small name check stands in for any rule that asks whether a name exists. It is not a substitute for an established testing tool, and no such tool was run here. A stale name also contains the visible word Remove, so comparing it with the visible button label would not expose the mistake.

Moving focus to the heading is one safe choice. Moving to the next Remove button can suit quick clearing if its name is correct and the removal is reversible. Compare a repeated key press before choosing.

This evidence covers the browser's exposed tree and keyboard input. No screen reader, voice control or person was involved. Whether the status is spoken, and when, remains unknown.

## A visible error

Open [Book a visit](../assets/visit.html) with `#a`, enter 31/02/2027 as the date and activate Continue from the keyboard. Repeat with `#b`, reloading after changing the fragment.

![Implementation A. The date has a red border and the message 31 February does not exist. Focus remains on Continue at the bottom.](../assets/error-a.png)

![Implementation B. The same message and border appear and focus has moved to the date.](../assets/error-b.png)

The message is the same in both. It names the problem, suggests what to do and does not depend on color. A review of the two pictures could pass A and treat the moved focus as a detail. Compare what the browser exposes after Continue.

| | A | B |
| --- | --- | --- |
| Focused control | Continue | Date |
| Date's state | Not invalid | Invalid |
| Date's description | None | 31 February does not exist. Enter another date. |
| Page title | Book a visit | Error: Book a visit |
| Status message | None | None |

In A a person whose attention is on Continue receives no change there. Nothing connects the message to the field. Someone reading through the page could still find it, because it is ordinary text after the date. Report the missing connection and the silent failure. Do not report that the error is unavailable.

B has no live message either. It moves focus to the field, whose description holds the message. With several errors, moving to the first would hide how many remain. A summary might serve better. The text criterion for errors is concerned with the description in words, and A supplies that. Its missing state and relationship raise different criteria. Check each one's wording before citing it.

## Keyboard and zoom together

At 1280 × 1024 the page leaves plenty of room. Enlarging to 400% gives it 320 × 256 CSS pixels. Set that viewport, reload and press Tab twice to reach the date.

![Implementation A at 320 by 256. The header and a tall footer cover most of the page. No focused field is visible.](../assets/zoom-a.png)

![Implementation B at the same size. The header and footer scroll with the page and the focused date is fully visible.](../assets/zoom-b.png)

Both pictures were taken at the same moment, with the date focused. In A the field is under the footer. Each field was checked at 20 points from its top to its bottom, to see whether the field itself was uppermost.

| Focused field | A, 1280 × 1024 | A, 320 × 256 | B, 320 × 256 |
| --- | --- | --- | --- |
| Name | 20 of 20 | **0 of 20** | 20 of 20 |
| Date | 20 of 20 | **0 of 20** | 20 of 20 |
| Guests | 20 of 20 | 13 of 20 | 20 of 20 |
| Phone | 20 of 20 | **0 of 20** | 20 of 20 |

Two separate checks would each have passed. Keyboard use at the ordinary size shows every focus. Enlargement without the keyboard shows text that wraps within the width, and someone who scrolls can read it all. A person who enlarges the page and uses the keyboard types a date they cannot see.

Name, Date and Phone are entirely covered by the page's own footer, which is the condition in [Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Guests is partly covered, so that criterion does not count it. The same correction helps all four.

B lets the header and footer scroll away when the window is short. The cost is that Continue is no longer always in view. A smaller fixed footer with enough scroll padding could keep it. Measure again with the longest supported translation, which adds lines to the footer.

These figures come from an emulated viewport in headless Chromium 159 with Tab key events. Real browser zoom was not used. Scroll position after focus is decided by the browser, so repeat this in the others you support.

## Write the conclusion

Here is a report on implementation A that stays within this evidence.

> A keyboard user can complete the form at the ordinary size. At 400% three of four fields are hidden when focused, so the form cannot be completed with confidence. Correct this first.
>
> After a rejected date, the message is visible and is not connected to the field. Focus and the page title give no sign of it. Correct this in the same release.
>
> Examined in Chromium 159 on macOS with keyboard input, two viewport sizes and the accessibility tree. No screen reader, voice control, other browser or person was involved. Try the rejected date with a supported screen reader next, because the second finding predicts silence there and has not shown it.

The last sentence gives the next reviewer an experiment that could prove this report wrong.
