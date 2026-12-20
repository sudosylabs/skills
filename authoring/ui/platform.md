# Platform and Implementation · reproduction notes

All examples run locally in a browser. Keep each complete skill folder together. The maintenance page loads adjacent scripts. The observed environment used Chromium 159 on macOS, 820 CSS pixels wide, device scale 1, full-page captures and no external content. Reset or reload between comparisons. The negative controls intentionally lose behavior. Do not copy their faults into a product.

## Eight comparisons

| Case | Intervention | Check outside the presentation |
| --- | --- | --- |
| [Editing](../../skills/platform-conventions/references/specimens.md#compare-editing-capabilities) | Compare a browser input, imitation and adapted input, plus two apparent links. | Select and replace a range. Inspect the resulting text, focus, destination address and history. |
| [Windows](../../skills/platform-conventions/references/specimens.md#resolve-the-command) | Select Dunes, activate Office, then Stop selected with and without the global fault. | Verify Audio versus Dunes. Advance while both views are closed. Compare a live return with replacing the job snapshot. |
| [Two clients](../../skills/platform-conventions/references/specimens.md#compare-the-same-operation) | Continue offers 41 and 42 in the list and again from details. Repeat under the name-matching fault. | Expect 40 and zero MB scheduled in each normal route. Check the approval request independently of client agreement. |
| [Transfer commands](../../skills/accessible-interaction/references/specimens.md#inspect-or-stop) | Change grouping, inspect Office, advance and stop Laptop. | Compare exposed names, descriptions, focus and both resulting jobs. |
| [Alternative encounters](../../skills/accessible-interaction/references/specimens.md#find-the-result) | Move the save result out of view, fail the next edit, retry, move and undo a marker, expire a practice code and remove the sound cue. | Check the stored value, unfinished input, marker position, undo count, availability of old digits and route to the pending request. |
| [Row contracts](../../skills/design-systems/references/specimens.md#compare-real-consumers) | Request the Office exception and change folder while waiting. Switch implementation, reject and try again. | Inspect both saved settings and the pending description in each implementation. |
| [Shared roles](../../skills/design-systems/references/specimens.md#change-one-relationship) | Toggle each change independently and together. Tab to Archive files. | Inspect computed focus width, both gaps, foreground versus fill and both transforms. |
| [Maintenance](../../skills/design-systems/references/specimens.md#maintain-the-same-feature) | Compare original and modified source in both structures. Try the stripped control last. | Compare an independent delivery sequence, label activation, disabled state, remembered preference and the host's rejection of an invalid change. |

## Capturing browser evidence

Use browser developer tools to inspect actual accessibility nodes while the exercise is open. For a programmatic Chromium check, enable the Accessibility domain and request Accessibility.getFullAXTree at each state. Retain the relevant non-ignored nodes and compare role, name, description, value, checked, disabled and live properties. The package reports use “desc” for description. The flat lists omit relationships. Inspect the original tree when hierarchy is in question. Record the browser, version and conditions if results differ.

A tree does not invoke a command. Activate the target using the intended input, inspect the actual record and check where focus and feedback went. The examples use keyboard and browser event paths. They do not measure screen-reader speech, real magnification, platform API routing, OS lifecycle or native text composition. Preserve differences between those observations.

## Maintaining the teaching material

Keep instructions and editable sources together. Re-run both positive and negative controls after changing a source. Compare the rendered result at working size and check the semantic observations before updating the reports. The constrained viewport intentionally allows internal horizontal scrolling. For a clean editing comparison start with the initial text. For the settings comparison capture the same pending state for semantic inspection even if the visual guide also illustrates the confirmed state.
