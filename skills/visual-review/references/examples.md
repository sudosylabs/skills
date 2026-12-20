# Visual Review · worked examples

- [A correct but anonymous screen](#a-correct-but-anonymous-screen)
- [A pale Delete button](#a-pale-delete-button)
- [A capture from the wrong moment](#a-capture-from-the-wrong-moment)
- [Two acceptable headings](#two-acceptable-headings)
- [Six gaps with one cause](#six-gaps-with-one-cause)
- [A flaw in the approved picture](#a-flaw-in-the-approved-picture)
- [Twelve approved changes](#twelve-approved-changes)
- [Two reviewers and one severity](#two-reviewers-and-one-severity)
- [A comment nobody could use](#a-comment-nobody-could-use)
- [A clean review](#a-clean-review)

## A correct but anonymous screen

A sound journal has an approved direction. It names a hand-drawn waveform, a book-like title and warm paper. The implementation arrives.

```text
Direction                         Implementation
─────────                         ──────────────
Warm paper                        The specified paper color
Waveform drawn like ink           The chart library's default bars
Title set like a book cover       The system face at 24 px
Dates in the margin               Dates in a gray pill beside the title
```

Every label is readable. Everything aligns. An audit of spacing and contrast passes, and that makes it tempting to accept. The only quality that survived is the one expressible as a color value.

Report a broken commitment, because the direction named those qualities. Point to the waveform, the title and the dates. Describe what each was meant to contribute. “The recordings should look kept, as in a notebook. The bars read as a monitoring chart.” That gives the author something to aim for without dictating a drawing.

Avoid repairing character with decoration. Paper texture behind default bars would add a second style and leave the first in place.

If the assignment had asked only for a usable prototype, the same render might be ready. The missing character would then be a note for later. The request decides which review this is.

## A pale Delete button

A confirmation asks whether to delete a key. Delete is drawn in a washed-out tint. From the picture, a reviewer concludes that the command is correctly unavailable until something else happens. Another concludes that the color is wrong.

Public issue trackers contain this confusion in both directions of doubt. A [Modrinth report](https://github.com/modrinth/code/issues/4423) describes a Withdraw button styled as disabled that still opens the withdrawal page. A [Zedis report](https://github.com/vicanso/zedis/issues/162) describes a pale Delete button in a confirmation that does delete the key. In both, the appearance denied something the product would do.

The render alone supports only this much.

```text
Seen          Delete has the product's disabled appearance.
Not known     Whether it responds.
To settle     Press it with disposable data, or inspect its state.
```

If it responds, the appearance is wrong. People may believe they are protected from a deletion that one press completes. If it does not respond, ask whether the person can tell what is missing. The correction depends on that fact. Recoloring a button that is truly unavailable would create the opposite lie.

A third report shows the limit of a screenshot. A [Krypton Toolkit issue](https://github.com/Krypton-Suite/Standard-Toolkit/issues/1806) included pictures of gray but working buttons. A maintainer used a newer build with the pictured settings and saw nothing wrong. Without a version and a small reproduction the issue was closed. State the conditions with the first report.

## A capture from the wrong moment

A comparison marks every line of a settings page as changed. Headings wrap differently and two labels are cut. The reviewer drafts nine findings about spacing.

The page was captured 200 ms after loading. Its brand typeface had not arrived, so the browser drew a wider fallback. A second capture after the fonts finish shows one real difference, a missing divider.

Check the cheap explanations before the expensive ones when *everything* has moved.

| Observation | Likely source | A check that separates them |
| --- | --- | --- |
| All text differs, boxes agree | Font or text rendering | Ask which face was actually used |
| Everything differs by one scale | Device scale or zoom | Compare image and viewport dimensions |
| Only dates and names differ | Live data | Fix the content and capture again |
| One region differs | The design | Examine it |

Do not discard the early capture entirely. On a slow connection people may see that fallback, and clipped labels during loading can be a real finding. It is a finding about loading. The nine spacing corrections would have damaged a correct page.

Rendering also varies between operating systems and browsers. Keep the baseline and the new capture in one environment. Raising the tolerance until a cross-platform comparison passes can hide the missing divider too.

## Two acceptable headings

The implementation sets a page title at 24 px. A reviewer would choose 28. The title already leads the page, fits in both supported languages and follows the product's existing scale. Nothing in the assignment asks for more emphasis.

Record no defect. The temptation is to justify the preference afterwards with a principle such as hierarchy. Apply the principle first. Ask what leads this page now. If the title does, hierarchy is satisfied and 28 is simply another answer.

Suppose a bright promotional banner sits above the same title and people meet the offer first. Now there is a finding. It concerns that competition and could be settled by quieting the banner without changing the title at all.

## Six gaps with one cause

A settings page has six labels that sit two pixels too low. Listing each one suggests six corrections and invites six local offsets.

```text
Page             Labels   Result
Notifications    6        All 2 px low
Storage          4        Correct
```

Compare the two pages. If Notifications uses a different line height, report that once and list the affected places. Then try to disprove it. Find a seventh row using that same line height. If it is correct, the shared line height is the wrong explanation and the six offsets still need a cause.

Keep genuinely separate causes separate. A sixth label that also uses the wrong color has a second problem, and the line-height correction will not touch it.

## A flaw in the approved picture

An approved table marks each booking with a colored dot. Green means boarded and amber means waiting. The implementation matches it exactly.

```text
Approved and built          Contrast between the two dots
● Ana Duarte                about 1.04 to 1
● Samir Cole
```

In grayscale the dots are the same. Someone who does not distinguish these hues has no other cue in the row. Nothing on the screen explains what the colors mean to a new member of staff either.

This is easy to lose. Compared with the reference, the build is perfect. Compared with the task, it fails some of the people doing it. Report it to whoever owns the design, and say that the implementation is faithful.

> The state column relies on hue alone. The build reproduces the approved design. I suggest adding the word beside the dot, which fits at the current width. This needs a design decision.

Had the approved design shown the words and the build omitted them, the same picture would be an implementation defect. Compare with the reference *and* with the purpose, then keep the two answers apart.

## Twelve approved changes

Over a season, a photo organizer receives twelve small changes. A filter moves into the toolbar. A tip appears above the grid. Each thumbnail gains a badge. Every change was reviewed beside the previous version and looked slight.

```text
Spring                         Autumn
┌──────────────────────┐       ┌──────────────────────┐
│ Trips                │       │ Trips  ▾  ⌕  ☰  ⚙  ＋ │
│ ▓▓▓▓▓  ▓▓▓▓▓  ▓▓▓▓▓  │       │ Try our new albums ✕ │
│ ▓▓▓▓▓  ▓▓▓▓▓  ▓▓▓▓▓  │       │ All · Shared · Raw   │
│                      │       │ ▓▓▓●  ▓▓▓●  ▓▓▓●     │
│ ▓▓▓▓▓  ▓▓▓▓▓  ▓▓▓▓▓  │       │ ▓▓▓●  ▓▓▓●  ▓▓▓●     │
└──────────────────────┘       └──────────────────────┘
```

No single review could have caught the loss, because each compared one step. Place the last accepted whole beside the current one. The photographs have given up height to three rows of controls and corners to badges.

The finding belongs to the accumulated result. Identify which additions the work needs and what each one costs the photographs. Rejecting the twelfth change because the first eleven were expensive would be unfair to its author, unless it crosses a limit you can name.

More controls can be correct. If people now sort thousands of raw files here, the toolbar may earn its room. Establish what the product is for today.

## Two reviewers and one severity

Two people review the same checkout. One calls the faint total critical. The other calls it minor and reports a misleading icon the first never mentioned.

That is ordinary. In [a 2014 study](https://ideas.repec.org/a/taf/tbitxx/v33y2014i2p144-162.html), nineteen experienced usability professionals analyzed recorded sessions. Those who watched the moderated ones each reported, on average, 33% of the problems the group found. Of the problems several people reported there, 24% were critical to one and minor to another. Those were usability problems in recordings and not visual findings in screenshots. The caution still applies to a confident list.

Do not settle it by averaging the two labels. Ask each for the consequence they imagined.

```text
Critical     People could approve the wrong amount.
Minor        The amount is repeated, larger, on the next page.
```

One new fact does the work. Check whether the next page really repeats the total before money moves. If it does, the problem is smaller than it looked. If the page appears after payment, it is as serious as the first reviewer feared.

Agreement is also limited evidence. Two reviewers who read the same author's explanation can share its blind spot. When a decision matters, let the second person look before seeing the first list.

## A comment nobody could use

> The sidebar feels heavy. Can we make it pop less?

The reviewer noticed something real. The author could respond by changing the color, the width, the type or the icons, and has no way to know when it is fixed.

Research on design feedback often asks for comments that are [specific, actionable and justified](https://d.ucsd.edu/srk/papers/2018/CritiqueKit-CHI2018.pdf). Recover each part from the render.

> The sidebar is darker than the document and its icons are the most saturated marks in the window. In the first glance I read the navigation before the letter being edited. The brief puts writing first. Reduce the sidebar's pull until the page leads. Its grouping works well and should stay.

Now several corrections could succeed and one test can judge them. The comment also protects the grouping, which a restless author might otherwise redesign.

Being specific can go too far. “Use #EDF1F3 at 184 px” hides the reason and turns the author into a pair of hands. Give exact values when an approved design binds them. Otherwise give the relationship.

## A clean review

A contributor replaces an icon in a toolbar. The new drawing matches its neighbors in weight at actual size, remains recognizable in both appearances and keeps the same target.

> Accepted. Checked at 1× and 2×, light and dark, beside its six neighbors. High-contrast mode was not available here.

The reviewer also notices an unrelated old dialog with uneven margins. Mention it separately if it is useful. Holding the change until the dialog improves would change the scope of the work.

An empty list of findings can feel like a review that did not happen. The statement of what was examined is the evidence that it did. If you could not have recognized a wrong icon, because you never saw the toolbar at actual size, the empty list means nothing.
