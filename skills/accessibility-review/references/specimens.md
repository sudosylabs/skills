# Accessibility Review · studies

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
