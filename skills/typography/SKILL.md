---
name: typography
description: Choose and inspect type when recognition, reading rhythm, numerical comparison, text hierarchy or font substitution changes how an interface works or feels.
---

# Typography

Begin with what someone must do with the text. Reading an explanation, locating a command, comparing values, recognizing a status and reproducing an identifier place different demands on typography.

Establish which information should be prominent, which should be easy to scan and which must remain comfortable to read. Examine the actual typeface, language, rendering environment and available space.

Use typography to establish meaningful relationships and contribute to the product's visual character. Preserve useful existing conventions. Introduce distinctions when they help someone perceive a difference that matters.

## Choose a face for the reading task

Inspect the characters people actually encounter. A large display specimen can hide the way a face behaves in a compact menu. Check the smallest meaningful style with normal and emphasized text. Look at openings in letters, internal spaces, punctuation, ambiguous characters, accents and numerals. Examine whether adjacent weights are visibly distinguishable and whether heavier strokes close important openings.

```text
I   l   1   |
O   0   Q
rn  m
```

Recognition in ordinary prose benefits from the surrounding word. A short pairing code may offer little context. If exact transcription matters, consider a face with more distinguishable forms and a supported copy mechanism. Changing the alphabet of the code affects existing commitments and requires its own justification. See [a six-character invitation](references/examples.md#a-six-character-invitation).

Use existing system styles where they provide appropriate scale, language support and behavior under user preferences. A reading product, specialized tool or established identity can justify a different face. Check that the selected styles are actually available, legally usable and rendered as intended. A request for a weight does not establish that the font supplies it. Examine synthetic weights and any optical size adjustment already supplied before adding compensation.

## Reason about what actually fits

The nominal size establishes a scale for the design of the typeface. It does not specify the height of every visible letter. X-height describes the body of many lowercase Latin letters. Cap height describes the uppercase reference. Ascenders, descenders and marks extend beyond other shapes. Advance widths determine the space that text occupies along the line. Distinguish those widths from the visible drawing.

For example, one desktop measurement of “Ask before receiving files” at 14 points gave an advance of about 156 points in Helvetica Neue and 176 in Verdana. A 165-point budget that worked with the first face fails with the second. Changing a font alone can force another line, a taller row and a new relationship with its switch.

Inspect the actual string, including the selected language and effective fallback. A font adjustment that approximately matches lowercase height can still change wrapping. See [the measured face comparison](references/visual-comparisons.md#same-size-different-fit). Do not carry measurements between points, CSS pixels or native scaling systems as though they were interchangeable.

## Establish roles without multiplying styles

Separate what someone is looking for from what explains it. In a preferences list someone may scan for a label. In an instrument the changing value may deserve priority. A heading, a setting label and a supporting fact need recognizable relationships. Some can share a size when weight, placement and grouping already distinguish them.

```text
Allow unattended access                     On

Approved computers can connect without
someone accepting each request.
```

The explanation carries a consequence the person needs to understand before choosing. A secondary role does not justify making it hard to read. Keep enough prominence and contrast for that decision. If the description merely repeats the label, reconsider the language before shrinking it.

Compare [levels of emphasis](references/visual-comparisons.md#roles-in-context) in practical use. A deliberately expressive title can introduce an essay. The same treatment repeated above each setting can obscure the difference between sections and individual decisions. See [a reading face in an instrument](references/examples.md#a-reading-face-in-an-instrument).

## Build a first set of styles

Set an ordinary passage or control in the product's actual environment. Choose a size and line height that make the most frequent reading task comfortable at the intended distance. Set the nearest related roles beside it. Try a change of weight or position before introducing another size. Test the smallest role with the hardest thing someone needs to read in it.

In [Porter’s receiving preferences](references/visual-comparisons.md#from-a-setting-to-a-page), a 14 px label on a 20 px line leaves room for the neighboring switch. The explanation stays at 14 because it changes the decision. Bold labels distinguish the scan path. A 16 px section heading separates groups without competing with the 24 px page title. Test those relationships with more than one row and a wrapped explanation.

In the Folio reader the essay itself earns a 19 px face on a roughly 30 px line. Compact navigation can stay distinct without setting the scale for the essay. Transfer the reasoning to the next product. Recheck the numbers against its faces, platform styles, content and preferences.

## Set the line and the block together

Measure is the width available to a line of text. Examine the return from one line to the next, word spacing, breaks within meaningful phrases and the grouping of paragraphs. A long measure can make the next line difficult to locate. A very short one can disrupt the rhythm of a sentence. Let sustained reading, short instructions, lists, source code and technical identifiers have different constraints.

Line height affects the space inside a block and the apparent gap to its neighbors. Compare the same paragraph at different measures while holding type and leading steady, then vary leading at the same measure. See [reading width and rhythm](references/visual-comparisons.md#reading-width-and-rhythm). A guideline for continuous prose is a starting point for that task. It cannot settle the layout of a terminal or a toolbar.

Inspect the natural spacing supplied by the face. Kerning adjusts particular combinations. Tracking affects a run. Wider spacing may distinguish individual characters while making familiar words harder to recognize. Avoid inserting literal spaces to simulate tracking. Copying, searching, shaping and pronunciation can all change. See [a deliberately spaced heading](references/examples.md#a-deliberately-spaced-heading).

## Keep changing information stable

```text
11:11     Pause
08:58     Pause
1:00:00   Pause
```

Proportional figures can move the action even when the digit count is unchanged. Use tabular figures if the face provides them and stable comparison matters. A suitable monospaced treatment is another option. Check the actual outputs. Neither choice reserves the extra column when hours appear.

Examine decimal precision, separators, units and direction of alignment. Preserve the relevant distinguishing information when values change. See [the timer](references/visual-comparisons.md#stable-figures-and-changing-length), [a column of mixed units](references/examples.md#a-column-of-mixed-units) and [a moving tab](references/examples.md#a-moving-tab).

## Check the range of content

A primary face can render the interface language while device names, quotations and paths use fallback fonts. Inspect representative combinations, line breaks and baseline clearance. Latin metrics provide little evidence about how joined forms, stacked marks or punctuation in another script will render. Preserve language-aware shaping, segmentation and direction. See [a clipped fallback](references/examples.md#a-clipped-fallback).

Check the person's enlarged text setting and any relevant spacing overrides. Observe whether important values remain distinguishable and controls remain reachable. A fixed-height component can fail even after its type scales correctly. Adapt the surrounding arrangement before reducing a person's preferred size to protect a specimen.

## Evaluate the result

Compare typical, dense and consequential content at the intended viewing size. Look for actual character recognition, sustained reading, stable comparison or clear transcription according to the task. Use independent evidence for claims about reading speed, preference and comprehension. A measured width can establish a fit failure without establishing which face people prefer.

Preserve a treatment when it already serves the reading task and visual intention. If the remaining problem is ambiguous wording, inappropriate priority or a container consuming too much space, investigate that responsibility before adding another text style.
