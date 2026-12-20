# Typography · comparisons

## Same size different fit

![The same label at 14 CSS pixels wraps in Verdana and fits in Georgia and Times New Roman. Approximate x-height matching makes it wrap in all three.](../assets/faces.png)

The [specimen](../assets/faces.html) reserves 165 CSS pixels between dashed edges. In the reviewed Chromium capture on macOS, single-line advances for “Ask before receiving files” measured about 176.45, 153.95 and 145.00 CSS pixels in A. B estimates similar lowercase heights from local metrics using 13.3, 15.1 and 16.2 CSS pixels. Widths then measured about 167.63, 166.04 and 167.78. Check actual resolved faces before reproducing. No fonts are bundled.

## Reading width and rhythm

![The paragraph wraps to five lines in the narrow column and two in both wider columns. The final wider block has tighter leading.](../assets/measure.png)

[Compare A with B](../assets/measure.html) for width alone, then B with C for line height alone. The content and 18 px Georgia request stay fixed. Widths and line heights are illustrative. Line count alone cannot establish ease of reading.

## Roles in context

![A gives remote access special emphasis. B treats the two settings as peers. C foregrounds a pending remote access decision.](../assets/roles.png)

[Role comparison](../assets/roles.html). In A and B the two permissions are peers. Which would you infer has higher priority? C changes the task. Remote access is awaiting a decision and file access describes the current scope. The consequence earns emphasis even though it sits below a heading. This excerpt studies text roles only.

![Folio treats chapter, title, attribution and prose much alike.](../assets/folio-flat.png)

![A distinct reading face, larger title and opening initial give the same essay an editorial direction.](../assets/folio-reading.png)

![The essay retains its width but tighter leading changes its rhythm and wrapping beside the initial.](../assets/folio-tight.png)

Compare the title's relationship to the opening paragraph. In the tight version, the initial occupies more lines. A correction to the paragraph spacing alone cannot address every effect. These are possible treatments of original fictional copy.

![An italic title and indented paragraphs establish a quieter chapter opening without an enlarged initial.](../assets/folio-plain.png)

Compare the two spacious treatments at the same 608 px measure and body size. An enlarged initial and separated paragraphs mark a prominent opening. The italic title and first-line indents keep an uninterrupted rhythm for someone continuing through chapters. Both retain a distinct voice. Decide which experience the reader should have.

![Signalroom aligns measurements in compact columns alongside persistent service names and trends.](../assets/signal-balanced.png)

Find the API's 95th percentile latency and compare it with Search. Aligned numerical values support a different task from reading the essay. Neither product requires a single face for all its roles.

## Stable figures and changing length

![Georgia's changing digit widths shift Pause. Menlo stabilizes equal-length times. A reserved column keeps the action still when hours appear.](../assets/timer.png)

[Timer source](../assets/timer.html). Compare the position of Pause across rows within each panel. Changing the entire typeface in B demonstrates one solution. An existing typeface with tabular figures may give equivalent stability without that change. The final panel reserves eight character cells. Verify the longest credible localized value independently.

## From a setting to a page

![Porter’s receiving preferences use bold labels and full-size explanations. Available disk space appears in smaller type.](../assets/porter-rhythm.png)

Start with “Make an exception for Office.” Find the consequence, then find the next section. This desktop study uses Arial in CSS pixels.

| Role | Size / line height | Reason |
| --- | --- | --- |
| Setting label | 14 / 20 bold | Pick out repeated decisions on a common edge. |
| Explanation | 14 / 20 regular | Read the condition even when it wraps. |
| Disk space | 13 / 20 regular | Keep a supporting quantity near the folder. Promote it if space is running out. |
| Section | 16 / 22 bold | Mark a change of topic between rows. |
| Page | 24 / 30 bold | Orient someone arriving from navigation. |

Try the section at label size with its existing separation. If the grouping still reads clearly, the smaller set may suffice. Keep the 14 px explanation when tightening density here. First investigate what else is consuming room. Recheck with the user's preferred scale.

## Inspect the studies

Use widths of 804 CSS pixels for faces, 758 for measure, 1172 for roles and 920 for the timer. The measure labels describe maximum widths. A narrow window can shrink the columns. Inspect at the captured width before comparing. Open the static HTML at 100% zoom and inspect the full page. The fixed renders preserve the original comparison when local fonts or available space differ. Board headings and frames explain the alternatives and are separate from the product.
