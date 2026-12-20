# Independent UI Criticism · reproduction notes

These examples run locally with fictional data. The reviewed captures used headless Chromium 159 on macOS, device scale 1 and 760 CSS pixels wide unless a row gives another size. Reload or reset between comparisons. The faulty versions are deliberate. Do not copy them into a product.

| Study | Conditions | Evidence to compare |
| --- | --- | --- |
| [Boarding](../../skills/visual-review/references/specimens.md) | 760 × 480. Capture #approved, #shifted, #detached, #demanding and #revised as {fragment}.png. | Distance from the warning to both neighboring rows, changed pixels against approved, clipped names. |
| [Rooms](../../skills/interaction-review/references/specimens.md) | 760 × 600. For accepted-a and accepted-b choose 15:00, Save and accept. For refused-a and refused-b press Escape before refusing. | Displayed time, stored time, requests and guest notices in every row of the sequence table. |
| [Porter](../../skills/accessibility-review/references/specimens.md) | 760 × 640. Focus the first Remove and press Space once for removed-a and removed-b. | Exposed names against the files removed, focus destination, name check. |
| [Folio tabs](../../skills/visual-review/references/specimens.md#two-tabs-and-no-answer) | 760 × 400. Capture tabs.png. | The first two windows use the same two fills for the same states. The page text does not name the document. |
| [Harbour window](../../skills/visual-review/references/specimens.md#review-a-complete-window) | 1080 × 680. Capture #approved, #built and #corrected as sailing-{fragment}.png. | Apply each departure alone to the approved view and count changed pixels. Confirm the fills of the selected and striped rows. |
| [Folio search](../../skills/interaction-review/references/specimens.md#an-answer-to-an-earlier-question) | 760 × 700. Type marie, answer newest, then oldest, for late-a and late-b. | The recorded recipient in all three sequences. |
| [Book a visit](../../skills/accessibility-review/references/specimens.md#a-visible-error) | 760 × 620 for error-a and error-b, with Continue activated by Space. 320 × 256 for zoom-a and zoom-b, viewport only, after a second Tab. | Focused control, invalid state, description and title. At both 1280 × 1024 and 320 × 256, whether each focused field is uppermost along its height. |

Recount changed pixels after any new render. Fonts and browser versions change the totals. The teaching point requires the larger count to belong to the harmless shift. Keep the total height of the list equal in the approved and detached views, so only the warning moves.

Keep both implementations in Rooms and Porter identical on the ordinary route. If a screenshot or record of the demonstration distinguishes them, the study no longer tests the review. Retain the controls that succeed in both versions.

These are teaching examples. Their captions reveal the answer. An evaluation of a reviewer needs unseen material without the captions, filenames or implementation labels.

In Harbour, keep one harmless departure with the largest pixel count and keep the flaw that the approved view already contains. A reader who compares only with the reference should miss it. In Folio search, both versions must choose the same person when answers arrive in order. In the visit form, keep the message text and color identical so that the pictures alone favor neither version.

The fixed footer in version A hides different fields in a browser that scrolls differently. Update the table from a fresh run. Emulated size is a stand-in for browser zoom and should be described that way.
