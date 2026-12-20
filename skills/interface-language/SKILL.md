---
name: interface-language
description: Choose or review interface terms, labels, descriptions, commands and messages so people can predict effects, understand state and act without unnecessary explanation.
---

# Interface Language

Establish what someone needs to understand, decide or do here. Recover the actual capability, its scope and its consequences before choosing the words that describe it.

Consider what the person already knows from their activity and the surrounding interface. Use language someone familiar with the task can recognize without knowing how the software represents it. Give each heading, label, description and instruction a reason to exist. An available place for text creates no obligation to fill it.

## Start with the operation

Follow a representative action from the person's intention to the result they receive. Check the product's established behavior and vocabulary. Notice who acts, which object changes, in which direction, for how long and under whose authority when those distinctions affect the decision.

“Sync clipboard” could promise an ongoing relationship in both directions. Suppose the application transfers text once on request. In a local window controlling another computer, try “Send clipboard text to Office” and “Get clipboard text from Office”. If the recipient is already unmistakable, the shorter “Send clipboard text” may suffice. A control on the remote surface can reverse the meaning of “here”. Name both ends when the perspective is uncertain.

Keep a familiar term where its promise holds. A saved computer may still need permission. See [saved and trusted](references/examples.md#saved-and-trusted) and [three ways to end a relationship](references/examples.md#three-ways-to-end-a-relationship).

## Decide what the page needs to say

Begin with the choice and a plausible answer. Read the result in place, then imagine returning after the field has been filled. A placeholder disappears. A visible label can still identify the answer. A heading can confirm the destination on arrival from a search result even if the same words appear in navigation.

```text
Device name
[ Studio Mac                      ]
Other people will see this name when you share files.
```

“Set your device name” adds little here. The audience for the name may change what someone enters. Verify who actually sees it. If only this person uses the name locally, that explanation would mislead.

Remove a sentence and identify the useful fact that disappears. Check the remaining labels, current values and available actions. “Save to Downloads” may already establish the destination. A replacement rule that can destroy a file deserves attention before commitment. A tooltip alone is a poor home for a condition someone needs to make that decision.

When every row has a sentence, inspect [the component contract](references/examples.md#the-compulsory-description). When every row is terse, check for missing consequences in [Porter’s preferences](references/specimens.md#what-survives-deletion). If “Manage notification preferences” is followed by one ambiguous switch, consider whether the product already offers separate choices for incoming requests and completed transfers. Surface real distinctions. Do not invent capabilities to improve the prose.

## Give a heading a job

A page titled “Devices” opens with “Manage your devices and configure access preferences.” A second heading says “Your devices” and introduces the same list. Try the page without both introductions and the second heading.

```text
Devices                              Add device
Office                                Connected
Studio Mac                            Available
Travel Laptop                           Offline
```

Keep the title if it confirms where someone arrived. If this list contains only computers allowed to send files without approval, that fact may change who belongs on it. Name the group “Computers that can send without asking” or explain the shared rule once above the list. If the rule varies by computer, put its actual value beside each one.

When a sentence has to explain the basic choice, try improving the label or the choices themselves. Preserve the consequences someone still needs to know.

## Name the next meaningful result

Consider a file invitation. Which step does the command perform?

```text
Create invitation    Produces an invitation for the selected files
Copy invitation      Puts the existing invitation on the clipboard
Send request         Asks another person to decide
Start transfer       Begins moving the selected files
```

Check what becomes available to whom at each step. If creating a link immediately makes a file available to anyone holding it, explain that before creation. If opening it only requests approval, promising immediate download would be wrong. Where several effects occur together, name the consequential one and make the others apparent.

“Next” can work well when the person is moving through a known sequence and can review before committing. Compare [four invitation treatments](references/specimens.md#predict-the-next-step) and [a step that commits](references/examples.md#a-step-that-commits).

Follow the subject through the command, confirmation and return. A message saying “Removed” may leave someone unsure which appointment changed or whether others were notified. See [a calendar invitation](references/examples.md#a-calendar-invitation).

Location contributes to meaning. A global switch inside Office's details suggests a device-specific effect. If a clearer label still contradicts its surroundings, reconsider the destination. Compare [wording and placement](references/specimens.md#words-and-location) and [the scope of access](references/specimens.md#whose-permission).

## Say what is known

Distinguish a preference from a request, an effective permission and an observed result. “Waiting for approval” may follow a submitted request. “Connected” requires evidence of a connection. See [an enabled preference with no effect](references/examples.md#an-enabled-preference-with-no-effect).

A sender loses the connection after uploading the last bytes but before receiving confirmation. Both “Delivered” and “Transfer failed” exceed the evidence.

```text
Couldn't confirm delivery
The connection ended before Office confirmed receipt.
```

State what someone can safely do next when that is known. Offer Resume only if recoverable work exists. Check whether retrying can duplicate delivery. When the evidence is insufficient, preserve the uncertainty and avoid guessing at a cause.

A successfully loaded empty history can say “No transfers yet”. A filtered history can say “No transfers match these filters” and offer to clear them. A failed request can say “Couldn't load transfer history”. Offering a first transfer after a failed lookup could prompt someone to repeat completed work. Preserve existing records when an update fails and identify their freshness where it matters.

## Write for the encounter

Use the product's voice and the vocabulary people bring to the task. A playful introduction might suit a creative tool. Repeated interruptions and consequential failures call for restraint. Avoid assuming how someone feels. Compare [first use and return](references/examples.md#first-use-and-return) and [a recurring failure](references/examples.md#a-recurring-failure).

Read commands alongside their results, outside their original visual context and in relevant languages. Keep a stable name for the same concept while allowing grammar to vary. Preserve complete messages, quantities and meaningful parameters for translation. Check [three meanings of Open](references/examples.md#three-meanings-of-open) and [repeated commands](references/examples.md#repeated-commands).

## Check the prediction

Ask what someone expects to happen before activation. Compare the prediction with the actual outcome, including the affected object and any persistent effect. A walkthrough can expose a contradiction. Claims about what people understood need evidence from people. See [fewer clicks](references/examples.md#fewer-clicks).

When the words already support an accurate decision, keep them. If understanding still requires an elaborate explanation, examine the choice, its placement and its behavior before adding another paragraph.
