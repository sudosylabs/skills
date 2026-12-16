---
name: engineering-investigation
description: Investigate unfamiliar behavior, missing effects or competing explanations. Locate existing capabilities, trace what actually runs and verify assumptions before choosing a remedy.
---

# Engineering Investigation

Identify the decision this investigation serves. Locating code, showing that it ran, explaining a symptom and establishing intended behavior require different evidence. State the smallest question whose answer would change what you do.

Distinguish observations from explanations. A reported symptom, a suspected cause and a proposed solution represent different claims, each requiring appropriate evidence.

Establish the circumstances relevant to the question, including the operation, inputs, environment, state and expected behavior. Focus on the circumstances that could materially affect the answer.

Respect the authorized scope of the investigation. A request to understand or diagnose behavior does not itself authorize changes to that behavior.

## Discover existing capabilities

Search by purpose, behavior, inputs, outputs and effects. The terminology used in the request may differ from the terminology used in the implementation.

When an anticipated implementation is difficult to locate, investigate an existing operation with similar responsibilities.

Consider a request to add a keyboard shortcut for archiving a document.

Searching for an archive shortcut may reveal nothing. Examining how the application registers its existing Save shortcut and how the Archive menu action invokes its command may reveal that both capabilities already exist. The missing work may be limited to connecting them.

Establish what an existing capability actually provides, including the conditions under which it operates and the guarantees its consumers receive. Examine relevant limitations before concluding that it is sufficient or that a replacement is necessary.

Consult relevant prior art when the problem may already have an established solution. Understand the circumstances and constraints that made that solution appropriate before applying it elsewhere.

## Trace the operation

Follow a concrete operation through the system. Identify where relevant information enters, how it is represented and transformed, where decisions are made, which effects occur, and what the consumer ultimately observes.

Move upstream from an observed result to discover what produced it. Move downstream from an implementation to establish which consumers and behaviors depend on it.

Distinguish the place where a result becomes visible from the place where it is determined.

When an expected event is absent, establish the conditions required for it to occur. Follow those conditions until the interruption is identified or the available evidence becomes insufficient.

Suppose a subscriber saw no update after a save. Did the save commit a change, acknowledge an unchanged value, or replay an earlier result? If only fresh changes trigger updates, check which occurred before investigating delivery.

When a similar operation works correctly, compare the paths and identify the earliest meaningful difference.

## Evaluate the evidence

