# Reproducing the shared scenes

These original, fictional interfaces let several skills ask different questions about the same work. Edit a shared scene here. Each installed package contains only the renders it uses. Keep a study specific to one skill beside its guide.

Open each local HTML file with the indicated fragment and reload after changing it. Use a fresh browser at 100% zoom with one device pixel per CSS pixel, wait for fonts, then capture the full page without browser chrome. Sizes below describe the initial viewport. The reviewed renders used Chromium 159 on macOS. Installed fonts and browser text metrics can change the result.

| File | Fragment | Width × height | PNG name |
| --- | --- | --- | --- |
| [Signalroom](signalroom.html) | #normal, #loud, #balanced, #quiet | 970 × 500 | signal-{fragment} |
| [Relay](relay.html) | #panels, #joined, #single, #details, #compare | 1120 × 700 | relay-{fragment} |
| Relay | #single | 800 × 700 | relay-narrow |
| [Folio](folio.html) | #flat, #reading, #plain, #tight, #wide | 1140 × 610 | folio-{fragment} |
| Folio | #reading | 420 × 550 | folio-narrow |
| [Porter](porter.html) | #overview, #work, #request, #desk | 920 × 600 | porter-{fragment} |
| [Porter preferences](preferences.html) | #loose, #rhythm | 920 × 600 | porter-{fragment} |

A fragment can select the default treatment even without a matching element. The joined Relay example freezes both previous side widths at this viewport. Recompute them for any other width. Porter’s overview and work views belong to both hierarchy and composition. The rhythm view belongs to both spacing and typography. Verify that the controls remain with the right file or setting in every copy.

Use the fragment without its hash in filenames. Search the visual comparison guides for the filename before replacing every copy. Signalroom’s balanced view also illustrates data typography. Relay’s single view also illustrates adaptation. Folio’s reading view appears in composition, typography and adaptation. The Paperjet inset example reuses the grouping package’s receiving-b.png unchanged.

Check what each comparison holds constant. In the three incident views compare text and element bounds. In Relay compare available image widths and which tools remain visible. In Folio measure the actual paragraph and inspect the line endings. These are still views with original inline artwork. The working resize and return exercise lives in [Adaptive Layout](../../skills/adaptive-layout/assets/recordings.html).
