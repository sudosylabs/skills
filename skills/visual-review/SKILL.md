---
name: visual-review
description: Review a rendered interface against its intended relationships, character and quality. Use when judging screenshots, comparing an implementation with an approved design or deciding whether visual work is ready.
---

# Visual Review

Establish which decision the review informs and what the design was meant to achieve. Examine the rendered result. Report the differences that matter to that decision, with evidence someone else can check.

A review can find that the work succeeds. Looking for a minimum number of problems produces corrections nobody needed, and each unnecessary correction can disturb something that worked.

## Recover the intention first

Find the request, the approved reference, the product's conventions and any settled decisions. Write down the few relationships the result must preserve before studying the details. “The panel describes the highlighted booking” can be checked. “The layout looks clean” cannot.

Ask how closely the reference binds.

| Reference | What it usually settles | What it leaves open |
| --- | --- | --- |
| An approved design for this screen | Arrangement, emphasis, named values | States and content it never pictured |
| A design system | Components, tokens, spacing steps | How they combine for this task |
| A mood image or another product | A quality, such as calm | Nearly every concrete decision |
| A wireframe | Order and presence | Type, color, finished proportion |

The assignment can override any of these. Someone may require a wireframe's proportions exactly. If nothing establishes the intention, say which qualities you assumed and why the content supports them.

Read the author's explanation after forming your own description of what the render communicates. An explanation can make you see an association the arrangement does not supply. Write one sentence about what the window is for, what leads and what is selected. If the render alone cannot support that sentence, you have found something.

## Establish what the picture is evidence of

