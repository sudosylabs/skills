# Design Systems · studies

## Compare real consumers

Open [Porter's settings](../assets/settings.html). Inspect Local rows, Universal row and Composed controls in the editable HTML. A local row can directly associate its label and explanation. The universal example insists on descriptive copy and drops the programmatic association. The composed version shares the labeled checkbox and lets the folder command retain its own structure.

Begin an Office change, change the folder and switch implementations before the response. The folders are fictional. Inspect the disabled pending control, available explanation and actual stored rule. Reject the change, then make it again and confirm.

![Universal rows repeat instructions and leave the Office checkbox pending while the saved folder has changed.](../assets/universal.png)

![Composed controls omit redundant descriptions and preserve the confirmed Office override.](../assets/settings.png)

These images show different states. Compare the same state in the live exercise before attributing a difference to the component. Chromium exposed the Office explanation on the local and composed checkboxes while the universal version lost it. See [the recorded observations](browser-observations.md).

## Change one relationship

Open [the ownership study](../assets/roles.html). Toggle one change at a time. Use Tab to inspect focus on Send and Archive. The controls demonstrate appearance only. Compare the computed gaps, transforms and colors in the observer.

![One shared value tightens both groups, lightens the filled action and moves the folder with the triangle.](../assets/coupled.png)

![The purposeful mapping preserves dialog spacing and button fill and moves only the triangle.](../assets/roles.png)

With independent declarations, the example corrects focus only on Send. Follow the remaining consumers before declaring success. With a single shared gap, tightening the toolbar from 12 to 8 also tightens the dialog. With a shared accent, lightening the text link weakens the white button label. The final treatment shares the focus decision but changes the gap, link and artwork locally. Inspect the selectors in the source. These outcomes follow from specific assignments, not inevitable properties of tokens.

## Maintain the same feature

Open [the notification comparison](../assets/maintenance.html) with the adjacent JavaScript files present. The host supplies the same store, management rule, focus restoration and simulated delivery observer. Switching versions resets the fixture. The sample counts notices and sounds without issuing system notifications.

**Obligation.** Originally each enabled transfer notification includes sound. Add independent sound control. Preserve the remembered sound preference while notifications are off, prevent editing it in that condition, explain the restriction and preserve the management rule.

| Structure | Original | Same change applied |
| --- | --- | --- |
| Configuration, adapter and renderer | [Layered](../assets/layered.js) | [Layered plus sound](../assets/layered-sound.js) |
| Direct feature composition | [Direct](../assets/direct.js) | [Direct plus sound](../assets/direct-sound.js) |

Both use the [shared checkbox](../assets/preference.js). The layered addition coordinates the layout key, label lookup, hint lookup and availability rule. Direct composition puts the new control's label, value, condition and callback together. Both also need the host's new sound state and delivery policy. The host selects the baseline or modified behavior for the comparison. The layering could earn its place if an independent consumer actually used the schema. Here I would remove the single-kind dispatch and mappings.

1. In both originals turn notifications off, deliver, turn them on and deliver again. Expect one notice and one sound across two deliveries.
2. In each modified version turn notifications off. Sound should remain checked, unavailable and explained. Deliver once. Restore notifications, deliver again, turn sound off with Space and check focus. Cycle notifications off and on. Deliver again. Expect three deliveries, two notices and one sound.
3. Enable management. Neither preference should be mutable. Clear management and inspect the remembered choices.
4. Try [Removed too much](../assets/stripped-sound.js). Click the text and inspect the keyboard and accessible paths. Attempt a sound change while notifications are off. The host rejects it but the control offered an invalid choice.

![Sound remains checked and disabled when notifications are off. The reason remains available.](../assets/maintenance.png)

![After removing the behavioral wrapper the unlabelled checkbox accepts an attempted change that the host refuses.](../assets/stripped.png)

The negative control shows why retaining enforcement alone is insufficient. Verify the complete composed task before simplifying the component further. These exercises compare source and local behavior. No contributor-time or user-performance study was conducted.
