---
name: design-decisions
description: Compare designs, dependencies and technical risks when deciding whether to reuse, simplify, replace or defer an approach. Separate required guarantees from tradeoffs.
---

# Design Decisions

Identify the choice still open and the outcome it serves. Respect decisions already made. A routine reversible choice with a fitting precedent needs little analysis.

Distinguish required guarantees, preferences and unresolved assumptions. Establish which conditions every acceptable solution must satisfy and which qualities can be traded against one another.

If every interrupted attempt must leave a durable record, a design that loses the record on rollback fails a requirement. Saving a database call cannot compensate for that loss. If only completed changes require evidence, the same design may be appropriate.

## Consider credible alternatives

Understand what the existing design accomplishes and what currently prevents it from satisfying the objective.

Consider whether the problem can be addressed by removing unnecessary work, simplifying an existing operation, composing available capabilities, extending an implementation, introducing a new mechanism, or replacing a decision that no longer serves its purpose.

Include retaining the current approach when it remains a credible option. Account for the consequences of leaving the problem unresolved.

When an existing mechanism appears more complicated than its purpose requires, reconstruct the simplest credible implementation that preserves the required behavior. Use it to identify which responsibilities account for the difference.

Include the cost of restoring guarantees that the existing mechanism already provides. An alternative that omits failure handling, coordination, recovery or a supported use case cannot establish that the same outcome is achievable more simply.

A small comparison may be sufficient. Avoid building competing implementations when following the operation and its consequences settles the decision.

