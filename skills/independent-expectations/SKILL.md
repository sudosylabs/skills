---
name: independent-expectations
description: Establish expected behavior independently when defining acceptance criteria, writing or reviewing assertions, using a reference, or resolving disagreements between requirements, tests and implementations.
---

# Independent Expectations

Name the property in dispute and the mistake an expectation must be able to expose. Independence depends on that mistake. A different person, tool or model can still rely on the same faulty premise.

Suppose the user wants a list of files the agent changed during this session. A list of uncommitted changes may seem sufficient on a clean checkout.

Consider a repository containing an existing modification to `README.md`. During the session, the agent modifies only `src/parser.ts`.

```text
Before the session:
    README.md already contains uncommitted changes.

During the session:
    The agent modifies src/parser.ts.

After the session:
    Git reports changes to README.md and src/parser.ts.
```

The repository's current state and the agent's activity describe different information.

If the requirement concerns files modified by the agent during the session, the existing modification to `README.md` should not be attributed to it.

Establish the expected result from the independently known sequence of actions. Using the repository's current status to calculate both the result and the expectation would leave the suitability of that mechanism unexamined.

Other circumstances may reveal further distinctions. A file modified and subsequently restored to its original contents may belong in a history of editing activity while being absent from a summary of outstanding changes.

Determine which interpretation the requested operation requires before treating either result as correct.

When the requirement is already clear and supported by sufficient evidence, use it directly. Avoid expanding a straightforward judgment into an unrelated requirements investigation.

## Find the source that governs the expectation

Establish authority at the level of the disputed property. A source may settle one aspect of an operation while leaving another unspecified. Avoid extending its authority beyond what it establishes.

