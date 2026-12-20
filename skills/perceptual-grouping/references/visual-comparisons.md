# Visual comparisons for perceptual grouping

Use these comparisons to examine how an arrangement communicates relationships. Each specimen isolates a particular question or illustrates a condition under which a different arrangement may be appropriate.

Inspect the relevant visual example when the distinction would help the current decision. Consider the visible relationship before reading the accompanying interpretation. Open an image at full size if the reading surface scales it down.

The dimensions, colors and typography belong to these examples. They do not establish universal values for other interfaces.

Where two examples differ in several respects, treat them as alternative compositions. Use a more controlled comparison before attributing the result to one particular property.

The first six sets isolate cues. They sometimes preserve awkward positions so you can see which difference matters. The last two show how to compose a complete interface after that diagnosis. Captions and descriptions reveal the lesson. Use separate, unfamiliar examples without those clues for an independent assessment.

The illustrations communicate design hypotheses. They cannot establish how a person actually interpreted the interface or which operation an implementation performed.

- [Relative spacing in a form](#relative-spacing-in-a-form)
- [Common region and competing proximity](#common-region-and-competing-proximity)
- [Status and available actions](#status-and-available-actions)
- [When boundaries help and when they compete](#when-boundaries-help-and-when-they-compete)
- [Continuity between a tab and its content](#continuity-between-a-tab-and-its-content)
- [An action that moves during interaction](#an-action-that-moves-during-interaction)
- [Receiving preferences](#receiving-preferences)
- [Transfer manager](#transfer-manager)
- [Receiving preferences](#receiving-preferences)
- [Transfer manager](#transfer-manager)

## Relative spacing in a form

Which field does the middle label describe? Compare the space on both sides of that label.

![Three forms with the same labels and values. Equal gaps in A become short label-to-field gaps in B. In C the later labels sit nearer the preceding field.](../assets/form-relative-spacing.svg)

All three allocate 60 units between three 20-unit label boxes and three 38-unit fields. The labels share a baseline offset of 15 units. The first label and last field remain in place. The visible edges of letters depend on the font available to the renderer.

| Arrangement | Label to its field | Field to next label | Five gaps |
|---|---:|---:|---|
| A | 12 | 12 | 12 + 12 + 12 + 12 + 12 |
| B | 6 | 21 | 6 + 21 + 6 + 21 + 6 |
| C | 16 | 6 | 16 + 6 + 16 + 6 + 16 |

B puts more of the available space between independent decisions. C gives a competing cue. Familiar wording, field contents and the convention of labels above inputs may still carry the intended relationship in A or C. Equal gaps can work well in a table whose headers and columns already establish ownership.

Now introduce a separate change. Add a description below the folder field.

```text
Download folder
[ Downloads                        ]
Files you receive will be saved here.

Language
[ English                        ▼ ]
```

If it wraps, keep the description with the folder group and inspect the new gap before Language. See [a description between two settings](examples.md#a-description-between-two-settings).

## Common region and competing proximity

Which dots appear to belong together? Decide whether the same organization remains convincing when the surroundings change.

![A and B have four dots at the same relative positions. B encloses the outer pairs even though the middle two dots are closest. In C the enclosed pairs are also closest.](../assets/competing-proximity.svg)

In A and B the distances between neighboring centers are 87, 58 and 87 units. Only B supplies enclosures. From B to C the outlines stay fixed and the centers move. In C the intervals are 43, 102 and 43. A perceived boundary can counteract a closer neighbor. The outcome of this demonstration supplies no universal ranking of grouping cues.

Now decide which computer the left command acts on.

![Two computers and two Disconnect buttons. In A the device outlines end before the buttons. In B each outline extends around its corresponding command.](../assets/device-action-ownership.svg)

Both versions keep the names, statuses, symbols and buttons at the same relative positions. The first arrangement retains a plausible association through horizontal position. The second supplies additional evidence through enclosure. Whether the additional boundary is worthwhile depends on the surrounding composition, the reliability of the existing association and the consequence of selecting the wrong computer.

The buttons face inward to hold their positions constant near the middle. In a finished design each card could place its action along the same edge. A list with predictable row alignment may already do this adequately. A single command operating on both computers would need a different association. See [action scope](examples.md#an-action-that-appears-to-belong-to-the-wrong-object).

## Status and available actions

Which elements invite activation? Which appear to report facts?

![Sending, Direct, Pause and Details share pill styling in A. Only Pause and Details keep it in B. In C all four choices filter the list. Sending is selected and Waiting has keyboard focus.](../assets/status-and-actions.svg)

A and B retain the words, text anchors, order and command treatments. B changes the fill, outline and typography of the two facts together. This tests a treatment as a whole. It cannot isolate the effect of font weight alone.

The plain labels in B inherit positions from the pills in A. A finished row can regroup them around the file and destination, as in the [transfer manager](#transfer-manager). If commands and filters share a visual style within one product, check what distinguishes their behavior.

C changes the task. Repeated appearance helps identify equivalent filtering actions. The filled filter remains selected while a second filter has the focus outline. If Direct actually opens connection details, removing every sign of interaction could hide that capability. See [status, selection and available actions](examples.md#status-selection-and-available-actions).

## When boundaries help and when they compete

Which distinctions in Appearance need an outline?

![The same three settings appear in separate outlined rows, one shared region with dividers, and an open list. The heading and all label and value positions remain fixed.](../assets/settings-containment.svg)

A emphasizes individual rows. B emphasizes membership in Appearance while retaining separators. C relies on the heading and recurring alignment. A compact, already clear open list may need no change. Native grouped settings may make B familiar. For independently selectable objects, A may help. Examine [where repeated containers originate](examples.md#a-container-for-every-component).

The open arrangement retains the original row positions to isolate the effect of containment. A finished interface using open rows might benefit from a different rhythm or density. Evaluate that adjustment separately.

Now consider the cost of associating Allow with the wrong request.

![The same two incoming requests and their Decline and Allow controls. B adds only the outline around each decision.](../assets/approval-boundaries.svg)

The outlines in B enclose each device, file summary and pair of actions. They can protect a relationship that a gap alone leaves uncertain. A and B are directly comparable within this figure. The settings and approvals figures serve different tasks. A comparison between those tasks cannot establish that boundaries are generally helpful or harmful. See [independent decisions](examples.md#independent-decisions-that-need-boundaries).

## Continuity between a tab and its content

Which tab owns the displayed content? Which tab would Enter activate if the tab list has keyboard focus?

![Office PC is selected in all views. B joins it to the content through an opening in the edge. C adds a focus outline to Terminal while Office PC still owns the content.](../assets/tab-continuity.svg)

A uses stronger text and color. B retains both and changes the surface relationship. C adds only a focus indicator. Office PC still owns the content. With manual activation, Enter on the focused Terminal tab would activate Terminal. Could the strong focus outline be mistaken for selection? Inspect how the text treatment and joined surface work together. In a tab system that activates on focus, the active surface would follow that different behavior. Preserve familiar native selection cues when they already express the relationship. See [an active tab and its content](examples.md#an-active-tab-and-its-content).

## An action that moves during interaction

Start in A. Keep the pointer still. A new request arrives. B and C are alternative outcomes from A.

![The pointer is over Allow for Office computer in A. In B a new first row puts Alex’s laptop under the pointer. In C a reserved area offers to show the request and Office computer stays in place.](../assets/changing-targets.svg)

A and B each have coherent rows. Inserting a new request at the top changes the apparent target during the operation. C uses reserved space so the new notice does not itself push the list down. It costs space and defers the new request. For a time-limited request or a workflow organized around the newest arrival, delaying visibility can be costly. Consider appending the arrival or showing a separate actionable notice while preserving the original targets.

Check the actual activation separately. Introduce the change while approaching a target and again between press and release. Observe which request receives the decision. Repeat with relevant keyboard or assistive input. Still frames cannot establish event routing, motion quality or what someone experienced. See [a changing relationship](examples.md#a-relationship-that-changes-during-an-operation).

## Receiving preferences

The next two comparisons use the same fictional desktop utility. These are static HTML and CSS studies of complete views. Each PNG opens independently at its captured size. The controls illustrate relationships only. They do not execute commands.

A person wants to receive files from saved devices, choose where they go and keep control of individual approvals. Changes in this example take effect immediately. Which setting does the sentence about approval explain? Which value does Choose change?

**A · A boundary around each setting**

![Receiving preferences with the switch in its own outlined row. The approval sentence sits outside it close to Requests. Choose sits between a folder and the next setting.](../assets/application/receiving-a.png)

The switch and its label form a strong pair. The outline ends before the explanation, which sits nearer the next heading. The gap below Received files is larger than the one above it. Even if each row looks plausible alone, a heading can drift toward the previous decision.

**B · Group according to scope**

![The same settings and words. Approval information now sits beneath the switch label. The folder and Choose share one tinted surface and the completion preference is separate.](../assets/application/receiving-b.png)

A and B use the same words, choices, navigation, type styles and window width. B moves the supporting sentence into the switch group and puts the separator after it. The two request settings share predictable edges. A common region connects the path and its action. The completion preference remains outside. Several properties changed together. Use [the form study](#relative-spacing-in-a-form) to examine relative distance independently.

If the sentence instead described only requests from an approved list, visually attaching it to the global switch would strengthen the wrong interpretation. Establish the rule before adjusting the gap.

**C · Longer content at a narrower width**

![The explanation wraps beneath its label. A long destination path and Choose remain together. An unavailable-folder warning appears below that group, before the completion preference.](../assets/application/receiving-c.png)

The narrower window also changes the content and folder state. Check which control can resolve the warning and whether the description still belongs to the switch. Try the same width without the warning to distinguish the effects of width and additional content. If the warning looks like a condition on notifications, compare placing it inside the destination region before changing the entire page.

## Transfer manager

A person is reviewing two incoming requests while monitoring other work. Which files would each Allow command accept? What can the person do with the interrupted transfer? Which information merely describes the other transfers?

**A · Competing associations**

![The two sets of approval controls sit below and far to the right of their request information. Transfer statuses and commands use the same green pills.](../assets/application/transfers-a.png)

The approval buttons form a strong column. Their proximity to each other competes with the connection to each file. The green treatment makes the passive Interrupted status resemble the Resume command. The labels and symbols still supply useful evidence. Check whether a particular correction is warranted.

**B · Independent decisions and comparable activity**

![Two request groups contain their devices, files and decisions. Active rows put status beside the peer, keep actions at the trailing edge and show a 68 percent meter for Photos.zip.](../assets/application/transfers-b.png)

Each request has its own boundary and the decisions sit beside the relevant information. View files belongs to the four-file request. Ordinary activity retains more compact rows. Pause, Resume and Open occupy a predictable action column. A shared column supports scanning while each row establishes a target. Send files belongs to the window.

This is an applied alternative to [the pill comparison](#status-and-available-actions). Wording is unchanged from A, but position, density, treatment and containment changed. Avoid attributing the result solely to the outlines.

**A second credible arrangement**

![The same requests in aligned rows separated by a divider. All device, file, status and action information remains visible.](../assets/application/transfers-list.png)

At this width the shared alignment and separator may establish the association adequately. Compare the room gained for the active list with any additional effort required to identify the right request. Retain the simpler arrangement when its associations hold in ordinary use.

**C · A new arrival at the same narrow width**

![Two requests in a narrower view with a wrapping filename. The commands sit inside each request below its information.](../assets/application/transfers-before.png)

![A third request from Phone appears below Office computer. The existing approval actions stay in place while the active transfers move down.](../assets/application/transfers-c.png)

First find Office computer and its Allow button. Then find Pause. Appending the new request protects the first two approval targets, but moves the active list. At natural size, measure 642 pixels from the left and 554 down from the top of each 720-pixel capture. That point is inside Pause before arrival and inside Allow for Phone afterwards. Someone approaching Pause may encounter a different command. Inspect the neighboring groups after a local improvement. If stationary targets matter throughout, compare [deferring insertion](#an-action-that-moves-during-interaction) or presenting the request separately.

These are two snapshots of a possible update. Test actual input routing, timing, scrolling and focus separately before claiming the implementation protects the intended target.

### Inspect the source of the comparisons

Open [receiving.html](../assets/application/receiving.html) or [transfers.html](../assets/application/transfers.html) locally with [study.css](../assets/application/study.css) alongside it. The browser uses its own text layout and local fonts. No build, scripts, external fonts or network access are required. The comparisons use full-page captures, so the taller examples may require scrolling in a real window.

| View | Fragment appended to the local file URL | Captured width in CSS pixels |
|---|---|---:|
| Initial and regrouped | `#a` or `#b` | 960 |
| Receiving with long text and warning | `#c` | 720 |
| Transfer list with dividers | `#list` | 960 |
| Transfers before and after arrival | `#before` or `#c` | 720 |

Resize either source while holding the fragment fixed to examine wrapping separately. These specimens concern desktop layouts. Use separate tasks and unfamiliar content for independent evaluation.

## Perceptual vocabulary

| Concept | Relationship to examine |
|---|---|
| Proximity | Which elements appear associated because of their relative distances? |
| Similarity | Which elements appear to have related meaning or behavior because of their appearance? |
| Common region | Which contents appear to form a unit because they share an enclosure or surface? |
| Connectedness | Which elements appear to belong together through a visible connection? |
| Good continuation | Which edges, paths and recurring positions encourage someone to follow information? |
| Common fate | Which elements appear related because they move together? |
| Synchrony | Which changes appear related because they occur together? |
| Figure and ground | Which region appears to be the subject of attention, and which provides its surroundings? |
| Closure | Which structures remain recognizable despite incomplete boundaries? |
| Symmetry | Which elements appear related or organized through a balanced arrangement? |
| Prägnanz | How does the complete arrangement support a coherent and recognizable organization? |

These concepts describe tendencies and relationships. Their interaction depends on the complete display, the content, the task and the observer's experience.

Several organizations may be perceptible simultaneously. Determine which ones support the intended activity and which ones create misleading expectations.
