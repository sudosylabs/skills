---
name: feedback-and-progress
description: Design acknowledgment, status, progress, optimistic updates, motion and transitions when work takes time, replies arrive out of order or the outcome remains uncertain.
---

# Feedback and Progress

Establish what the software knows at each point and what someone needs to understand to continue. Acknowledge actions promptly. Claim an outcome only when the software has established it.

A person's latest intention, the value currently displayed and the effective result can differ. Preserve those distinctions whenever treating them as equivalent could lead to a consequential mistake.

## Identify what would count as success

Follow the operation to the object or recipient that matters. At each boundary, ask what evidence exists and what someone can safely do next.

```text
Send request      → Waiting for Office
Office approves   → Sending
100 MB uploaded   → Waiting for verification
Receipt received  → Delivered
```

These stages describe one product. Some operations finish with a local change. Others continue after the original window closes. Expose a stage when it changes the person's expectations, next decision or ability to recover. Combine equivalent stages. A progress dialog for a local favorite can create unnecessary interruption.

Distinguish a press response, acceptance into a queue and success. Keep the affected object identifiable. A confirmation of an earlier request can be accurate about that request while misleading about the current one. See [a background export](references/examples.md#a-background-export).

## Define the measurement

Name what the numerator counts, what the denominator covers and what work follows. An upload can reach 100% while the recipient is verifying content. Label the completed stage and communicate what remains. If the denominator is unknown, indicate ongoing work and useful observations without manufacturing a percentage or an expected finish time.

A 100 MB transfer sends 60 MB, reconnects and repeats 20 MB already received. The network has carried 80 MB. Only 60 MB of distinct content is present. Another 40 MB can finish the data with 120 MB of traffic. Clamping a sum to 100 conceals the underlying measurement error.

Determine whether samples describe increments, cumulative totals, ranges or replacements. Match them to the correct operation and attempt. A reconnect can start a new stream without starting a new transfer. If the software only knows the current attempt, label it accordingly. See [the receiver exercise](references/specimens.md#follow-the-recipient) and [a changing denominator](references/examples.md#a-changing-denominator).

When progress is interrupted, retain useful established facts. An absent stream proves little about what the recipient saved. A missing confirmation can justify “Couldn't confirm delivery”. Inspect the supported reconciliation or recovery path before offering another attempt.

## Respond without misleading

Keep usable material visible during a background refresh where that remains appropriate. Identify stale information when it could change a decision. If authority has been revoked, avoid presenting a previously permitted action as available. Check what happens when the view is dismissed and reopened. See [a refresh over existing work](references/examples.md#a-refresh-over-existing-work).

Choose response timing according to the activity. Direct manipulation needs a close relationship between movement and visible change. A longer export may need persistent status and a way to leave. A spinner, skeleton or toast can help or distract depending on what it replaces. Try a fast result, a meaningful wait and a stalled operation. Avoid adding a minimum wait merely to finish a visual effect.

## Let someone change their mind

Someone saves “Office laptop”, continues typing “Office laptop — Paris” and receives the first acknowledgment. Preserve the newer draft. Identify what was saved. Showing “Saved” beside the newer text can be wrong even if the earlier save succeeded.

A person turns access On, then Off. The reply to Off arrives first. Ignoring the earlier reply may keep the display stable while an older write takes effect last. Examine the enforcing authority independently. Try [both orders](references/specimens.md#separate-writes-from-replies).

Optimistic feedback can suit a reversible, low-cost favorite. For an access restriction, distinguish the requested protection from the effective one until confirmed. Consider preventing overlapping submissions for a short operation, serializing changes or reconciling against a versioned authority according to the actual guarantees. A new counter in a client cannot independently order writes made elsewhere. See [a conflicting preference](references/examples.md#a-conflicting-preference).

## Resolve disagreement

A later note update must not overwrite an unfinished position field. Compare the current input, committed value, outstanding request and any independently changed attributes before refreshing a view. Preserve even incomplete answers long enough to finish or abandon them deliberately.

When the enforced rule disagrees with a recent confirmation, inspect the authority again where supported. Tell the person what is effective, what they requested and whether they can still apply it. A disabled command based only on the last intention can prevent the very correction someone needs. Check the effect of the correction independently. See [reconciling the permission](references/specimens.md#reconcile-and-correct).

An outcome lookup can find a receipt, establish that a specific offer closed without producing a file or leave the answer unknown. A temporarily missing record alone cannot prove absence. Compare [three outcomes](references/specimens.md#check-before-starting-again) before presenting a fresh attempt as safe.

## Give movement a job

Use motion to explain where something came from, what it belongs to or how a change relates to earlier work. Keep meaningful state independent of animation callbacks. Decide separately when a change is committed, when input is available and what remains visible during the transition.

Open an inspector, reverse it midway and choose another object. Does the panel follow the intended selection? Can hidden commands still receive input? Repeat with movement reduced. Preserve the result and an understandable connection through position, wording or another cue. See [the live inspector](references/specimens.md#reverse-a-transition) and [motion and transitions](references/motion-and-transitions.md).

## Check the effect

Compare what someone can reasonably infer with what the application and affected system actually did. Observe pending, settled and uncertain states separately. When the current response makes the next safe action apparent and preserves the intended experience, stop. A more elaborate indicator cannot resolve missing evidence about the outcome.
