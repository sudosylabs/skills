# Independent UI Criticism · reproduction notes

These examples run locally with fictional data. The reviewed captures used headless Chromium 159 on macOS, device scale 1, 760 CSS pixels wide, full page. Reload or reset between comparisons. The faulty versions are deliberate. Do not copy them into a product.

| Study | Conditions | Evidence to compare |
| --- | --- | --- |
| [Boarding](../../skills/visual-review/references/specimens.md) | 760 × 480. Capture #approved, #shifted, #detached, #demanding and #revised as {fragment}.png. | Distance from the warning to both neighboring rows, changed pixels against approved, clipped names. |
| [Rooms](../../skills/interaction-review/references/specimens.md) | 760 × 600. For accepted-a and accepted-b choose 15:00, Save and accept. For refused-a and refused-b press Escape before refusing. | Displayed time, stored time, requests and guest notices in every row of the sequence table. |
| [Porter](../../skills/accessibility-review/references/specimens.md) | 760 × 640. Focus the first Remove and press Space once for removed-a and removed-b. | Exposed names against the files removed, focus destination, name check. |

Recount changed pixels after any new render. Fonts and browser versions change the totals. The teaching point requires the larger count to belong to the harmless shift. Keep the total height of the list equal in the approved and detached views, so only the warning moves.

Keep both implementations in Rooms and Porter identical on the ordinary route. If a screenshot or record of the demonstration distinguishes them, the study no longer tests the review. Retain the controls that succeed in both versions.

These are teaching examples. Their captions reveal the answer. An evaluation of a reviewer needs unseen material without the captions, filenames or implementation labels.
