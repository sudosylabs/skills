# Input, Focus and Selection · studies

## Focus one send two

Open [Porter's file list](../assets/selection.html). The local HTML exercises use fictional records, browser JavaScript and no network. Reload to reset. Product conventions here are illustrative.

Tab to Report, then move down to Invoice. Check the preview and the two checkmarks. Press R to reverse the list without moving focus to the exercise controls. Issue a request and inspect Office's inbox. It should contain Report.pdf and Photos.zip. Invoice remains outside that batch.

![A reversed list preserves Report and Photos as the two requested files while Invoice is previewed.](../assets/selection.png)

Try Space and Shift with the arrows. In this example unmodified movement resets the anchor and a range replaces the prior set. Disable preview on focus and inspect the current item explicitly. Drag a checked item onto the destination. Compare the received identities with the button route. A drop away from the destination should produce no request. This sample uses unique names as identifiers. Real files with identical names require stable identities.

## What received the press

Open [Paperjet](../assets/targets.html) at 720 CSS pixels wide and start at the top. Only Pause and Allow are working product commands. Choose the exercise controls before approaching Pause. A mouse entering Pause triggers the default arrival. The new row may occupy the pointer position before the press. Inspect the trace and the separate record of photos and approvals.

![A new request above active transfers placed Phone's Allow under the pointer. The receiver recorded approval while Photos.zip kept sending.](../assets/approach.png)

Reset and choose Separate below. Repeat the same approach.

![Phone remains discoverable under the transfer. Photos.zip paused and no request was approved.](../assets/protected.png)

In the reviewed render, (642, 554) is inside Pause before arrival. Position depends on fonts and width. Confirm the hit at your own scale. Compare these additional conditions.

- Press Pause with the press trigger. Release at the original position after the layout moves. Inspect both hit locations and the effect.
- Choose Move while pressed. Move a few pixels after pressing Pause. The movement introduces a new request. An interaction that ends over a different command must not approve it.
- Choose Manual only. Press Pause and move off it before release. Try Escape during another press. Neither should approve anything or pause the transfer.
- Tab to Pause and press R. Confirm keyboard focus still identifies Pause and Enter pauses Photos.zip.

The approach trigger simulates one timing window. It does not measure people's intentions or error rates. The separated arrangement demonstrates one correction for this surface. Test whatever lies below it in an actual product.

Compare a held pointer press with a held Space on Pause. Press Escape before releasing each. Here the pointer action is abandoned. In the reviewed Chromium browser releasing Space still activated the focused button. The example deliberately leaves native keyboard behavior intact. Repeat with R instead of Escape while Space is down. In this case focus should stay on Pause while the row moves. Inspect both the focused control and the actual approvals.

## Which computer received it

Open [Relay](../assets/relay.html). Hold Shift through the exercise button, choose Workstation, connect and grant control before delivering its frame. Send A through the exercise button. The retained Office picture must not accept it.

![Workstation is connected and authorized but Office's picture remains. Only Office has received a matched Shift pair.](../assets/stale.png)

Deliver the current frame. Release Shift, send A and inspect both receivers. Workstation should receive a lowercase a. Repeat with the frame arriving before permission. Focus the picture, hold Shift, type A and Tab away before releasing Shift. Try revocation and connection loss while held. With ordinary cleanup enabled the simulated receivers record a release for the old owner and never send that release to the newly selected one.

The key buttons inject sample events directly. Real keyboard events in the exercise use the focused picture. A local journal cannot establish OS interception, native modifier cleanup or successful delivery over a broken connection. Verify those in the actual environment.

## When a release goes missing

In [Relay](../assets/relay.html), focus Office's picture. Hold both physical Shift keys, release the left one and type A. Release the right one and type A again. Reverse their order. In each sequence Office should receive one Shift down, uppercase A, one Shift up and lowercase a. The sample Hold Shift button represents a single separate simulated contributor.

Reset. Enable Drop final release on disconnect. Use Hold Shift, Disconnect and Release Shift through the exercise buttons. This isolates loss from the ordinary blur cleanup that occurs when leaving a focused picture. Compare the local owner and Office's actual modifier state. Reconnect, grant control, deliver a frame and try Send A. Office should receive no letter until you reset its remote keys.

![The local owner is gone while Office still has Shift down. The stale modifier prevents further input after reconnecting.](../assets/lost.png)

Reset remote keys, then send A. Expect a session reset followed by lowercase a. Repeat without dropping the release. The simulated receiver supports inspection and explicit reset. A real system may instead discard input on teardown or require a new session. Verify receiver behavior separately.
