---
name: information-architecture
description: Organize capabilities, settings and information so people can discover, reach and revisit them through navigation, contextual actions, search and history.
---

# Information Architecture

Begin with what someone knows when they start looking for a capability, object or piece of information. Identify relationships they can recognize and distinctions they need to preserve.

Give information and actions a predictable home. Offer additional routes where people encounter a legitimate need for the same capability. Preserve its identity and scope across those routes.

## Develop the structure from recognizable work

Try an ordinary intention in the person's own terms. “Where did my file go?” could mean locating a particular download, finding an active transfer or changing where future files are saved. A single destination called “Storage” may conceal all three. Start with a concrete file, a time and the next action. Identify the object someone would recognize and what belongs with it.

Lay out a few real tasks beside the proposed destinations. Look for an intention with no recognizable home, two competing homes or a category that mixes unrelated decisions. Use existing conventions and evidence from the product's audience. A storage administrator may know exactly which volume they need. See [specialist vocabulary](references/examples.md#specialist-vocabulary).

```text
Implementation areas           Possible homes in a file utility
Identity                       General → Computer name
Persistence                    Receiving → Download location
Authorization                  Connections → Blocked computers
Delivery log                   History → Recent deliveries
```

These are candidate routes to particular capabilities. A module can serve several destinations. Internal telemetry may need no visible destination at all.

Compare a clearly named preference in an unexpected category with an unfamiliar term in an expected category. Try changing one at a time in [the location study](references/specimens.md#name-or-location). If someone reaches the right page but cannot tell what a control does, inspect the language before rebuilding the navigation.

## Decide what earns a destination

Start with the reasons someone would come back. In Porter a sender chooses a file and recipient, checks progress and later looks for a receipt. A person managing requests may need to change one computer’s permission or the folder for future files.

```text
Transfers    Active work, incoming requests and recent deliveries
Devices      Office → Send files or change request permissions
Settings     Receiving → Download location
             Requests → Permissions by computer
```

The operation earns a home in Transfers because people can return after closing its window. Sending to Office is available on Office itself. The same permission remains reachable through Settings even when Office stops appearing in requests. Changing the folder affects later work, so it need not interrupt every send.

Walk an occasional sender through a smaller alternative. Start at Send files, choose a recipient there, revisit work in Activity and keep preferences in Settings. If people seldom manage computers independently, a permanent Devices destination may add a choice without helping them. Check that they can still change a permission.

Where should an invitation live? If someone creates and immediately shares it, a command on the selected file may suffice. If people return days later to inspect access and revoke invitations, try a persistent Invitations destination. Verify those operations exist. Compare [a calendar invitation](references/examples.md#a-calendar-invitation) for a different organizing decision.

## Make the apparent scope true

A switch labeled “Allow incoming connections” inside Office's details suggests a decision about Office. If it changes access for the entire computer, someone trying to disconnect one peer could interrupt others.

```text
Office
Require approval when Office connects to Studio      On

Studio is refusing all incoming connections.
Change incoming settings for Studio →
```

Keep a computer-specific policy with the computer. Give the global rule a recognizable home and a route from the restriction. Name the receiving computer when the perspective could change. A temporary session grant belongs with the activity it affects. A system restriction may need a route out of the application. See [the scope comparison](references/specimens.md#where-the-rule-lives).

How often people edit a preference tells little about when they need to know its effect. Preserve the relevant current condition where someone decides. Determine when to disclose further detail from the workflow.

## Offer routes without multiplying decisions

Someone receiving a request from Office may need to block Office immediately. Someone reviewing saved computers can encounter the same need in device details. Later, someone who no longer sees requests needs a way to find and unblock Office.

Expose the relevant operation in those contexts when supported. Establish one authoritative decision about the same target. Follow a change from one entry point to the other. If “Block requests” and “End session” have different effects, preserve that distinction even when they share a menu.

Start again without the original prompt, notification or selection. Where can someone inspect, change or reverse the decision now? A list containing only allowed computers cannot be the sole route to restoring a blocked one. Try [the shared preference exercise](references/specimens.md#change-it-and-return) and [two plausible categories](references/examples.md#two-plausible-categories).

## Give each step a purpose

```text
Settings → Advanced → Behavior
Settings → Connections → Incoming connections → Approved computers
```

Which route would someone follow to review who can connect? The longer route progressively identifies the relationship, direction and target. The shorter one requires guesses. Conversely, a stack of Preferences, Application, General and Behavior before a single startup setting may contribute nothing useful.

Inspect competing choices at each level, what confirms arrival and the cost of a wrong turn. Avoid universal limits on depth or menu size. Keep learned positions predictable when the work rewards repetition. Compare [what belongs in Advanced](references/examples.md#what-belongs-in-advanced) with [a moving command](references/examples.md#a-moving-command).

## Support what someone remembers

A person looking for “the archive I sent to Office last week” might know direction, recipient and date without remembering a filename. Preserve those distinctions in visible records. Six entries may need only chronological order. A longer history may justify search or independent filters. Check how a person discovers active restrictions and gets back to the full collection.

Search can serve a practiced user directly while browsing helps someone recognize unfamiliar options. Support meaningful aliases when the vocabulary people bring differs from a stable product term. See [six records or six thousand](references/examples.md#six-records-or-six-thousand), [search aliases](references/examples.md#search-aliases) and [the history exercise](references/specimens.md#find-a-transfer-again).

## Design a way back

Closing a progress window can leave an operation running. Where can someone inspect it, pause it or return after an interruption? A transient notification can disappear. Give ongoing work a durable route when the product still owes someone visibility or control. See [a disappearing surface](references/examples.md#a-disappearing-surface).

Distinguish returning to the previous activity from going up to a parent destination. Going back from settings opened by a request may need to restore that request. A direct link may have no previous in-app destination. Closing a view, canceling an operation and disconnecting a session can have independent meanings.

Preserve useful context such as a search and the item being inspected. Reconsider retained restrictions when someone starts a different task. Respect changes in availability and authorization. Compare [a contextual return](references/examples.md#a-contextual-return), [a direct link](references/examples.md#a-direct-link) and [a filter that outlives its task](references/examples.md#a-filter-that-outlives-its-task).

## Test from the starting point

Describe the goal without naming the destination. Ask where someone would look and what they expect behind the next choice. A category exercise can reveal expected associations. Trying a text-only tree tests labels and paths. A first click tests the apparent starting point. Follow the actual operation through completion and return before claiming success.

A plausible route on paper cannot establish observed discovery. When the current organization supports the intended work and a wrong turn is easy to recover from, keep it. A new category, shortcut or search mechanism needs a real retrieval problem to solve.
