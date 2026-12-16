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

Python and Pillow are for these exercises only. The [structural check](../CONTRIBUTING.md#check-the-change) requires neither Docker nor a model.
