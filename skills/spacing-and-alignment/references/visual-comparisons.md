# Spacing and Alignment · comparisons

## Which layer moved the label

![A ruler adds five colored inset contributions to reach 108 units. Removing intermediate and row padding and changing the group inset to 16 gives 40.](../assets/insets.png)

[Inset ruler](../assets/insets.html). Each strip starts at the same origin. Measure to the text box, then inspect the first visible letter. B assigns the inner 16 to the group. A row could own the same 16 if its target needs to extend across that inset. The same text position can conceal different target boundaries.

![A desktop utility with consistent group edges. The folder and its action have their own inset inside a tinted surface.](../assets/paperjet.png)

In Paperjet, the desktop content edge begins at x = 257 in this capture. The folder group begins on that edge. Its label starts another 15 CSS pixels in. Pulling that label to 257 would erase the control's own inset. Other values align with the page's trailing edge or their container. Identify the owner before changing the distance.

## Boxes and letters

![Two label and description pairs with the same eight pixel external gap. The right pair has more space inside its line boxes.](../assets/leading.png)

[Line box study](../assets/leading.html). Both pairs use the same type sizes and words. The shaded areas expose line height. Inspect the ink as well as the space between fills.

![A title beside a smaller count. The lower copies add guides at each text baseline. Centered boxes leave the baselines apart and baseline alignment joins them.](../assets/baseline.png)

[Baseline study](../assets/baseline.html). The guides attach to zero-height inline markers. In the reviewed render A's baselines differ by seven CSS pixels. B's coincide. Compare the unmarked pair before choosing.

## Optical and target geometry

![Three play triangles in equal circles, first with centered bounds and then shifted three and six units. Lower copies show the center axes.](../assets/optical.png)

[Optical study](../assets/optical.html). The outer shape and icon size remain fixed. Decide which feels centered at the intended scale. The guides establish position, not preference.

At toolbar scale I would choose the second drawing here. The broad left part of the triangle makes the first feel left-heavy. In a 32 px circle the second moves only the triangle from x = 10 to 11. Leave the circle, target and surrounding gaps alone. Check the change at the actual display scale. If the supplied asset already compensates, keep it unchanged.

![Two pairs of icons shown alone and with 48-unit targets. The left pair overlaps. The right pair has clearance.](../assets/targets.png)

[Target study](../assets/targets.html). Check the boundary with actual input before making a claim about activation.

## Recording preferences

![Longer descriptions move the centered switches downward.](../assets/recording-center.png)

![Switches align with their controlling label even when the description wraps.](../assets/recording-label.png)

![The same label alignment with a larger gap before each explanation.](../assets/recording-even.png)

Open the [mobile study](../assets/recording.html) at 390 CSS pixels. Compare fragments `#center` and `#label` for alignment, then `#label` and `#even` for the effect of a 4 versus 16 pixel gap. The location explanation communicates who can see that information. Preserve it when adjusting density. These are static visual studies, not native switches.

## Build the page around a row

![The preferences page uses 16 px above and below headings and between labels and explanations.](../assets/porter-loose.png)

![The exception and its consequence are close, with more room before the next section.](../assets/porter-rhythm.png)

Inspect the exception for Office. In the first version the 16 px before its explanation exceeds the 12 px from that explanation to the row boundary. The second spends space where the topic changes. Read the actual contributions in CSS pixels at 920 × 600.

| Relationship | Contributions in the second view |
| --- | --- |
| Page edge | Navigation uses 204. The article adds 32 on either side. Content runs from x = 236 to 888. |
| Title to first heading | 28 after the title line box. |
| Heading to first label | 8 after the heading plus 12 inside the row gives 20. |
| Label to explanation | 4 between 20 px line boxes. The second line stays with its label. |
| Consecutive decisions | 12 below and 12 above, with a divider drawn at the boundary. |
| Change of section | 12 below the last explanation plus 28 before the heading gives 40. |
| Trailing controls | A shared right edge and at least 24 between text and control. The visible switch is 36 × 20. |

I would keep the second arrangement for this content. Its labels already lead to their explanations and the next section reads separately. Rounding the 20 px interval to a favorite multiple or adding another divider solves no demonstrated problem. The static switches establish no hit area.

## Inspect the studies

Use CSS pixel widths of 690 for insets, 746 for line boxes, 770 for baselines, 735 for optical alignment and 656 for targets. Use 390 for Recording preferences and 920 × 600 for Porter. Open the static HTML at 100% zoom and inspect the full page. The fixed renders preserve the original comparison when local fonts or available space differ. Board headings and frames explain the alternatives and are separate from the product.
