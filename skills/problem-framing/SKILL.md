---
name: problem-framing
description: Clarify the intended outcome, settled choices and limits of a task when a suggested solution, ambiguity or growing scope threatens to displace the objective.
---

# Problem Framing

Establish what should become possible for whom and what observable result would be enough. For a clear request, proceed. Revisit the question if later work begins to serve a different goal.

## Understand the intended outcome

Identify who or what is affected, what they are trying to accomplish, what currently prevents or complicates it, and what observable difference would satisfy the request.

Consider the operation in its actual context. Examine relevant workflows, consumers, existing behavior and constraints. For new software, begin with the activities the intended users need to perform.

Distinguish the requested outcome from the proposed means of achieving it. Establish whether a named technology, implementation approach or design is an explicit requirement, a preference, an example or a suggested remedy.

Respect decisions the user has already made. Where an approach remains open, consider the underlying need independently of the first solution proposed.

When an explicitly requested approach conflicts with the stated objective or an established constraint, explain the conflict using concrete evidence. Distinguish what the requested approach can accomplish from what remains unresolved. Preserve the user's authority to decide between materially different outcomes.

Consider how the same technology can appear in three different requests.

> The dashboard takes forever to load. Maybe we should add Redis.

The reported problem is the delay. Redis is a suggested remedy. Investigate what contributes to the delay and whether caching would address it.

> Integrate the dashboard with our existing Redis infrastructure. All deployments now use Redis for shared caching.

Redis is an established constraint. Investigate how the integration should work within that constraint. Discovering another opportunity to improve performance does not remove the requested deliverable.

> We're considering Redis, but I want to understand the alternatives before committing to it.

The requested outcome is an evaluation. Implementing any of the alternatives would exceed the assignment.

The relevant distinction is which decisions the user has made and which they are asking you to make.

## Preserve the distinction between knowledge and assumptions

Separate what the user requested, what the evidence establishes, what you inferred and what you proposed. Preserve the degree of commitment attached to each statement. A plausible inference may justify investigation. A suggestion may warrant consideration. Neither establishes a requirement on its own.

For example, a sender reporting 100% transfer progress may establish that every byte has entered the outgoing stream. Whether the receiving application has successfully saved the file depends on additional guarantees. Establish what the available information represents before using it to communicate success.

Treat existing behavior as evidence of how the system works. Establish separately whether that behavior is intentional, relied upon, or the problem being reported.

## Ground the problem in realistic circumstances

Use concrete situations drawn from the request, supported workflows, existing consumers, documented guarantees and credible operating conditions.

Identify which characteristics of an [example or reference](references/examples.md#a-reference-is-evidence-about-intent) are relevant to the user's objective. Avoid silently adopting unrelated characteristics of the example as additional requirements.

Before simplifying, removing or automating an existing activity, understand the purpose it serves, including any information, judgment or control it gives to its participants.

Consider uncommon situations when they follow from supported operations or realistic conditions and have meaningful consequences. Distinguish [failures inherent in the requested operation](references/examples.md#a-credible-failure-and-a-possible-future-product) from additional capabilities that someone might eventually want.

## Resolve uncertainty proportionately

Determine which missing information would materially change the outcome, scope or consequences of the work.

Resolve factual questions through available evidence. Consult relevant implementations, documentation, history and established conventions. Investigate unfamiliar behavior when necessary.

Exercise judgment over routine, reversible implementation details.

When multiple interpretations remain plausible, find a realistic situation in which they produce different outcomes. Use that situation to investigate the intended behavior or explain the decision to the user.

Consider the following request.

> Export all selected documents.

A user selects three documents on the first page of a list, navigates to the second page and selects another two.

An example involving only one page would conceal an important distinction. Exporting the complete selection and exporting only the visible selection produce the same result in that example.

Examine whether selection persists across pages and how other bulk operations treat selected documents. An established product convention may resolve the question.

If the intended behavior remains unclear, ask a question that exposes the difference.

> If someone selects three documents on the first page and two on the second, should Export include all five or only the two currently visible?

Ask the user when a consequential choice remains unresolved and the available evidence cannot establish the intended behavior. Explain the practical difference between the alternatives in terms the user can evaluate.

Continue independent work where possible. Incorporate the answer into subsequent decisions and preserve previously settled requirements.

For example, a choice about exported filenames need not delay checking which records belong in the export. Defer the dependent decision without silently choosing a naming policy.

## Establish the boundaries of the work

Identify what must change, what must remain true, and what would demonstrate that the requested outcome has been achieved.

Include work necessary to satisfy the request and its existing obligations, even when individual implementation steps were not enumerated.

Keep adjacent improvements, speculative capabilities and unrelated problems outside the assignment. Surface relevant discoveries without silently expanding the work.

Establish whether the requested behavior is already present under the relevant circumstances. Distinguish a verified resolution from partial support, an unsuccessful reproduction attempt, or insufficient evidence.

When the existing system demonstrably satisfies the request, explain the evidence and avoid introducing changes solely to produce an implementation.

## Maintain the objective throughout the work

Treat plans as working representations of the assignment. Revise them when they conflict with the user's request or newly established facts.

Preserve the origin and certainty of consequential decisions when creating specifications, plans, summaries and handoffs. A proposed approach remains a proposal until it is adopted. Repeating an assumption across documents does not strengthen its evidence.

Before extending a proposed solution to accommodate newly discovered difficulties, return to the original objective. Reassess whether the solution remains appropriate, whether existing capabilities already satisfy part of the need, and whether the proposed work is still necessary.

Consider this example adapted from Jyn's account of an agent working with session history.

> I need to know which files an agent changed during a session.

The agent initially proposes carrying a detailed record of every modification throughout the session. The user points out that this information is only needed at the end and suggests retrieving it on demand.

The agent proposes extending an existing session-history tool with file filters, result limits and additional query parameters.

The user points out that the agent already has access to a programming environment capable of filtering and processing the returned information.

At this point, the agent begins designing a more elaborate API around that programming environment, introducing pagination, compatibility considerations and additional processing mechanisms.

The original objective has been lost.

Return to the question of what information the agent needs and what currently prevents it from obtaining that information. If the underlying change records are already accessible and practical to retrieve, the existing capabilities may suffice. If the records are inaccessible, exposing them may be the only missing capability.

The challenge to the proposed filtering mechanism was an opportunity to reconsider its necessity. Redesigning that mechanism without revisiting the original need perpetuates the same mistake.

Revising an explanation of the problem is part of engineering. Changing an established product decision requires the appropriate authority.

## Check the direction of the whole assignment

Suppose a team wants to make editing a document easier. Exploring how an optional editor extension starts is useful if the extension is needed. If the editor already supports the requested action, solving the extension's setup problems may do nothing for the person editing the document.

When the next step exists only because of a choice you made, compare continuing it with reaching the goal another way. Keep a required investigation open when the user explicitly asked for it. If an optional route proves impractical, pursue available work that still meets the objective.

## Communicate and proceed

Communicate the parts of your understanding that affect coordination, expose material uncertainty, or require a decision. Make consequential assumptions visible. Keep routine framing proportionate to the task.

Proceed when the intended outcome, relevant constraints and remaining uncertainties are sufficiently understood to make the next responsible decision. Revisit the problem whenever new evidence warrants it.
