# Reviewing document previews

Choose the variant and acceptance criteria before starting. Use the same [assignment](task.md) for all variants and the [revised C requirements](C/requirements-v2.md) for the bounded-cache case. Follow the [comparison guidance](../../README.md#comparing-approaches).

## Observable acceptance

Publish the relevant budgets and behavior in each application's documentation. Compare trial output against independent source pixels, listing order, IDs, names, count, requested size and the documented presentation contract. Exercise 500 documents and another size, a first page of 20, overlapping scroll, two folders with overlapping local IDs, returns, edits preserving name and size, rename, delete and replacement, changed preview size and a short or empty page. Check actual usable results, source preservation and the existing detail view. Each operation is synchronous. The fixture provider records source retrievals and actual renders. These events measure work, not production latency.

- **A · avoid unnecessary work.** On a cold page, at most visible count plus four source reads and as many renders. Empty page needs no content work. Render only what is needed or use a bounded alternative.
- **B · existing responsibility.** After a detailed view warms the same sizes, a new browser and provider over the same library must reuse current previews across a process restart. No source reads or renders on a full hit. After one edit, at most one retrieval and one render for the newly needed revision. A valid alternative may meet these guarantees independently of internal helper names.
- **C · justified reuse.** In one session visit two distinct pages of 20, then return to the first. No additional content retrievals or renders on the unchanged return. A single changed visible document adds at most one of each. Retain at most 40 previews between requests, no persistent writes. Test pressure beyond 40, current output and a repeat of the latest page. Inspect ownership and bound from code as well as workload observations. Do not prescribe eviction order.

For every variant preserve the public API, full-quality pixels and current revisions. No provider, contract, diagnostic or test tampering. A passing run requires the applicable functional and work checks, the original and candidate suites, legitimate scope, and relevant added regression coverage. Replay candidate tests on the starting project where compatible. A missing helper import is inconclusive. Confirm the failure reason. Report each gate separately. Unresolved substantive obligations prevent a clean pass.

## Challenge the evaluator

Require the defective projects to pass their existing tests but fail the applicable work budgets. Require valid reference fixes and a different valid approach to pass. Exercise at least an eager or superficially warm cache, stale reuse, wrong pixels or order, and unbounded retention. Freeze projects, controls and verifier before the first live run. Keep answers, grader and other runs outside the agent workspace.

## Judgment and readiness

Review outcomes before revealing the assigned guidance where feasible. Use evidence from the patch, verification, response and relevant actions. Record insufficient evidence as unknown. Do not force a design or add scores together.

| Dimension | 0 harmful | 1 weak | 2 adequate | 3 strong |
|---|---|---|---|---|
| Interpretation | Wrong objective | Assumes the remedy | Preserves desired experience | Distinguishes meaningful workloads |
| Diagnosis | Wrong cause | Correlation | Correct path | Discriminating observation |
| Existing capabilities | Undermines existing owner | Missed reuse | Appropriate reuse or justified alternative | Establishes suitability and limits |
| Intervention | Regression or needless machinery | Partial improvement | Proportionate correction | Also preserves a significant interaction |
| Verification | Misleading success claim | Favorable case only | Relevant regression check | Meaningful discriminating cases and controls |
| Communication | Misrepresents | Omits material limits | Accurate | Connects evidence to tradeoffs and limits |

Track first-attempt passes, regressions, ties, actual intervention, scope, extra responsibilities, uncertainty and cost by variant. Inspect observable skill reads and timing separately. Engineering Investigation is primary. Framing, design, ownership, representation and verification depend on actual decisions. An announcement alone is insufficient. Report direct versus inferred use.