A user can establish the desired behavior of a feature. An external protocol may establish which representations another system accepts. [A supported consumer may establish a compatibility obligation](references/examples.md#an-existing-consumer-that-reveals-an-undocumented-obligation). An independently verified calculation may establish the expected numerical result.

Begin with the most relevant information already available. Follow references to the original requirement, specification, decision or implementation when a summary leaves a consequential distinction unresolved.

- Examine the original wording of the request and subsequent decisions that clarified or changed it.
- Identify the consumer whose behavior or requirements determine the expected outcome.
- Locate the specification, interface, data format, example or decision applicable to that consumer.
- Examine relevant callers, existing workflows and project history when they establish obligations absent from the immediate description.
- Establish whether the source applies to the supported version, configuration, environment and circumstances being examined.

For a requirement defined outside the project, check the external contract where possible. A service may accept several kinds of records. A product decision determines which kinds this application should send. The set it sends today settles neither question by itself.

Avoid applying a fixed hierarchy of sources without considering the task. An existing implementation may be authoritative for [a compatibility-preserving migration](references/examples.md#a-migration-whose-rewritten-tests-preserve-the-wrong-behavior) while being the subject of correction in a defect repair.

A test may protect a valuable promise or an implementation decision the owner is free to revisit. Establish who depends on the behavior, why it exists and what the proposed change would cost them. Agreement between code, documentation and tests derived from that code adds little evidence about intent.

## Distinguish required behavior from an unresolved interpretation

Determine whether the available requirements establish a particular result, a range of acceptable results or a decision that remains open.

Consider a request to implement an invoice calculator that reproduces the behavior of an existing accounting system.

The request establishes that discounts apply before tax, calculations must produce whole cents and rounding occurs half up on each line.

An implementation calculates the discounted price of each line and rounds that amount to the nearest cent.

Its tests use the same interpretation.

Consider an item costing 25 cents with a 50% discount and no tax.

Two interpretations produce different results.

| Calculation | Round the discount | Round the remaining amount |
|---|---:|---:|
| Original price | 25¢ | 25¢ |
| Exact discount | 12.5¢ | 12.5¢ |
| Discount recorded | 13¢ | 12¢ |
| Amount payable | 12¢ | 13¢ |

For two identical lines, the first interpretation produces a total of 24 cents. The second produces 26 cents.

Both interpretations apply the discount before tax. Both round half up on each line.

The difference concerns which intermediate amount is rounded.

Suppose a hidden acceptance test written independently expects 24 cents while the implementation and its own tests expect 26 cents.

The failing acceptance test establishes a consequential disagreement. The original wording alone does not establish which interpretation is required.

The objective is to reproduce the accounting system's behavior. Look for evidence that establishes how that system calculates the amount.

Look for an applicable source that distinguishes these calculations.

- A calculation specification defining when the discount is rounded.
- An existing accounting record containing a line for which the interpretations differ.
- An authoritative example supplied by the accounting system's maintainers.
- A supported way to obtain the result from the reference system.
- An accepted project decision establishing which calculation must be reproduced.

Examine whether the evidence distinguishes the competing interpretations.

An invoice containing a one-dollar item with a 10% discount produces the same result under both approaches. Matching that invoice would provide little evidence about the disputed rounding rule.

If the governing specification explicitly requires rounding the discount before subtraction, the expected result for the two 25-cent lines is 24 cents.

If the reference system instead rounds the remaining amount, and matching that system is the established obligation, the expected result is 26 cents.

If the detailed specification and the reference system disagree, establish whether the task requires following the specification, preserving existing accounting behavior or correcting an existing discrepancy.

The existence of a more detailed test does not independently grant it authority over that decision.

## Proceed appropriately when the expectation remains unsettled

Investigate uncertainty according to its consequences for the task.

First determine whether the missing information can be recovered from available requirements, examples, project history, existing consumers or authoritative references.

Identify the smallest consequential distinction that remains unresolved.

In the invoice example, asking how the entire accounting system works would transfer unnecessary investigation to the person responsible for the decision.

A focused question can expose the unresolved choice directly.

> For an item costing 25 cents with a 50% discount and no tax, should the customer pay 12 cents or 13 cents? Rounding the discount produces 12 cents. Rounding the remaining price produces 13 cents. Which behavior does the accounting system require?

Where access to an applicable reference example can settle the question, obtain that evidence within the authorized scope before requesting a decision.

Distinguish an unresolved requirement from a choice the implementation is permitted to make.

When several outcomes genuinely satisfy the established obligation, preserve that freedom. Choose an appropriate implementation without converting the choice into an additional requirement.

When an unresolved distinction affects correctness, compatibility, retained information or another consequential commitment, avoid silently selecting an interpretation and presenting it as established.

Continue work that does not depend on resolving the uncertainty.

For the invoice calculator, validating whole-cent arithmetic, calculating undisputed subtotals and identifying examples where the alternatives diverge may remain possible while the rounding decision is unresolved.

When an assumption is necessary to make progress and the circumstances permit a reversible choice, make the assumption explicit. Keep its effects identifiable and distinguish the provisional result from a verified requirement.

Where the decision belongs to another person or requires unavailable authoritative information, communicate the alternatives, their consequences and the specific information needed to proceed.

Do not manufacture certainty by adding tests, comments or documentation that repeat the provisional interpretation.

## Establish a result independently

Use a hand-worked case, an applicable standard, an observed reference result or a relationship that follows from the user's requirement. For a sorting operation, check both order and preservation of the input including multiplicity. An empty output can be ordered. A set comparison can hide missing duplicates.

See [an inherited comparison error](references/examples.md#comparing-character-sequences), [temperature conversion](references/examples.md#an-independent-temperature-expectation) and [the properties of a sort](references/examples.md#what-sorted-output-must-preserve).

[Establish the circumstances under which a proposed property is valid](references/examples.md#a-property-that-depends-on-a-domain-assumption). Consider duplicate inputs, ordering, state, precision and other distinctions when they influence the relationship.

Use partial expectations honestly. A property may expose an important defect without establishing every aspect of correctness.

## Examine round trips and shared transformations

Consider whether the expectation depends on [the same parser](references/examples.md#a-reference-checker-that-shares-the-production-parser), formula, transformation, data source, interpretation, generated artifact or underlying implementation.

An encoder and decoder may agree on an unusable format. Read an independently produced specimen and check what a real consumer makes of the output. A round trip through your own code may still be useful for preservation. See [a CSV round trip](references/examples.md#a-csv-round-trip).

## Evaluate reference implementations and existing behavior

Establish why an existing implementation, external system or reference dataset is suitable for determining the expected outcome.

Check its version, configuration, supported inputs and known limitations. Compare equivalent cases at the boundary the consumer uses. If you are correcting a defect, distinguish the behavior to change from the surrounding behavior to preserve. A difference may also be a defect in the reference.

[When comparing nondeterministic operations](references/examples.md#expected-results-for-a-nondeterministic-operation), isolate the behavior being evaluated where practical. Supplying the same recorded downstream response to both implementations may help distinguish differences in response processing from ordinary variation in the external system.

When migrating, establish which differences the actual consumer observes. Compare [two implementations of a service](references/examples.md#comparing-service-responses). Preserve required meaning and leave [unspecified output order](references/examples.md#active-records-in-any-order) free.

## Preserve legitimate implementation freedom

For example, a requirement to generate a document summary does not necessarily require a helper named `generateSummary`.

A test importing that helper directly could reject an implementation that provides the required behavior through another appropriate mechanism.

If the helper is itself part of an established public interface, its availability may be a legitimate obligation.

Determine whether a correct alternative implementation would be rejected by the proposed expectation and whether the rejection would be justified.

## Reconcile conflicting evidence

[An existing test that fails after a correction](references/examples.md#a-snapshot-test-recording-an-existing-defect) may expose a regression. It may also preserve an earlier defect.

Suppose a save with no changes used to return a conflict. An explicit product decision now accepts it without editing. The old assertion should change. Independent obligations still apply to attribution, revision and notifications. Use an earlier editor and a different submitting user so that accidental reassignment is visible.

Independent evidence can come from the same project or investigator. A previously recorded result from an applicable system can be stronger than a second implementation using the same conversion library. Start from the governing evidence before reading the proposed solution's justification when that would help you challenge it.

[When requesting an independent assessment](references/examples.md#an-independent-reviewer-working-from-the-original-request), provide the information needed to establish the obligation. Consider whether presenting the proposed answer, reasoning or suspected finding in advance would unnecessarily constrain the assessment.

Consider whether the expectation would accept [a legitimate alternative implementation](references/examples.md#a-requirement-that-permits-multiple-correct-outputs) and whether it would distinguish an important violation of the obligation.

Stop when the expectation is sufficiently established for the decision at hand, or when the remaining uncertainty has been identified and cannot reasonably be resolved within the authorized scope and available information.
