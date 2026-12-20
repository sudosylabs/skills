# Error Prevention and Recovery · studies

## Stop a partial import

Open [Darkroom](../assets/import.html). Each exercise runs locally in memory and reloads to reset. No actual photographs are read or written. Inspect saved file names to distinguish the import from the one earlier file in the library.

1. With 540 saved, choose Stop importing. Before honoring the request, inspect the outstanding write. Honor stop before write. Check for Walk-0540.jpg and the absence of Walk-0541.jpg.
2. Resume remaining and request Stop again. This time finish the outstanding write. Inspect the saved names and the new settled count.
3. Resume, hide the surface and finish the remaining work. Reopen it. Check the original file and all 1,000 imported names. The library should contain 1,001 distinct files.
4. Start with 999 saved. Request Stop and let the last write finish. Completion wins. Compare with stopping before the last write.

![The import settled at 541 and the library contains 542 files because one existed previously.](../assets/import.png)

The exercise models a single outstanding write, a known total and permission to resume. The inventory stores names separately from the reported count. It cannot establish real storage durability, collision handling or restart behavior. A real destination may also need content checks.

## Challenge the inventory

Reset [Darkroom](../assets/import.html) at 540 saved. Finish one write. Stop before the next write, resume and finish the remainder. Expect 460 new writes to 460 distinct names. Now use Repeat last write for comparison. The same 1,001 files remain, including the unrelated earlier photograph. Inspect the journal's final two names.

![The final inventory conceals a deliberate repeat. The journal reports 461 writes to 460 names.](../assets/repeat.png)

The deliberate extra write is a negative control. The journal begins after the fixture's initial records. It counts calls to the simulated storage boundary, without establishing physical writes, durability or exactly-once behavior on another system.

## Undo one move

Open [Field notes](../assets/marker.html). Drag First call from 18 toward 31 seconds. Before releasing, compare the moving flag with the stored position. Release inside the track. Verify one undo entry. Use Another editor updates note, then Undo move. The position should return to 18 while the east bank note survives.

Try a second drag and press Escape or I while holding. Also release outside the track. Verify no position change or new undo entry. Use the numeric field and Move marker to reach 31 without dragging. Try 61 and correct it without losing the previous committed value.

![Position 31 with one undo entry and the independently updated note.](../assets/marker.png)

The note change is simulated. The example deliberately limits reversal to the position of one surviving marker. It provides no collaboration or conflict-resolution protocol.

## Protect the unfinished position

Reset [Field notes](../assets/marker.html). Enter 31 without submitting. Update the note through the exercise controls. The input should remain 31, the flag and stored record 18, and undo history empty. Until you apply or discard the typed position, dragging and undo are unavailable here. Move, then undo. Confirm the new note survives.

![The draft still contains 31 after an unrelated edit. The record remains at 18 with no new undo entry.](../assets/draft.png)

Grab the right edge of the flag and move three pixels left. Repeat at its center and left edge, then try a narrow window. A small movement can round to the same whole second. It must not move right. Compare equal displacements from different grip points. The last pixel inside each track endpoint allows reaching 0 or 60. Return to the start before releasing and check that no undo entry appears.

## Choose the protection

Consider three commands beside the same recording. Establish the actual effects first.

| Intention | Plausible treatment | What to inspect afterward |
| --- | --- | --- |
| Remove from an album | Remove immediately with a restore route if membership is reversible. | The original still plays and other albums retain it. |
| Delete the only recording | Identify the recording, affected collections and permanent loss before explicit commitment. | The correct recording disappeared and adjacent records survived. |
| Revoke a public link | Explain that future access ends and downloaded copies remain. | A new request is denied. A previously downloaded copy still exists. |

If the problem is accidental activation beside Play, first separate the commands. If the person believes deletion only removes membership, fix the representation. A confirmation alone does little to repair either cause. These are comparison cases, not capabilities of the exercise.
