---
name: finding-validation
description: Validate reported defects, review comments, diagnostic warnings and proposed fixes. Determine what the evidence supports, whether earlier findings still apply and which corrections are warranted.
---

# Finding Validation

Start with what was actually claimed. A real symptom can survive a mistaken explanation, an exaggerated impact or an unsafe remedy. Apply the same standard to your own previous assessment. Change it in either direction when the evidence warrants it. A question about a decision may simply call for an explanation.

## Recover the finding being examined

Consider the following finding.

> Loading an order history executes a separate database query for every order. This introduces a serious performance regression. Replace the individual lookups with a join.

Several judgments contribute to this finding.

- How the implementation retrieves the relevant data.
- How many queries are executed under the circumstances being examined.
- Whether that behavior differs from the previous implementation.
- What consequences the additional queries have for actual consumers.
- Whether a join would provide an appropriate correction.

Evidence establishing one of these judgments may leave the others unsettled.

Separate claims when doing so affects their evaluation or the resulting intervention. Avoid imposing an elaborate decomposition on a straightforward finding.

Recover the original evidence and its circumstances. Examine the strongest fair reading of the claim. If you discover a different problem, explain the relationship without counting that discovery as confirmation of the original diagnosis.

For example, an investigation into [an export failure attributed to the number of records](references/examples.md#an-export-failure-attributed-to-record-count) may uncover incorrect handling of embedded line breaks. Establish whether record count contributes to the failure before retaining the original explanation.

## Establish the obligation behind the criticism

Identify [what the implementation is expected to accomplish, preserve or prevent](references/examples.md#a-suspicious-collection-lookup).

In [a dismissed alert](references/examples.md#an-alert-that-remains-visible), hiding it on the next visit and updating every open view immediately are different promises. Establish which one matters.

### Design and maintainability findings

When criticism concerns a design choice, identify the specific difficulty, unwanted responsibility, coupling or lost guarantee that the choice introduces.

Consider a recommendation to [split a module because it contains several responsibilities](references/examples.md#a-module-accused-of-having-too-many-responsibilities).

Examine which responsibilities change independently, what contributors must understand to make an ordinary change, which unrelated behavior they must modify and what existing guarantees depend on the current arrangement.

A module's length or the number of operations it contains may justify closer examination.

A stronger finding would establish that adding a delivery method requires contributors to modify several independent interpretations of the same delivery policy, with existing changes demonstrating how those interpretations can diverge.

Assess whether the proposed separation would reduce that difficulty and what additional coordination it would introduce.

A maintainability concern can be consequential without producing an observable runtime failure. Ground it in the work that people or systems must actually perform.

## Examine applicability and reachability

Determine how the circumstances described by the finding can arise.

Establish where each protection applies, whether it remains effective until the relevant operation and whether other applicable paths can bypass it.

Trace a realistic path from an actual caller. Consider the [division helper and its callers](references/examples.md#a-division-by-zero) before treating a missing local check as a reachable defect.

Consider public interfaces, existing data, supported configurations and other genuine entry points when determining the applicable scope.

Avoid extending the investigation into hypothetical callers or unsupported circumstances solely to preserve a finding.

## Examine the evidence and its alternatives

Look for alternative explanations that could account for the original observation.

Seek the strongest evidence against your current assessment. Check that the versions, inputs and obligations match before treating two observations as contradictory. Decide whether inspection can settle the question or whether it requires a measurement or execution.

Use the smallest investigation capable of resolving the consequential uncertainty.

Consider what would change your assessment before interpreting additional evidence. If every possible observation would leave you defending the same conclusion, reconsider whether you have identified a meaningful way to examine the finding.

### A discrepancy in elapsed time

Consider a report that subtracting two timezone-aware datetimes produces an incorrect duration during a daylight-saving transition.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

zone = ZoneInfo("America/New_York")

before = datetime(2017, 3, 12, 1, 59, 59, tzinfo=zone)
after = datetime(2017, 3, 12, 3, 0, 0, tzinfo=zone)

print(after - before)

print(
    after.astimezone(timezone.utc)
    - before.astimezone(timezone.utc)
)
```

The direct subtraction produces a duration of one hour and one second.

Subtracting the corresponding UTC instants produces a duration of one second.

Both results can be reproduced.

Examine the [documented subtraction semantics](https://docs.python.org/3/library/datetime.html#datetime.datetime) for datetimes sharing the same timezone object.

The direct subtraction follows the specified behavior. The discrepancy does not establish that the language implementation is defective.

Now consider an application that uses the direct subtraction to determine the elapsed duration of a customer session.

If the applicable requirement concerns actual elapsed time, the application may calculate an incorrect duration across the transition.

An operation concerned with local calendar or wall-clock differences may legitimately require different semantics.

Compare ordinary dates with transition dates and examine the purpose of each calculation before recommending a correction.

A blanket conversion of every datetime calculation to UTC could alter operations with different obligations.

Reproducing the observation establishes the discrepancy. Identifying which behavior is incorrect requires an independent basis for the expected result and an understanding of the operation being performed.

### Interpret successful and unsuccessful checks

Before using an unsuccessful reproduction to dismiss a finding, establish whether the investigation exercised the circumstances on which the finding depends and could have revealed the reported consequence.

Consider a report that [existing users lose saved preferences after upgrading](references/examples.md#preferences-lost-during-an-upgrade).

Installing the current version, saving preferences and restarting the application exercises persistence under the current version.

It leaves the upgrade process unexamined.

An appropriate investigation would use preferences written by the relevant earlier version, exercise the supported upgrade path and inspect the resulting behavior.

Where the original environment, data, sequence or observation is unavailable, state how that limitation affects the conclusion.

Consider the scope of the claim when interpreting observations.

- One successful export can contradict a claim that every export fails.
- A successful export without the reported input conditions may leave a conditional failure entirely possible.
- One reachable duplicate submission can contradict a guarantee that duplicates are prevented.
- One observed failure establishes an occurrence while leaving its frequency uncertain.
- A failure in the current implementation requires an appropriate comparison before it can establish a regression.

Avoid repeatedly introducing new circumstances to defend a finding after the evidence has contradicted its original basis.

## Establish the consequence and its significance

Identify the affected consumer and the practical consequence. Distinguish demonstrated impact from a reachable risk. A change in the amount of work alone tells you little about how often it occurs or how much it delays someone.

### A query for every order

Consider an implementation that retrieves customers while processing an order history.

```python
def load_orders():
    customers = {}

    for order in fetch_orders():
        customer_id = order.customer_id

        if customer_id not in customers:
            customers[customer_id] = fetch_customer(customer_id)

        yield order, customers[customer_id]
```

A reviewer makes the following claim.

> Loading 100 orders executes 101 database queries. This is a critical performance regression. Replace the loop with a join before merging.

Suppose `fetch_orders` executes one query and each `fetch_customer` call executes one additional query.

The implementation retains customer records throughout the operation.

Consider three collections of 100 orders.

| Distinct customers | Customer lookups | Total queries |
|---:|---:|---:|
| 1 | 1 | 2 |
| 5 | 5 | 6 |
| 100 | 100 | 101 |

The number of additional queries depends on the number of distinct customers encountered.

The reported worst case is achievable.

The assertion that every collection of 100 orders produces 101 queries overstates the behavior.

Determine which distributions occur in the relevant workload, whether the operation has an applicable performance requirement and how the previous implementation behaved.

Consider query latency, data volume, existing indexes, repeated data transfer and the consequences of alternative retrieval strategies where they matter to the decision.

Report the strongest conclusion the evidence supports.

> The operation performs one additional query per distinct customer. A history containing 100 distinct customers produces 101 queries, while 100 orders belonging to five customers produce six. The worst case is reachable. Its production impact and the claim that this is a regression remain unverified.

Preserve the legitimate scaling concern while revising the unsupported assessment of its frequency and severity.

Avoid inferring that an intervention is necessary or sufficient from the query count alone.

### Distinguish confidence, consequence and priority

Consider how firmly each material conclusion has been established independently of how serious its consequences would be.

An obvious spelling error can be established with high confidence and have little practical consequence.

A credible mechanism for losing unsaved work may deserve immediate attention even when the frequency of occurrence remains unknown.

A severe imagined consequence does not compensate for an unsupported account of how it could arise.

Use the project's established severity and priority conventions when applicable. Otherwise, describe the concrete consequences, affected circumstances and remaining uncertainty clearly enough to support a decision.

## Establish attribution and current applicability

Compare the revision that produced the finding with the revision under review. Follow the specific binding, data or behavior. See [an import removed in the meantime](references/examples.md#an-unused-import-that-no-longer-exists).

An apparently unused binding may also serve an intentional purpose, such as [preserving a public package export](references/examples.md#an-apparently-unused-public-import). Establish the applicable responsibility before removing it.

A finding may have been valid when raised, adequately resolved in one revision and [subsequently reintroduced through a different path](references/examples.md#a-quantity-validation-finding-across-revisions).

Distinguish whether the criticism was justified when raised from whether it applies today. A correction can move the code, hide an effect or change what a test observes. Check the original obligation and accept a different remedy that actually restores it.

## Evaluate the proposed correction independently

Challenge the remedy separately. A [suggested simplification](references/examples.md#a-simplification-that-changes-control-flow) can alter ordinary behavior. In [a repeated connection](references/examples.md#why-a-connection-is-duplicated), suppressing the second setup can hide missing cleanup. State what must remain true after the fix.

For example, “the policy version is wrong everywhere” may be obsolete once the producer and public schema agree. Check each affected generated client independently. A stale declaration in one client warrants correcting that artifact. It does not by itself establish an observed runtime rejection or justify replacing the generator.

## Reconcile related and conflicting findings

When examining multiple findings, preserve enough information to account for each original concern.

Trace [several reports about one export](references/examples.md#several-findings-about-an-export) to their causes. Show which correction covers which reports and account for remaining obligations.

Consider whether [apparently independent reviewers](references/examples.md#a-failure-reported-independently-by-several-reviewers) relied on the same explanation, diagnostic, generated report or mistaken assumption.

When accounts disagree, compare the affected revisions, conditions and assumptions. Explain which observation could settle the disagreement. The number or seniority of reviewers cannot supply missing evidence.

## Determine what action is justified

Distinguish the validity of a finding from the urgency, scope and appropriateness of acting on it.

An unresolved concern may justify a targeted investigation, an additional observation or a precaution proportionate to the credible risk.

A previously resolved or unsupported finding may require no further action.

Account for unresolved portions of a partially addressed finding.

Preserve the identifiers and locations needed to connect your conclusions with the original findings. An assessment alone gives no authority to implement a proposed correction, alter agreed behavior or close a report. When corrections are requested, verify the original failure and the neighboring behavior they could affect.

When all supplied findings have been examined, distinguish that accomplishment from an independent review of the entire implementation. Expand the examination when the requested assessment requires it or when a consequential relationship makes further investigation necessary.

## Communicate the conclusion

Choose wording that conveys the actual judgment. Avoid forcing every conclusion into a predetermined classification.

A straightforward finding may need only a short explanation.

> [The configuration loader already caches its result](references/examples.md#a-configuration-loader-called-on-every-request). Repeated calls reuse the cached configuration, so the reported per-request filesystem access does not occur under the examined configuration. No change is necessary.

When a finding is partially supported, identify the part that survives examination.

> Customer lookups scale with the number of distinct customers. The reported worst case is reachable, although the available measurements do not establish a regression or its production significance.

When revising an earlier judgment, explain which evidence or assumption changed and how it affected the conclusion.

When the evidence is insufficient, identify the missing information or observation that would materially change the assessment. Distinguish an unavailable answer from an investigation that simply remains unfinished.

Conclude when the requested findings have been adequately accounted for, the consequential uncertainties have been resolved or accurately bounded, and further investigation is unlikely to materially change the decision.