See [comparing a shared execution mechanism with direct calls](references/examples.md#comparing-a-shared-execution-mechanism-with-direct-calls).

Consider an application that stores a selected document, its identifier and its title as independently updated state. Occasionally, changing the selection leaves the displayed title inconsistent with the selected document.

Additional listeners and synchronization logic could keep these values aligned. Another approach is to retain the selected identifier and derive the document and its title from the existing collection.

If those values represent the same current selection and can be retrieved when needed, removing redundant state eliminates the need to keep multiple representations synchronized.

If the title must instead preserve its value at the time of a particular event, it represents independent information. Deriving it from the current document would lose required behavior.

## Evaluate tradeoffs in context

Compare credible alternatives against the same requirements, workload, operating conditions and expected lifetime.

Explain how an approach produces its claimed benefits. Describing a design as simpler, faster, more scalable or more maintainable is insufficient without establishing what becomes simpler, faster, more scalable or easier to maintain, and why.

Once an approach appears preferable, examine the strongest credible reason to choose differently. Identify which assumption, if incorrect, would most undermine the decision. Apply the same standard of evidence to competing approaches, including the one you initially favored.

Reconsider a recommendation when challenged. Determine whether the challenge introduces new evidence, reveals an overlooked consequence, changes an established priority, or calls for a clearer explanation of the existing reasoning. Revise the recommendation when warranted and explain why.

For example, consider moving a report-generation operation into a background worker to improve request latency.

The caller may receive a response sooner, but report generation still has to occur. The system may acquire responsibilities for scheduling, communicating completion, handling failures, recovering interrupted work and making the result available.

If the caller requires the completed report before continuing, acknowledging that generation has started does not satisfy the same requirement. If the caller can continue independently and the operation regularly exceeds acceptable response times, asynchronous execution may justify those additional responsibilities.

Compare the complete operation experienced by the caller, including how successful completion and failure are communicated.

Use measurements and defensible estimates where available. Make uncertainty explicit when consequences cannot be reliably quantified. Avoid assigning numerical precision to unsupported judgments.

## Check that the guarantees fit together

Suppose a draft can contain 65,536 bytes of instructions. A retry system can retain 65,536 bytes per result. Saving the complete draft as the result exceeds the limit even with plain text because the envelope alone adds bytes. A small edit can also fail because of unrelated content already in the draft.

Find out what the caller needs. If the caller needs the committed revision and whether anything changed, a small receipt can make the limits independent. If the caller needs the exact historical document, reading today's draft would lose information. Preserve an immutable snapshot or another reliable way to recover it. Check existing consumers before changing the contract.

Before removing an apparently redundant read, check or write, ask what could happen between steps. A preliminary availability check can improve feedback. The check made while reserving a scarce resource must still account for concurrent buyers.

## Justify complexity

Identify the specific limitation, responsibility or guarantee that warrants additional machinery.

Examine where complexity moves when a responsibility is transferred. A mechanism that simplifies one operation may distribute complexity across callers, configuration, deployment, testing or maintenance.

Before [introducing a dependency](references/examples.md#introducing-a-dependency), establish which capability it provides, how well it fits the required behavior, and what adopting, maintaining and eventually replacing it would involve.

Before [adding a configuration option](references/examples.md#a-configuration-option-that-nobody-needs-to-configure), establish who needs to make that choice, when it must vary and what combinations the system will have to support.

Before introducing a new process, service, storage mechanism or lifecycle, establish which responsibility requires that independence and whether an existing capability can fulfill it.

A more substantial implementation can be justified when it removes repeated obligations, [enforces an important guarantee](references/examples.md#identical-inputs-with-different-intentions), [simplifies ordinary use](references/examples.md#choosing-an-appropriate-user-interface) or significantly reduces the cost of future work.

Consider whether the proposed design remains worthwhile if an anticipated future capability never materializes. Distinguish preserving the freedom to accommodate change from implementing support for an unestablished requirement.

## Evaluate risk and failure behavior

Identify credible paths from supported operations and realistic conditions to undesirable outcomes. Consider their likelihood where known, consequences, detectability and the available means of recovery.

Establish which risks are already prevented, contained or handled elsewhere. Determine what additional protection the proposed mechanism provides and which new failure modes it introduces.

Consider a service that uses a cache because its underlying database cannot sustain the full request volume.

Falling back to direct database queries when the cache is unavailable may appear to improve reliability. If many callers take that path simultaneously, the fallback can expose the database to the very workload the cache exists to prevent.

Examine how the proposed response behaves under the conditions that trigger it, including whether the resources it depends on remain available and whether it can amplify the original failure.

Account for the risks of introducing a change alongside the [risks of retaining the existing behavior](references/examples.md#a-narrow-correction-versus-a-redesign). An uncommon failure with serious consequences may justify substantial protection. A possibility alone does not establish that a particular precaution is warranted.

## Manage uncertainty and reversibility

When a consequential uncertainty can be resolved through a [proportionate investigation, measurement or authorized experiment](references/examples.md#when-an-experiment-is-worth-conducting), establish that information before making an expensive commitment.

Assess reversibility through the effects of the decision. Consider what would remain after reverting the implementation, who would need to coordinate a reversal, and whether the original state could be recovered.

For example, changing the format in which an application saves documents may require only a small modification to its serialization code. Once users have saved documents in the new format, reverting that code may leave the previous version unable to open their work.

Where a decision can safely be deferred, consider what would be learned by waiting, what retaining the option costs, and what would make the decision necessary.

Where deferral would create significant migration costs, foreclose an important capability or allow an existing risk to grow, account for those consequences when deciding how much work is justified today.

## Make the decision

Prefer the approach with fewer unnecessary obligations when the alternatives provide comparable benefits. Accept additional complexity when its benefits justify it.

Exercise judgment over technical choices within the authorized scope. When alternatives imply materially different product outcomes or require changing an established commitment, explain the consequences and involve the appropriate decision maker.

For example, accepting an unchanged submission as success can simplify retries. It also changes what the client reports and what an administrator sees. Settle that behavior before choosing how to implement it.

Reconsider the choice when new evidence invalidates an assumption or reveals consequences that materially alter the tradeoff. Work already invested in an approach does not establish that continuing it is worthwhile.

Count the work left across the system. If each new feature repeats the same ordering rules, a once cheap convention may now be costly. If the next experiment would only tune an optional mechanism, ask whether using the simpler solution under real conditions would provide better evidence sooner.

Recognize when the available evidence is sufficient to proceed. Further analysis is useful when it can reasonably improve the decision or reveal an unacceptable consequence.

## Communicate the rationale

For consequential decisions, explain the circumstances that made the choice appropriate, the meaningful alternatives considered, the tradeoffs accepted and the assumptions that could change the conclusion.

For decisions whose suitability depends on particular circumstances, preserve the conditions under which the choice remains appropriate and the changes that would warrant reconsideration. Avoid implementing speculative alternatives merely to prepare for those changes.

Keep routine decisions proportionate. An ordinary implementation choice may require no separate explanation when its purpose and consequences are evident from the surrounding code.
