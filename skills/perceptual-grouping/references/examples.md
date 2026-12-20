# Perceptual Grouping · supplementary examples

These constructed examples examine how visible relationships affect interpretation. Establish the behavior of the actual product before adopting a particular arrangement.

Choose the example that helps resolve the decision being examined.

- [An action that appears to belong to the wrong object](#an-action-that-appears-to-belong-to-the-wrong-object)
- [A description between two settings](#a-description-between-two-settings)
- [Status, selection and available actions](#status-selection-and-available-actions)
- [A container for every component](#a-container-for-every-component)
- [Independent decisions that need boundaries](#independent-decisions-that-need-boundaries)
- [A control connected to the wrong value](#a-control-connected-to-the-wrong-value)
- [An active tab and its content](#an-active-tab-and-its-content)
- [When two useful organizations compete](#when-two-useful-organizations-compete)
- [A relationship that changes during an operation](#a-relationship-that-changes-during-an-operation)

## An action that appears to belong to the wrong object

An account management page contains two sections and a Save button.

```text
Profile

Display name
[ Morgan                          ]

Email address
[ morgan@example.com              ]


Notifications

☑ Email notifications
☑ Product announcements

                         [ Save ]
```

The implementation saves changes from both sections.

The button follows the notification controls closely. The larger separation above Notifications and its position beneath those controls may suggest that it applies only to the second section.

Consider the consequence. Someone changes their display name, looks for a Save action associated with Profile and leaves without saving because they cannot recognize the applicable command.

That is a plausible risk. Establishing that people experienced it would require additional evidence.

A distinct action region can communicate the broader scope.

```text
Profile

Display name
[ Morgan                          ]

Email address
[ morgan@example.com              ]


Notifications

☑ Email notifications
☑ Product announcements


───────────────────────────────────

              Cancel    Save changes
```

The placement, separation and wording now support the same interpretation.

If the two sections save independently, preserve the local controls or communicate their independent application through another appropriate arrangement.

If all changes take effect immediately, introducing a shared Save button would create a misleading commitment.

Establish the scope of the operation before changing the visual association.

## A description between two settings

A preferences screen contains these settings.

```text
Allow incoming connections                 [ On ]


Only approved computers can connect.

Require confirmation                       [ On ]
```

The description explains the conditions governing incoming connections.

Its position offers a competing interpretation. It might introduce the confirmation setting or describe what requiring confirmation accomplishes.

Compare an arrangement that establishes its association through relative spacing.

```text
Allow incoming connections                 [ On ]
Only approved computers can connect.


Require confirmation                       [ On ]
```

Now examine a longer version.

```text
Allow incoming connections                 [ On ]
Only computers you have approved can
connect to this computer while the
application is running.


Require confirmation                       [ On ]
```

The increase in text height changes the relationship between the control, its label and the next setting.

A switch centered against the entire group may become visually distant from its controlling label. Aligning the switch with the label can help preserve the connection.

A platform that presents the entire setting as a single interactive row may provide sufficient association through a common surface and centered accessory.

If the description applies to both settings, place it where it can be understood as shared information.

Changing the gap without establishing the scope of the description can make the wrong interpretation more convincing.

## Status, selection and available actions

A transfer manager represents several concepts using identically styled pills.

```text
Report.pdf

[ Sending ]    [ Direct ]    [ Pause ]    [ Details ]
```

Sending describes the transfer's state. Direct describes the connection. Pause and Details are commands.

The shared appearance may suggest that the four elements have equivalent behavior.

Consider using different presentation roles.

```text
Report.pdf                            Pause    Details

Sending · Direct connection
```

The information remains associated with the file. The commands retain a predictable position.

Now consider another application where selecting Direct reveals connection information, and selecting Sending opens the transfer's activity history.

Making those elements appear entirely passive could conceal useful interactions.

Consider how those capabilities can be discovered. A recognizable disclosure treatment, an appropriate contextual action or another established interaction may preserve both the information and the available operation.

A similar problem occurs when selected items, focus indicators, availability and connection states all use the same accent background.

Determine which states can coexist. Preserve their independent meanings through appropriate combinations of placement, shape, text, boundaries and other cues.

The important distinction is what the repeated appearance leads someone to expect.

## A container for every component

A settings screen is composed from a page, sections, groups and reusable rows.

Every component supplies a background, border and internal padding.

```text
┌──────────────────────────────────────────┐
│ Preferences                              │
│ ┌──────────────────────────────────────┐ │
│ │ Appearance                           │ │
│ │ ┌──────────────────────────────────┐ │ │
│ │ │ Theme                  System ▼  │ │ │
│ │ └──────────────────────────────────┘ │ │
│ │ ┌──────────────────────────────────┐ │ │
│ │ │ Text size              Medium ▼  │ │ │
│ │ └──────────────────────────────────┘ │ │
│ └──────────────────────────────────────┘ │
└──────────────────────────────────────────┘
```

A contributor observes that the page feels crowded and proposes increasing the space between the cards.

First examine what the visible boundaries communicate.

The page already establishes the overall surface. The section heading identifies related settings. The repeated positions of the labels and controls associate each value with its setting.

Each additional row boundary suggests another independently organized region.

Compare an arrangement that preserves the section boundary and removes the individual row containers.

```text
Preferences


Appearance

┌──────────────────────────────────────────┐
│ Theme                         System  ▼  │
│ ──────────────────────────────────────── │
│ Text size                     Medium  ▼  │
└──────────────────────────────────────────┘
```

An open arrangement may also be appropriate.

```text
Preferences


Appearance

Theme                           System  ▼
Text size                       Medium  ▼
```

Preserve the visible relationship, interaction targets, keyboard focus treatment and platform conventions when examining these alternatives.

If each row is an independently selectable object containing related actions or expandable information, its boundary may establish a useful unit.

If a reusable component introduces an unnecessary boundary whenever it is used, examine whether the component should own that decision.

The implementation hierarchy can remain useful without a visible enclosure at every level.

## Independent decisions that need boundaries

A person receives several requests for access to a shared collection.

```text
Alex’s laptop
4 files · 182 MB

                    Decline    Allow

Office computer
2 files · 64 MB

                    Decline    Allow
```

Each pair of commands applies to one request.

Suppose filenames can wrap, requests arrive independently and some requests display additional permission information.

A compact arrangement that depends entirely on regular row heights may become difficult to interpret as the content changes.

Consider establishing an explicit region for each decision.

```text
┌─────────────────────────────────────────┐
│ Alex’s laptop                           │
│ 4 files · 182 MB                        │
│                                         │
│                     Decline    Allow    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Office computer                         │
│ 2 files · 64 MB                         │
│                                         │
│                     Decline    Allow    │
└─────────────────────────────────────────┘
```

The enclosure communicates which information someone should consider before choosing an action.

Compare a compact list when requests share a predictable structure and someone needs to examine many of them.

```text
Device               Request          Decision

Alex’s laptop        4 files       Decline  Allow
Office computer      2 files       Decline  Allow
Workstation          8 files       Decline  Allow
```

A clear row association can support efficient comparison without requiring a separate card for every request.

Consider the cost of acting on the wrong object. A surface that establishes an important relationship may justify the additional space.

Check whether the relationship survives a new request arriving, a request being withdrawn or another row changing height while someone is making a decision.

The correct visual grouping does not independently establish that the implementation invokes the correct request.

## A control connected to the wrong value

A sharing dialog contains an invitation link and a Copy action.

```text
Invitation link

┌──────────────────────────────────┬───────────┐
│ https://example.com/abc123       │ Copy      │
└──────────────────────────────────┴───────────┘
```

The command copies a complete invitation message.

```text
Join my shared collection.

Open https://example.com/abc123
and enter the code 481203.
```

The connected control implies a closer relationship with the visible URL than with the complete message.

A person intending to paste only the URL may unexpectedly disclose the accompanying information.

If the operation is meant to copy the URL, align its behavior with the apparent relationship.

If the complete invitation is the intended result, consider presenting the relevant information as a unit.

```text
Invitation

Link
https://example.com/abc123

Code
481203

[ Copy invitation ]
```

Another application may support both operations.

```text
Invitation link

┌──────────────────────────────────┬───────────┐
│ https://example.com/abc123       │ Copy link │
└──────────────────────────────────┴───────────┘

Code
481203

[ Copy invitation ]
```

Introduce the additional command only when there is a reason to support both outcomes and the underlying product permits the distinction.

Preserve the applicable disclosure and authorization requirements.

Visible connection can establish an expectation about what information an action uses. Verify that expectation against the actual result.

## An active tab and its content

A workbench displays three destinations.

```text
┌────────┐ ┌──────────────┐ ┌──────────┐
│ Home   │ │ Office PC    │ │ Terminal │
└────────┘ └──────────────┘ └──────────┘

┌─────────────────────────────────────────┐
│                                         │
│             Office PC                   │
│                                         │
└─────────────────────────────────────────┘
```

The selected tab has a different text color. A separate border encloses the working surface.

Suppose the intended visual direction is a continuous workspace in which the current destination appears connected to its content.

Compare a treatment that extends the selected surface into the workspace.

```text
           ┌──────────────┐
   Home    │ Office PC    │   Terminal
───────────┘              └────────────────

              Office PC

───────────────────────────────────────────
```

Shared surface color, alignment and the treatment of the intervening edge can establish the association together.

Inspect the result when keyboard focus moves to another tab without activating it. The selected destination must remain distinguishable from the destination being considered.

An established platform tab control may already express the relationship adequately through another treatment. Replacing it solely to reproduce a particular border arrangement could introduce unnecessary implementation and accessibility responsibilities.

A detached toolbar controlling several destinations may also deserve its own surface. Connecting it exclusively to the selected destination could misrepresent its scope.

Establish what each region belongs to before deciding which edges should continue across it.

## When two useful organizations compete

A comparison screen presents two subscription options.

```text
Personal                         Team

10 projects                      100 projects

Email support                    Priority support

[ Choose ]                       [ Choose ]
```

Rows align equivalent properties. Columns associate each value and command with an option.

Both organizations are useful. Someone can compare project limits horizontally and inspect the complete contents of a plan vertically.

Suppose the design places all project limits inside one strongly colored horizontal region, both support descriptions inside another and both buttons inside a third.

```text
Personal                         Team

┌─────────────────────────────────────────┐
│ 10 projects                100 projects │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Email support          Priority support │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ [ Choose ]                   [ Choose ] │
└─────────────────────────────────────────┘
```

The shared regions strengthen horizontal comparison while potentially weakening the association between each command and its option.

Compare a composition that establishes the two plans as independent regions while preserving aligned rows.

```text
┌──────────────────┐   ┌──────────────────┐
│ Personal         │   │ Team             │
│                  │   │                  │
│ 10 projects      │   │ 100 projects     │
│ Email support    │   │ Priority support │
│                  │   │                  │
│ Choose Personal  │   │ Choose Team      │
└──────────────────┘   └──────────────────┘
```

The appropriate choice depends on what the person needs to do.

A detailed comparison of twenty properties may benefit from a table with strong horizontal tracking. A short decision between two offers may benefit from preserving each offer as a unit.

Examine the relationship that should be strongest and which secondary relationships must remain available.

When comparing the effect of enclosure alone, keep the labels and alignment unchanged. Changing the button wording at the same time produces a broader design alternative but leaves the contribution of the boundary uncertain.

## A relationship that changes during an operation

A transfer manager displays three requests.

```text
Alex’s laptop                          Allow
Office computer                        Allow  ←
Workstation                            Allow
```

The person moves toward the action associated with Office computer.

Another request arrives.

```text
New computer                           Allow
Alex’s laptop                          Allow  ←
Office computer                        Allow
Workstation                            Allow
```

Each arrangement is individually coherent. The relationship between the person's intended target and the position of the command has changed during the interaction.

A visual transition can help someone follow an item to its new location. It may also move a consequential action away from the position the person was approaching.

Consider whether the product can preserve the existing order during interaction, append new entries, provide an indication of new requests or otherwise protect the intended target.

If chronological order is important, examine how to preserve it together with safe interaction.

Check the relationship when a row disappears, an adjacent description expands or an operation completes unexpectedly. Verify that the application applies an action to the correct object.

Preserve meaningful associations when motion is unavailable or reduced.

A screenshot of the resulting list cannot establish that the transition preserved the person's intended target.
