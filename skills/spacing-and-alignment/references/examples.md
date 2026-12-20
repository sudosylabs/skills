# Spacing and Alignment · worked examples

- [A parent that needs to change](#a-parent-that-needs-to-change)
- [One number in two places](#one-number-in-two-places)
- [An icon that seems too far away](#an-icon-that-seems-too-far-away)
- [A tight toolbar](#a-tight-toolbar)
- [A one-pixel difference](#a-one-pixel-difference)

## A parent that needs to change

A settings surface already supplies 20 units around each group. A row imported from a standalone sheet adds another 16. The same row is also used directly on a plain surface.

```css
/* A local compensation that travels to every consumer. */
.setting { margin-inline-start: -16px; }
```

Compare removing the redundant wrapper inset where it is introduced, or letting the group provide the shared content edge while the independently interactive row keeps its internal target area. Review the plain surface and any focus ring clipped at the edge. A deliberate full-bleed divider can justify extending one element beyond the text edge.

## One number in two places

A toolbar uses 12 units between groups. A dialog uses 12 between a message and its choices. Tightening all uses of a shared medium value to fit one extra toolbar command can weaken unrelated dialogs. Change the toolbar relationship. If a compact density mode deliberately governs both, test the mode across both contexts before giving them independent constants.

## An icon that seems too far away

A folder drawing uses only the middle of its viewport. Reducing the shared icon-to-label gap fixes that row but crowds every ordinary symbol. Inspect the art bounds, the control's content inset and the text's visible leading edge. Try a better-sized asset or a local correction. A family that already compensates for shape should keep that treatment.

## A tight toolbar

Two 20-unit icons are 34 units apart center to center. Each has a proposed 48-unit target centered on the icon. Their targets overlap by 14 units along that axis. Moving their centers to 60 leaves 12 units. These figures illustrate geometry only. Test which command receives a press, how someone cancels it and whether the alternative remains usable at the actual width.

## A one-pixel difference

Two adjacent controls share their leading coordinate but use borders with different alignment relative to the path. At fractional scale a single edge appears soft. Compare actual raster output at the affected scale and another supported scale. Correct a misaligned stroke where it originates. An offset on the entire toolbar may fix one image and move every other edge.
