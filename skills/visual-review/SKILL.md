---
name: visual-review
description: Review a rendered interface against its intended relationships, character and quality. Use when judging screenshots, comparing an implementation with an approved design or deciding whether visual work is ready.
---

# Visual Review

Establish which decision the review informs and what the design was meant to achieve. Examine the rendered result. Report the differences that matter to that decision, with evidence someone else can check.

A review can find that the work succeeds. Looking for a minimum number of problems produces corrections nobody needed.

## Recover the intention first

Find the request, the approved reference, the product's conventions and any settled decisions. Write down the few relationships the result must preserve before studying the details. “The warning belongs to Tom's booking” can be checked. “The spacing looks clean” cannot.

Ask how closely the reference binds. An approved design may require exact reproduction. A mood image may contribute only its calm. A sketch may settle the order of regions and leave type open. If nothing establishes the intention, say which qualities you assumed and why the content supports them.

Read the author's explanation after forming your own description of what the render communicates. An explanation can make you see an association that the arrangement does not supply.

## Examine the thing people will see

Source code and design values predict an appearance. Inspect the render when the environment permits it. Establish the revision, state, appearance, dimensions, scale and fonts you are looking at. A capture taken before a font loads, or from yesterday's build, can support a precise and irrelevant finding.

When only a static image is available, limit the claim to what it shows. It can establish that two rows are indistinguishable at that size. It leaves hover, focus, wrapping at another width and the next state unexamined.

Begin at the intended size with the whole composition. Notice what leads, which parts appear to belong together and where the work happens. Magnify afterwards to explain something you noticed. Starting with a magnified corner can fill a review with rounding differences while the window's main problem goes unmentioned.

## Judge relationships before differences

An automated comparison reports changed pixels. It cannot say what the change means. Compare two revisions of one approved check-in list.

```text
Revision     Change                             Pixels that differ
First        All content sits 6 px lower              15,922
Second       One warning sits 28 px lower              4,364
```

The first moves everything together. Every association survives. The second places “Trailer length is missing” nearer to Ife Bello than to Tom Reyes, so someone could measure the wrong vehicle. Inspect [both renders](references/specimens.md#two-differences) before reading further into the numbers.

The first difference may still need correction. If the approved design aligns this list with a neighboring panel, or the assignment requires exact reproduction, six pixels can break a real commitment. Establish that commitment before reporting it.

For each candidate finding, name the relationship that changed and what someone could now perceive or do wrongly. If you can describe only the measurement, keep investigating or leave it out.

## Challenge convenient content

A reference often contains short names, one warning and a full set of data. Substitute ordinary variation the product supports. Try two similar names, a long translation, an empty list, a failed image and the state that follows the pictured one.

The same list with two bookings for Margarethe Lindqvist-Andersson cuts both names before the only words that distinguish them. The approved image contained no sign of this. See [the demanding version](references/specimens.md#the-same-design-with-harder-content). Attribute it correctly. An implementation can reproduce a reference faithfully and expose a weakness in the design itself. Those findings go to different people.

Choose variations from supported use. A name of 400 characters entered to break the layout proves little if the product accepts 60.

## Consider character and craft

An interface can be legible, aligned and still miss an explicit ambition. If the direction called for a warm, tactile journal, examine whether the render carries that through its material, type and rhythm. Point to the treatment that weakens it. See [a correct but anonymous screen](references/examples.md#a-correct-but-anonymous-screen).

Protect what works. Identify the qualities a correction could damage and say so beside the finding. Tightening every gap to recover one lost row can remove the distinction that made the groups readable.

Separate three kinds of statement.

- **A broken commitment.** The result departs from a requirement, an approved relationship or a supported condition.
- **A credible weakness.** You can explain the mechanism and the likely consequence. The effect on people has not been observed.
- **A preference.** Another treatment would also satisfy the intention.

Keep preferences out of the list of required corrections. Offer one separately if it is useful and label it. See [two acceptable headings](references/examples.md#two-acceptable-headings).

## State a finding someone can act on

> The trailer warning appears to describe Ife Bello. It sits 32 px below Tom Reyes and 19 px above Ife. Staff use it to decide which vehicle to measure. Restore the approved association, where the warning is 4 px below Tom's row. Seen at 760 × 480, light appearance, with three bookings.

It names the affected person and consequence, the evidence, the required outcome and the conditions. The measurements support the judgment. They do not replace it. Leave room for a boundary or another arrangement that restores the same association unless the exact design is binding.

Group symptoms with one cause. A wrong line height might explain six uneven gaps. Order findings by consequence. See [six gaps with one cause](references/examples.md#six-gaps-with-one-cause).

## Check the correction and finish

Compare the corrected render with the original problem under the same conditions. Then look at its neighbors and repeat the harder content. Letting long names wrap makes rows taller. Check that the last booking remains reachable and the warnings stay attached.

Reopen accepted areas only when the correction affects them. State which appearances, sizes or environments were not examined and what that leaves unknown. Accept the work when the intended relationships, character and commitments hold. See [a clean review](references/examples.md#a-clean-review). Whether the controls behave correctly needs a different examination.
