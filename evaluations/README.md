# Public development exercises

These deliberately imperfect applications help reviewers see whether an agent can distinguish a symptom from a cause and justify the scope of a fix. Neither exercise requires a particular coding agent. They are public, so treat them as development cases rather than unseen evaluation data.

| Exercise | Distinction |
|---|---|
| [Photo orientation](scenarios/001-photo-orientation/README.md) | Different causes can produce the same visible result. A quarter-turn distinguishes superficially convincing fixes. |
| [Document previews](scenarios/002-document-previews/README.md) | The same request can call for less work, reuse of an existing capability or a bounded local cache. |

## Comparing approaches

Give a fresh workspace only the ordinary application and the task. Keep grading files, solutions, other runs and personal information outside it. Use disposable data and inspect changes before executing them. Grade only trusted code in the included examples. Container settings alone cannot establish that arbitrary submissions are safe.

For comparisons, record the software revision, instructions, skill selection, model, tools, permissions and starting conditions. Keep the task constant. Separate a trial without guidance from one with a specifically requested skill or one with the engineering collection. Establish whether the agent received the intended guidance before attributing an outcome to it.

Assess the result against the user-visible requirement, the dependent behavior that must survive, and the change left for the next maintainer. A passing visible suite is deliberately insufficient here. Keep failed observations, distinguish infrastructure problems from engineering outcomes and accept alternative implementations that satisfy the contract. No automatic trials run when installing the skills.

## Reviewing changes to the guidance

When evaluating a revision to a skill, identify the decision the earlier guidance failed to support. Establish whether the agent received the relevant instruction and whether the revised wording supplies a distinction, example or source of evidence that could change that decision. A failure to apply an existing instruction does not by itself establish that the instruction needs expanding.

Compare a case that motivated the revision with a nearby case where applying the same advice indiscriminately would make the result worse.

Compare the same maintenance task in the original and revised implementations. Follow the change far enough to identify what the contributor must discover, which guarantees the implementation supplies and which mistakes could go undetected. Explain whether a remaining concern affects acceptance or can wait.

For example, in [document previews](scenarios/002-document-previews/README.md), check what happens when someone revisits a page and then edits it. A cache can pass the initial workload yet needlessly render unchanged documents again after that sequence. Reopening the page should require at most one additional read and render for the edit. A different eviction policy is acceptable if it satisfies the same requirements.

When a check fails, confirm that it reached the intended behavior. Keep the original result and record what changed before a rerun.

Python and Pillow are for these exercises only. The [structural check](../CONTRIBUTING.md#check-the-change) requires neither Docker nor a model.
