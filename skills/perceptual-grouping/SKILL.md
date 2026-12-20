---
name: perceptual-grouping
description: Arrange or review interface elements when spacing, alignment, similarity, boundaries or movement could communicate the wrong relationship between information, controls, actions and their targets.
---

# Perceptual Grouping

Establish what people should perceive as belonging together, what should remain distinct and which relationships they need to understand to use the interface.

An arrangement can communicate relationships before someone reads a label or interacts with a control. Examine what the visible presentation suggests about meaning, ownership, scope and behavior.

Start with the relationship the person needs to recognize. Use perceptual principles to understand how the arrangement supports or contradicts it.

A relationship can be visually clear and semantically wrong. Establish that the grouping the interface communicates is one the product should actually have. When the underlying organization is misleading, strengthening its visual presentation can make the misunderstanding more convincing.

## Establish the intended relationships

Identify the objects, information, decisions and actions that participate in the task. Determine which information describes an object, which controls modify it and which actions affect a larger group.

Consider what someone already knows when encountering the interface. A relationship established by a previous selection, a visible heading or a familiar platform convention may require little additional explanation.

The implementation's component structure can provide useful evidence of intended ownership. Examine whether that ownership is apparent in the rendered interface.

A group of elements implemented independently can form a meaningful perceptual unit. A component containing several elements can represent several independent decisions.

Examine the relationship at the scale of the individual element, its immediate group and the surrounding composition. A local arrangement can appear clear in isolation while competing with neighboring groups in the complete interface. After changing an association, inspect what became closer, more distant, connected or apparently independent elsewhere.

Consider a person managing two connected computers.

```text
┌ Alex’s laptop ─────┐   ┌ Office computer ──┐
│ Connected          │   │ Connected         │
└────────────────────┘   └───────────────────┘

           [ Disconnect ] [ Disconnect ]
```

Each command disconnects one computer. The buttons share the same appearance, sit close together and occupy a region outside both computer boundaries. Their strongest apparent relationship may be with one another.

Placing each command within its computer's region can establish the intended association.

```text
┌ Alex’s laptop ─────┐   ┌ Office computer ──┐
│ Connected          │   │ Connected         │
│                    │   │                   │
│ [ Disconnect ]     │   │ [ Disconnect ]    │
└────────────────────┘   └───────────────────┘
```

A list with predictable row alignment may communicate the same relationship more economically.

```text
Alex’s laptop         Connected       Disconnect
Office computer       Connected       Disconnect
```

A command that disconnects every computer belongs to a different scope. Position and name it so that its relationship with the complete collection is apparent.

An action's position makes a claim about what it controls.