Source code and design values predict an appearance. Inspect the render when the environment permits it. Establish the revision, state, appearance, dimensions, scale and fonts. A capture taken before a font loads can support a precise and irrelevant finding. See [a capture from the wrong moment](references/examples.md#a-capture-from-the-wrong-moment).

A static image shows one state at one size. It can establish that two rows are indistinguishable there. It leaves hover, focus, wrapping at another width and the next state unexamined. It also cannot show whether a pale button is disabled. Pair the appearance with the behavior before choosing which one is wrong. See [a pale Delete button](references/examples.md#a-pale-delete-button).

View the whole composition at its intended size first. Notice what leads, which parts appear to belong together and where the work happens. Magnify afterwards to explain something you noticed. Starting with a magnified corner can fill a review with rounding differences while the window's main problem goes unmentioned.

## Judge relationships before differences

A comparison tool reports changed pixels. It cannot say what the change means. Compare two revisions of one approved check-in list.

```text
Revision     Change                             Pixels that differ
First        All content sits 6 px lower              15,922
Second       One warning sits 28 px lower              4,364
```

The first moves everything together. Every association survives. The second places “Trailer length is missing” nearer to Ife Bello than to Tom Reyes, so someone could measure the wrong vehicle. Inspect [both renders](references/specimens.md#two-differences) before reading further into the numbers.

The first difference may still need correction. If the approved design aligns this list with a neighboring panel, or the assignment requires exact reproduction, six pixels can break a real commitment. Establish that commitment before reporting it.

For each candidate finding, finish this sentence. “Because of this, someone will see, believe or do …” If you can supply only a measurement, keep investigating or leave it out.

Complete applications contain many differences at once. Try [the whole Harbour window](references/specimens.md#review-a-complete-window). It has six departures from an approved design and one weakness the approved design already had. Three deserve correction. Sort them before reading the answer.

## Test each state by its weakest comparison

A selected, active or unread treatment only has to be recognized against its alternatives. Find the arrangement where that is hardest.

- **Two items.** With four tabs, the odd one out is the open one. With two, each is equally odd. See [which document is open](references/specimens.md#two-tabs-and-no-answer).
- **The nearest neighbor.** A pale selection can disappear beside a striped row that a mockup left white.
- **States together.** Selected, focused, failed and disabled can land on one row. One may cover another.
- **The other appearance.** A tint that darkens a light surface needs a different direction on a dark one.

Ask what each treatment means without its neighbors. “Darker means open” has to be learned. A tab joined to the page below it shows the relationship directly.

## Challenge convenient content

A reference often contains short names, one warning and a full set of data. Substitute ordinary variation the product supports. Try two similar names, a long translation, an empty list, a failed image and the state that follows the pictured one.

The check-in list with two bookings for Margarethe Lindqvist-Andersson cuts both names before the only words that distinguish them. The approved image contained no sign of this. See [the demanding version](references/specimens.md#the-same-design-with-harder-content). Attribute it correctly. An implementation can reproduce a reference faithfully and expose a weakness in the design itself. Those findings go to different people.

Choose variations from supported use. A name of 400 characters entered to break the layout proves little if the product accepts 60.

## Consider character and craft

An interface can be legible, aligned and still miss an explicit ambition. If the direction called for a warm, tactile journal, examine whether the render carries that through its material, type and rhythm. Point to the treatment that weakens it. See [a correct but anonymous screen](references/examples.md#a-correct-but-anonymous-screen).

Individually reasonable changes can also add up to a loss nobody approved. Compare the current render with the last accepted whole as well as the previous commit. See [twelve approved changes](references/examples.md#twelve-approved-changes).

Name what works and why. “The warning sits with its booking” tells the author what a correction must not damage. General praise tells them nothing. Tightening every gap to recover one lost row can remove the distinction that made the groups readable.

## Separate judgments by what supports them

- **A broken commitment.** The result departs from a requirement, an approved relationship or a supported condition.
- **A credible weakness.** You can explain the mechanism and the likely consequence. The effect on people has not been observed.
- **A preference.** Another treatment would also satisfy the intention.

Keep preferences out of the list of required corrections. Offer one separately if it is useful and label it. See [two acceptable headings](references/examples.md#two-acceptable-headings).

Expect another careful reviewer to notice different things and to rank the same problem differently. Your list is one sample. Give the consequence and the evidence so severity can be argued from them. See [two reviewers and one severity](references/examples.md#two-reviewers-and-one-severity).

Test each finding against its strongest defense before reporting it. Was the departure requested? Does a platform convention explain it? Does the same treatment appear elsewhere, deliberately? Remove the findings that do not survive.

## State a finding someone can act on

> **The selected booking is no longer recognizable.** The panel describes Tom Reyes. His row now has nearly the same tint as the striped rows above and below it, so the three read as one band. Staff record a length in the panel after choosing a row. They can no longer confirm which row that is without matching the name.
>
> Restore a selection that stands apart from the stripe. The approved fill and edge do this. Another treatment may, unless the approved one is binding. Seen at 1080 × 680, light appearance, nine bookings.

It names the affected person and consequence, the evidence, the required outcome and the conditions. Compare [a comment nobody could use](references/examples.md#a-comment-nobody-could-use).

Group symptoms with one cause. A wrong line height might explain six uneven gaps. Order findings by consequence. See [six gaps with one cause](references/examples.md#six-gaps-with-one-cause).

When a reference itself causes the problem, say so and address the person who owns it. An implementer who silently departs from an approved design leaves two versions of the truth. See [a flaw in the approved picture](references/examples.md#a-flaw-in-the-approved-picture).

## Check the correction and finish

Compare the corrected render with the original problem under the same conditions. Then look at its neighbors and repeat the harder content. Letting long names wrap makes rows taller. Check that the last booking remains reachable and the warnings stay attached.

Reopen accepted areas only when the correction affects them. State which appearances, sizes or environments were not examined and what that leaves unknown. Accept the work when the intended relationships, character and commitments hold. See [a clean review](references/examples.md#a-clean-review). Whether the controls behave correctly needs a different examination.

For a small change, one look at the whole, one at the changed relationship and one at its hardest ordinary content may be the entire review.
