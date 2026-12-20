---
name: interface-composition
description: Arrange the major regions of a window, page, panel or workbench when navigation, controls and content compete for room or the whole interface feels fragmented.
---

# Interface Composition

Establish what the person is working on and what must remain in view for that work. Decide which regions should expand, which should be available on demand and which should feel like parts of one continuous environment.

A layout can be orderly at the component level and still give most of the window to the wrong activity. Examine the complete composition before refining individual controls.

## Identify what needs a place

Start from representative content and actual operations. A list of features alone does not establish a need for a corresponding set of panels. Notice where the person begins, what they must keep in sight, what they manipulate repeatedly and what result they need to inspect.

Consider a small utility that converts a picture. The person already has an image, chooses a format, starts conversion and needs the output. The original, proposed output and conversion action may constitute almost the entire interface. A dashboard of recent counts, destination statistics and shortcuts would consume space without an established responsibility.

Now consider an operator processing hundreds of images overnight. A persistent queue, the number requiring attention and a route to failed items may become the work itself. Identify which circumstance changed before carrying the composition from one product to the other. See [a dashboard that earns its space](references/examples.md#a-dashboard-that-earns-its-space).

## Develop a composition from the work

Place a real example of the material, its essential controls and the result of acting on it in a plausible working area. Establish the main edges people can follow. Decide what stays in place across activities and what belongs to a single selection. Try using type, contrast and space to make those relationships clear before enclosing each part.

For a file utility, begin with a file and recipient. Place the next outgoing selection beside the current transfer if both need to be visible. Try ordinary filenames and an unfinished selection. Can someone tell which destination will receive which file? If deliveries need constant reconciliation, start instead with the delivery record and keep preparation alongside it. See [two ways to organize the work](references/visual-comparisons.md#start-with-a-file-and-recipient).

When uncertain, compare arrangements that change what someone can see or do together. An inspector beside the document, a temporary inspector and controls directly on the object impose different demands. Develop the visual treatment with the structure. If a boundary needs repeated explanation, reconsider what the arrangement implies.

## Allocate space by the work it supports

Identify which information must be compared simultaneously. Give that relationship enough room to survive realistic text lengths, data, interaction and scale. Consider the smallest useful size of a region, what it gains with additional room and when further expansion stops helping.

```text
Writing                         Comparing versions
┌─────────────────┬────────┐    ┌────────────┬────────────┐
│                 │        │    │            │            │
│ Document        │ Notes  │    │ Previous   │ Current    │
│                 │        │    │            │            │
└─────────────────┴────────┘    └────────────┴────────────┘
```

Equal panes may force a narrow writing area beside a handful of notes. An unobtrusive inspector or a collapsible region could suffice. When comparing two versions at the same scale, equal panes help people relate corresponding material. A marked-up single version may work better where reading both side by side would require constant horizontal scrolling.

When a region grows, account for the room it gained. Try the displaced work with demanding but ordinary content. A wider preview that hides the distinguishing end of a source name may make it harder to select the right frame.

Avoid treating any particular fraction of the window as inherently balanced. Compare the room remaining for actual work after navigation, toolbars, margins, status areas and operating system chrome participate. A canvas can be wide but shallow enough that usable image size is constrained by height. Measure the fit of the material itself. See [allocation and comparison](references/visual-comparisons.md#divide-the-space).

## Establish relationships between regions

Decide which surfaces persist across destinations, which belong to the current selection and which interrupt it. A titlebar and tab strip may frame a stable workbench. A sidebar might belong to just one destination. Making it permanent can imply that the same navigation applies to every tab.

Consider selecting a remote session. The active tab, local session controls and remote picture need an intelligible relationship. A continuous active surface can connect them. A visible boundary between local controls and the remote computer can simultaneously protect input ownership. Joining every edge could erase an important distinction.

A temporary inspector can remain visibly attached to the object it describes. A detached inspector that follows the current selection needs evidence of its target. When separate panes move or resize independently, their handles and boundaries can communicate useful behavior. See [an inspector that changes owners](references/examples.md#an-inspector-that-changes-owners) and [the workbench comparison](references/visual-comparisons.md#review-a-frame).

Treat containment as a choice about relationships. Avoid giving every implementation region its own raised surface simply because it has independent code. A continuous editor can still have multiple owners. A dashboard of independently movable tools may need stronger separation.

## Use space to establish proportion and character

Consider the outline of the whole composition. Look for an intended path between regions, stable edges and areas where the eye can rest. An asymmetric arrangement can balance a small, strongly contrasted region against a large quiet surface. Centering every item independently can destroy a useful shared edge.

Negative space can distinguish decisions, protect a reading measure, welcome a first-time visitor or frame creative material. It can also make two related values hard to associate or push recovery below the viewport. Examine the resulting task before filling or removing it.

In a reading application a wide window may leave generous margins around a bounded column. Long prose rarely needs to absorb every extra pixel. In a visual editor the same margins could force a smaller preview and extra zooming. Compare [a wide page with short settings](references/examples.md#a-wide-page-with-short-settings) with [a reading surface](references/visual-comparisons.md#leave-room-around-prose).

Preserve deliberate visual character. A highly composed opening view need not remain the organizing structure once someone has work in progress.

## Consider the surrounding application

A component preview may omit the system titlebar, an open keyboard, a persistent notice or a second window. Inspect the region where the work is actually done. If local toolbars, remote chrome and a browser frame stack above the content, reducing a single button's padding is unlikely to recover the lost working area.

Keep consequential controls reachable. Removing a panel creates a new obligation if it contained the only way to leave a mode or return to an interrupted operation. Preserve the means of reaching deferred information and the state someone expects on return. See [a full-screen exit](references/examples.md#a-full-screen-exit).

Compare frequent and exceptional states when they would change the design. A permanently reserved area may prevent a toolbar from jumping during an update. It could also leave a large empty region in every ordinary session. Identify what needs a stable location and what can enter the flow without displacing an intended target.

## Judge the result at the right scale

Inspect the broad relationships, then inspect the actual working dimensions. Compare the same task and content across alternatives before crediting one effect. A change to both pane widths and containment can establish a credible alternative without identifying which change helped.

When implementing an approved reference, preserve its intended proportions and relationships. Identify any adaptation required by the environment and check what it changes. When given inspiration, recover the quality that matters without importing unrelated regions. See [a tabbed reference for one task](references/examples.md#a-tabbed-reference-for-one-task).

If the regions already serve the work, investigate local emphasis, type metrics, spacing or wording before rearranging them. A different composition that merely suits another preference is insufficient reason to replace an appropriate one.