See [an action that appears to belong to the wrong object](references/examples.md#an-action-that-appears-to-belong-to-the-wrong-object). Compare [common region and competing proximity](references/visual-comparisons.md#common-region-and-competing-proximity).

## Use relative distance to communicate association

Elements that are close together tend to appear related. Examine the distances within a group relative to those separating it from neighboring groups.

Consider a form with repeated labels and inputs.

```text
Device name

[ Office computer                         ]

Download destination

[ Downloads                               ]

Language

[ English                               ▼ ]
```

If every gap is equal, the space alone provides little evidence about which label belongs to which field.

```text
Device name
[ Office computer                         ]


Download destination
[ Downloads                               ]


Language
[ English                               ▼ ]
```

The smaller internal gaps associate each label with its field. The larger gaps distinguish independent settings.

Established conventions, typography or visible boundaries may already supply some of this information. A compact form can preserve clear associations without large areas of empty space.

Inspect both sides of each gap. Increasing the separation between two elements can accidentally associate one of them more strongly with a neighboring element.

Examine the visible distances, including space contributed by text metrics, control insets and surrounding containers. Identical layout values can produce different apparent relationships.

Choose spacing in the context of the composition. Avoid deriving a universal ratio from one successful example.

See [a description between two settings](references/examples.md#a-description-between-two-settings) and the visual comparison [relative spacing in a form](references/visual-comparisons.md#relative-spacing-in-a-form).

## Use similarity to establish meaningful expectations

Repeated shapes, colors, typography, positions and interaction treatments can help people recognize elements that serve related purposes.

Establish which similarities should imply equivalent meaning, behavior or membership.

Consider these elements.

```text
[ Connected ]    [ Nearby ]    [ Trusted ]    [ Filter ]
```

Suppose the first three describe conditions and the fourth opens a filtering control. Their identical treatment can suggest that every element is interactive or that every element describes state.

Distinguish information from available actions through appropriate differences in their presentation, placement, wording or behavior.

If every element is an interactive filter, the repeated treatment may be useful. Preserve recognizable differences between available and selected filters where those differences matter.

Related elements can share a visual language while retaining meaningful distinctions. Repeated controls should remain recognizable when they appear in different contexts. Independent states should remain distinguishable when they occur together.

See [status, selection and available actions](references/examples.md#status-selection-and-available-actions). Compare [status and available actions](references/visual-comparisons.md#status-and-available-actions).

## Examine the role of boundaries

A shared background, outline, surface or enclosing shape can establish a group even when other elements are physically closer.

Treat a visible boundary as a claim about the relationship between its contents. Establish what the boundary helps someone recognize, compare, select or operate.

Consider whether spacing, alignment, typography or an existing surface already communicates the relationship. Additional containment can introduce unnecessary visual competition or suggest independence between elements that belong to one continuous activity.

Preserve boundaries when they clarify consequential distinctions.

For example, two pending requests from different people may each contain a description and controls for accepting or declining. Enclosing each request can help establish which decision affects which person.

An ordinary list of completed transfers may already communicate its organization through repeated rows and aligned values. Giving every row another elevated container could make comparison more difficult.

Examine the organization of the content before strengthening its visual grouping. A convincing boundary around unrelated elements can make their relationship more misleading.

See [a container for every component](references/examples.md#a-container-for-every-component) and [independent decisions that need boundaries](references/examples.md#independent-decisions-that-need-boundaries). Compare [when boundaries help and when they compete](references/visual-comparisons.md#when-boundaries-help-and-when-they-compete).

## Use alignment and connection to support relationships

Elements positioned along a shared edge, baseline, column or continuous path can appear related. Use recurring positions where they help people follow information, compare values or recognize corresponding controls.

Examine whether an alignment suggests a relationship the behavior does not support.

A value and its associated action may benefit from a visible connection.

```text
Invitation

┌─────────────────────────────────────┬────────┐
│ https://example.com/invitation      │ Copy   │
└─────────────────────────────────────┴────────┘
```

Here the connected treatment associates Copy with the displayed invitation.

If the command copies the complete invitation message, including instructions and additional information, the visual connection to the URL alone may establish an incomplete expectation.

A continuous surface can also associate navigation with the content it controls. A visible separation can indicate that a tool, inspector or temporary surface has a different relationship with the surrounding work.

See [a control connected to the wrong value](references/examples.md#a-control-connected-to-the-wrong-value) and [an active tab and its content](references/examples.md#an-active-tab-and-its-content). Compare [continuity between a tab and its content](references/visual-comparisons.md#continuity-between-a-tab-and-its-content).

## Examine competing perceptual cues

Several cues can participate in the same arrangement. Proximity, similarity, alignment, common region and visible connection may reinforce one another or suggest different organizations.

Ask what other relationship a person could reasonably infer.

A column of identically styled buttons may support quick comparison across a table while their relationship with individual rows establishes their targets. Both relationships can be useful.

A shared outline surrounding two independent controls may suggest that they form a single operation. An intervening divider may separate a description from the setting it explains.

Identify which relationships need to be strongest for the current task. Preserve useful secondary relationships.

Consider the consequence of mistaking one relationship for another. Preserve particularly clear associations where a person could act on the wrong object, misunderstand the scope of a decision or attribute an outcome to the wrong operation. Retain the relationships needed for comparison, scanning and repeated use alongside those protections.

Avoid assuming that any particular perceptual cue will always override another. Examine the complete composition and compare a focused alternative when the competing explanations would lead to different corrections.

See [when two useful organizations compete](references/examples.md#when-two-useful-organizations-compete).

## Preserve relationships through change

Examine how associations survive realistic variations in content, available space, language, text size, selection and state.

A control that appears associated with its label in a short row may appear associated with another item when a description wraps. An action aligned with the correct object can become ambiguous when the object moves or disappears.

Related movement can help someone follow an object's identity through a transition. Unrelated elements that move together can suggest a shared cause or operation. Preserve the relevant relationship when movement is interrupted, reduced or unavailable.

Consider what someone perceives before, during and after a consequential interaction.

Where the interface is encountered through another representation, preserve the meaningful associations through its structure, names, values and available actions. Visual proximity alone cannot establish the target of an accessible command.

See [a relationship that changes during an operation](references/examples.md#a-relationship-that-changes-during-an-operation). Compare [an action that moves during interaction](references/visual-comparisons.md#an-action-that-moves-during-interaction).

## Evaluate the resulting arrangement

Inspect the rendered result when available. Identify which elements appear related without relying on knowledge of their implementation.

Consider whether someone can recognize:

- Which information describes which object.
- Which control changes which value.
- Which action affects an individual item or a collection.
- Which elements belong to the same decision.
- Which distinctions remain important when the content changes.

Use the questions relevant to the task. A straightforward association may need no additional investigation.

When the source of a difficulty is uncertain, compare arrangements that preserve the relevant content and behavior while varying the suspected cue. The accompanying [visual comparisons](references/visual-comparisons.md) illustrate how different arrangements can communicate different relationships.

Distinguish the relationship suggested by the design from demonstrated behavior or observed user interpretation.

When an association is already apparent, examine whether the remaining difficulty concerns the meaning of the information, the prominence of a choice, its actual behavior or the organization of the task. Avoid strengthening a visual relationship that does not explain the problem.

See how these decisions interact in [receiving preferences](references/visual-comparisons.md#receiving-preferences) and [a transfer manager](references/visual-comparisons.md#transfer-manager).

Preserve an existing arrangement when it already communicates the intended relationships adequately. Introducing another boundary, alignment or visual distinction requires a reason.
