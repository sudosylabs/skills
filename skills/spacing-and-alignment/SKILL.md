---
name: spacing-and-alignment
description: Diagnose awkward gaps, uneven edges, excessive insets or misaligned text and controls when layout values, visible geometry and interaction areas disagree.
---

# Spacing and Alignment

Examine the arrangement as people perceive it. Distinguish the visible content of an element from the space allocated to it, its interaction area and its relationship with surrounding elements.

Establish which elements belong together, which should be separated and which positions should remain predictable. Choose distances and alignments that communicate those relationships in the context of typography, component geometry and the surrounding composition.

Use the product's spatial conventions where they serve the intended arrangement. Investigate the source of unintended distances before adding compensating adjustments.

## Trace the distance to its owner

Start with two visible edges that matter. Follow what establishes each position. The window may contribute a safe area, a parent may position a section, a list may inset its contents and a native field may have its own text padding. An icon can contain unused space inside its viewport. Compare the observed distance with the contributions along the actual layout path.

```text
Window   24
Page     24
Section  24
Group    20
Row      16
```

If all five add leading padding, the label starts 108 units from the window edge. A contributor could compensate inside the row with a negative margin. What happens when that row is reused in a menu without the same ancestors?

Establish what each inset protects. Suppose the group now provides a shared content edge for labels and a heading. Remove the redundant page and section insets. Change the group from 20 to 16 and remove the row's 16. The window and group now supply 40 units. This transfers responsibility to the group. It only works if the row can still cover its intended target, including any interactive gutter.

If a full-width row must own that gutter, keep the 16 inside the row and remove the group inset instead. If the original group needs 20, a total of 44 may already be right. Compare reuse outside the group. Preserve required target dimensions, safe areas and the relationship between the row and its own boundary. A window with adjacent tools might require a different arrangement. See [the inset comparison](references/visual-comparisons.md#which-layer-moved-the-label) and [a parent that needs to change](references/examples.md#a-parent-that-needs-to-change).

A parent often knows how independent siblings should relate. A control usually knows how to position its own contents. A native list may supply both. Verify the actual result. In some layouts margins collapse, space is distributed among flexible children or the largest constraint wins. Adding every declared value may predict a gap that never occurs.

## Establish a rhythm people can use

Compare the gaps within a decision, between independent decisions and between sections. Inspect what each gap associates on both sides. A heading can appear attached to the preceding section if the space below it is larger than the space above it. A common surface may already supply the relationship.

Use recurring distances to let someone anticipate where the next value or action will appear. Preserve deliberate departures where the relationship changes. A permanently separated deletion command can communicate a different consequence. A pause after every ordinary row can break a useful scan path.

Spacing scales provide available distances. Choose among them by purpose. Two gaps may share a value without needing to change together. Determine what should remain stable when changing the density of a toolbar. See [one number in two places](references/examples.md#one-number-in-two-places).

Start a new arrangement with one representative decision. Place the label, its consequence and its control. Give the control a usable area. Repeat the row with a longer explanation, then add a second section. Compare how far the eye must travel to find the explanation, the next decision and the next heading. Use the existing scale to repeat the useful relationships.

In [a complete preferences page](references/visual-comparisons.md#build-the-page-around-a-row), four units join label and explanation. Twelve above and below each row separate decisions. The next heading has additional space above it. Measure the combined distances before changing any one contribution.

## Inspect the line boxes

Consider two stacked text elements separated by eight units. Each has a line height of 20. Increase both line heights to 28 and keep the gap at eight. If the lines distribute the added space evenly, the visible separation grows by eight units even though the external gap remains unchanged.

Font ascent, descent, leading, framework padding and actual glyphs affect the result. Inspect the allocated boxes and visible text. Try letters with descenders, capitals, accents and the relevant fallback faces. Keep a stable alignment when labels change. Avoid fitting the whole layout to one unusually short word.

Compare [line height and baseline specimens](references/visual-comparisons.md#boxes-and-letters). When a large title and smaller count belong on one line, a shared baseline can make them read together. A symbol beside the same title may need alignment to the visible mass of the letters or the surrounding control. Choose the reference edge that communicates the intended relationship.

## Align the relevant parts

Look for meaningful common edges in repeated values, labels and controls. A sequence of row actions can share a trailing edge while the text aligns to a leading edge. Use logical direction where the relationship follows the language. Physical directions may still matter for a canvas, axis or object being manipulated.

Compare a switch beside a label and a three-line explanation. Centering against the entire group can detach it from the controlling label. Aligning with the first line can clarify the target. Where a single native row is the interaction unit, a centered accessory may reinforce that unit. Inspect short and long neighbors together in [Recording preferences](references/visual-comparisons.md#recording-preferences).

Visible shapes can distribute weight unevenly. An asymmetric play triangle centered by its bounding box may appear displaced. Compare a small optical adjustment against the unchanged version at the intended size. Inspect supplied icon padding first. If the asset already contains an adjustment, another offset compounds it. See [an icon that seems too far away](references/examples.md#an-icon-that-seems-too-far-away).

## Preserve usable targets

Identify what someone sees, what responds to input and which surrounding gestures compete. A compact symbol can have generous interactive padding. Enlarging two adjacent invisible targets independently can place part of the same region inside both.

Use the applicable platform's target and spacing requirements. Check actual event routing around the boundary, including any extra hit area the toolkit supplies. A drawing of two non-overlapping rectangles cannot prove which view intercepts a press. Preserve keyboard focus cues and access through alternative inputs. See [optical and target geometry](references/visual-comparisons.md#optical-and-target-geometry) and [a tight toolbar](references/examples.md#a-tight-toolbar).

## Inspect the composition again

Examine what the change asks of neighboring elements. Widening a label column may displace a value, shorten a description or push a command below a visible area. A gap that grows usefully with a window margin may make a switch too distant from its label when applied inside every row.

Compare relevant scales and content lengths. Distinguish raster rounding at one scale from a consistent misalignment. See [a one-pixel difference](references/examples.md#a-one-pixel-difference). Preserve an appropriate existing arrangement when its associations, rhythm, precision and operability already serve the product. If an unclear concept or a misplaced control explains the difficulty, another spacing adjustment is unlikely to settle it.