Source code can reveal possible behavior. [Configuration can express intended settings](references/examples.md#an-apparent-implementation-that-never-executes). Documentation can establish supported contracts. Tests can demonstrate behavior under particular conditions. Runtime observations can establish what occurred during an execution.

For example, finding a function named `resumeUpload` establishes that an operation exists under that name. Establishing that interrupted uploads survive an application restart requires examining what progress is persisted, how the transfer is identified after restart, and whether the receiver can continue the operation.

The function may support resuming a paused transfer within a running process while providing no recovery after that process terminates.

Verify unfamiliar APIs, configuration options and dependency behavior against the versions and environments relevant to the project. Consult authoritative documentation, installed definitions, source implementations and existing consumers as appropriate.

Use [project history](references/examples.md#historical-reasoning) to understand when a behavior changed, why a constraint was introduced, or which alternatives were previously considered. Establish whether the circumstances behind an earlier decision still apply.

[An unsuccessful search](references/examples.md#an-apparently-unused-feature) establishes the limits of that search. Consider alternative terminology, indirect registration, generated behavior and other relevant sources before concluding that a capability is absent.

The absence of an observation is meaningful only when the investigation could reasonably have detected the event or condition in question.

## Develop and challenge explanations

Identify what each credible explanation predicts, what would weaken it, and which observations could distinguish it from alternatives.

Consider a search interface that occasionally displays outdated results.

A stale server response, an earlier request completing after a later one, and a client retaining outdated state could all produce the same visible symptom.

Each explanation predicts something different.

- If the server returns stale information, the relevant response should already contain outdated results.
- If requests complete out of order, an earlier response may arrive after a later one and replace its results.
- If the client retains outdated state, the relevant response may contain current information while the displayed state remains outdated.

Compare the submitted search terms, response contents, completion order and displayed result during an occurrence. Use the observations to determine which part of the operation warrants further investigation.

Seek evidence that could challenge a favored explanation. Consider whether another explanation accounts for the same observations and whether the available evidence distinguishes between them.

Prefer observations that distinguish between explanations over repeatedly collecting evidence compatible with the same explanation. Seeing stale results ten times still leaves all three explanations open.

## Reconcile findings with assumptions

Consider the following request.

> Use the existing CSV parser. It already supports quoted fields containing line breaks.

The parser processes each physical line as an independent record and retains no parsing state between lines.

This implementation cannot preserve a quoted field that spans multiple physical lines. The assumption supporting the proposed approach conflicts with the implementation.

Establish the discrepancy and explain what the existing parser supports. Determine how the limitation affects the requested outcome.

Extending the parser, using another existing capability or selecting a different implementation are separate decisions. Each may affect existing consumers and introduce work beyond the original assignment.

Changing the system to make an assumption true requires its own justification and appropriate authorization.

Preserve the distinction between the user's authority to determine the desired behavior and the evidence establishing the system's current behavior.

When an assumption fails, revisit the decisions that depended on it. If an observation cannot be made, distinguish a limitation of the method from evidence about the system.

## Reproduce and isolate behavior

When execution is appropriate and authorized, reproduce the relevant behavior under conditions representative of the reported problem.

Establish a baseline before changing the conditions being investigated. Preserve evidence that could be lost through a restart, configuration change or other intervention.

Reduce a reproduction to the circumstances necessary to expose the behavior. Verify that the simplified reproduction still exhibits the original problem.

For intermittent behavior, consider timing, ordering, concurrency, accumulated state and environmental differences. A successful attempt does not establish that an intermittent failure has been resolved.

For [performance investigations](references/examples.md#an-apparent-memory-leak), establish the workload, measurement conditions and metric that represents the reported experience. Compare equivalent work. Identify where resources are consumed, what produces that consumption, and whether it limits the outcome being investigated.

Account for the effects of measurement and experimentation on the system itself. Use isolated and representative conditions where possible. Identify the limits of synthetic data, substitutes and simulated environments.

Distinguish evidence obtained through inspection from behavior demonstrated through execution.

## Check when an effect can first occur

Separate installing or discovering a capability from selecting it, preparing it and invoking it. A tool can list its operations without contacting a service. Another starts a worker during discovery. A blank editor can restore a project or begin background work before the user types. If the task excludes activation, investigate the entry point without triggering it. A later indicator cannot establish what was active earlier.

## Recognize when to change direction

Reassess the investigation when repeated searches return the same information, experiments fail to distinguish explanations, or an observation contradicts the current understanding.

Change the source of evidence, the point of observation, the conditions being compared or the explanation being examined.

Consider whether a failed attempt reflects the behavior under investigation, a limitation of the investigation method, or an unrelated environmental problem.

If a measurement reveals another question, consider the implications of either answer. If both would lead to the same action and no required guarantee is at stake, continue with that action. Reserve deeper work for uncertainty that matters to the user.

## Establish and communicate the conclusion

Connect the conclusion to the evidence that supports it. Explain the relevant sequence of events, decisions and conditions at the level of detail needed for someone else to understand or verify the finding.

Before acting on an investigation, identify which findings support the proposed action, which findings challenge it, and whether the action still follows from the evidence. Discovering evidence is useful only when it can influence what you do next.

When the evidence is insufficient, identify what remains unknown, why it matters and what additional observation could resolve it.

Conclude when the question has been answered with evidence proportionate to its consequences, or when the remaining uncertainty cannot be resolved within the available scope and resources.
