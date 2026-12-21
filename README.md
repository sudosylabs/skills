# Skills

Portable skills for coding agents. The first collection helps agents make engineering decisions, write software that other people can change and check their own work.

Suppose two operations both report a successful save. One has written the document to durable storage. The other has queued the filename for a worker. Can a caller delete the original file after either call? That question matters more than whether the two functions have identical signatures.

## Get started

**Try one skill.** Give your agent [Abstraction and Ownership](skills/abstraction-and-ownership/SKILL.md) and a real change to review.

> Follow one operation through this code. Show me a correction that should reach every caller and a change that should stay local. Explain which boundaries you would keep. Leave the files untouched.

**Use them across projects.** Download a release or clone the repository. From its root, list the packages and install the ones you want. These examples use the optional [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add . --list
npx skills add . --global --agent codex claude-code --skill '*'
```

Choose just the agents you use. Review existing names before confirming. The wildcard selects every package in the checkout across collections for your user account. See the installation guide for selecting individual skills. To use the **engineering foundation**, also merge [foundation.md](foundation.md) into your personal instructions once. The installer handles only skill folders.

[Installation, updates and removal](docs/installation.md) · [Agent support](docs/supported-agents.md) · [Design philosophy](docs/philosophy.md)

## Engineering collection

Each skill addresses one decision and includes worked examples. Start with the question that would change what you do. A straightforward task may need no extra skill.

### Engineering judgment

| Skill | Question |
|---|---|
| [problem-framing](skills/problem-framing/SKILL.md) | What outcome does the user need, and which choices are already settled? |
| [engineering-investigation](skills/engineering-investigation/SKILL.md) | What exists, what actually happens, and what explains it? |
| [design-decisions](skills/design-decisions/SKILL.md) | Which intervention, if any, justifies its costs and consequences? |
| [abstraction-and-ownership](skills/abstraction-and-ownership/SKILL.md) | What should change together, what should vary independently and who can enforce each guarantee? |
| [compatibility-and-evolution](skills/compatibility-and-evolution/SKILL.md) | Which existing commitments and consumers constrain how the software can change? |

### Human comprehension

| Skill | Question |
|---|---|
| [concepts-and-vocabulary](skills/concepts-and-vocabulary/SKILL.md) | What does a name lead a reader to expect, and does that expectation hold? |
| [data-representation-and-invariants](skills/data-representation-and-invariants/SKILL.md) | Which distinctions, relationships and valid states must the data preserve? |
| [readable-logic](skills/readable-logic/SKILL.md) | Can a reader follow the rule and predict its results and effects? |
| [traceable-behavior](skills/traceable-behavior/SKILL.md) | Can a contributor follow an operation across components and time, including retries and interruptions? |
| [contracts-and-rationale](skills/contracts-and-rationale/SKILL.md) | Which guarantees, constraints and reasons must remain available to future readers? |
| [explaining-software](skills/explaining-software/SKILL.md) | What does this particular reader need to understand, decide or do? |

### Independent criticism

| Skill | Question |
|---|---|
| [independent-expectations](skills/independent-expectations/SKILL.md) | What establishes the correct result independently of the solution being examined? |
| [counterexamples-and-controls](skills/counterexamples-and-controls/SKILL.md) | Which realistic case would expose a mistake, and what comparison would help interpret it? |
| [verification-quality](skills/verification-quality/SKILL.md) | Can the verification detect the relevant failure and support the claim being made? |
| [independent-review](skills/independent-review/SKILL.md) | Does the work as a whole fulfill its obligations, preserve existing guarantees and justify its consequences? |
| [finding-validation](skills/finding-validation/SKILL.md) | Which parts of an existing criticism are supported, remain applicable and warrant action? |

## UI collection

### Visual Organization

[Perceptual Grouping](skills/perceptual-grouping/SKILL.md) helps assess which elements appear related and what each action seems to affect. Try the [worked examples](skills/perceptual-grouping/references/examples.md) or compare [controlled specimens](skills/perceptual-grouping/references/visual-comparisons.md) with [two complete application views](skills/perceptual-grouping/references/visual-comparisons.md#receiving-preferences).

| Skill | Decision | Visual examples |
| --- | --- | --- |
| [Visual Hierarchy](skills/visual-hierarchy/SKILL.md) | What deserves attention, what should recede and what is competing for emphasis? | [Compare](skills/visual-hierarchy/references/visual-comparisons.md) |
| [Interface Composition](skills/interface-composition/SKILL.md) | How should the major regions relate and use the available space? | [Compare](skills/interface-composition/references/visual-comparisons.md) |
| [Typography](skills/typography/SKILL.md) | How should text support reading, recognition, comparison and visual character? | [Compare](skills/typography/references/visual-comparisons.md) |
| [Spacing and Alignment](skills/spacing-and-alignment/SKILL.md) | Which distances, dimensions, edges and optical relationships need examination, and what establishes them? | [Compare](skills/spacing-and-alignment/references/visual-comparisons.md) |
| [Adaptive Layout](skills/adaptive-layout/SKILL.md) | What must remain understandable and operable as content, text size or available space changes? | [Compare](skills/adaptive-layout/references/visual-comparisons.md) |

### Information and Meaning

| Skill | Decision | Examples |
| --- | --- | --- |
| [Interface Language](skills/interface-language/SKILL.md) | What should someone understand from these words, and which information is already apparent? | [Compare](skills/interface-language/references/specimens.md) |
| [Information Architecture](skills/information-architecture/SKILL.md) | Where would someone expect to find this capability, and how can they discover, reach and revisit it? | [Compare and try](skills/information-architecture/references/specimens.md) |

### Visual Expression

| Skill | Decision | Examples |
| --- | --- | --- |
| [Color and Contrast](skills/color-and-contrast/SKILL.md) | Which color relationships communicate meaning and remain distinguishable in actual use? | [Studies](skills/color-and-contrast/references/specimens.md) |
| [Surfaces and Materials](skills/surfaces-and-materials/SKILL.md) | Which regions should appear attached, separate, elevated or temporary, and how should their surfaces communicate that? | [Studies](skills/surfaces-and-materials/references/specimens.md) |
| [Iconography and Illustration](skills/iconography-and-illustration/SKILL.md) | What should a graphic communicate at the size and in the context where someone encounters it? | [Studies](skills/iconography-and-illustration/references/specimens.md) |
| [Visual Identity](skills/visual-identity/SKILL.md) | What character should the product express, and which qualities should remain recognizable? | [Studies](skills/visual-identity/references/specimens.md) |

### Interaction and Product Behavior

| Skill | Decision | Examples |
| --- | --- | --- |
| [Workflow Design](skills/workflow-design/SKILL.md) | How should someone accomplish the task, which decisions require their involvement and what should they know before acting? | [Try the exercises](skills/workflow-design/references/specimens.md) |
| [Input, Focus and Selection](skills/input-focus-and-selection/SKILL.md) | Which object or environment receives the interaction, and when should it change or commit something? | [Try the exercises](skills/input-focus-and-selection/references/specimens.md) |
| [Feedback and Progress](skills/feedback-and-progress/SKILL.md) | What can someone know about the operation now, and how should feedback, progress and motion communicate change? | [Try the exercises](skills/feedback-and-progress/references/specimens.md) |
| [Error Prevention and Recovery](skills/error-prevention-and-recovery/SKILL.md) | Which mistakes deserve prevention, and what can someone stop, recover, resume or reverse? | [Try the exercises](skills/error-prevention-and-recovery/references/specimens.md) |

### Platform and Implementation

| Skill | Decision | Examples |
| --- | --- | --- |
| [Platform Conventions](skills/platform-conventions/SKILL.md) | Which behavior and capabilities should the product inherit from its operating environment? | [Try the studies](skills/platform-conventions/references/specimens.md) |
| [Accessible Interaction](skills/accessible-interaction/SKILL.md) | How can people perceive, understand, operate and recover the task through different supported methods? | [Try the studies](skills/accessible-interaction/references/specimens.md) |
| [Design Systems](skills/design-systems/SKILL.md) | Which visual and interaction decisions should be reusable, who should enforce them and how should they evolve? | [Try the studies](skills/design-systems/references/specimens.md) |

### Independent UI Criticism

| Skill | Decision | Examples |
| --- | --- | --- |
| [Visual Review](skills/visual-review/SKILL.md) | Does the rendered result achieve the intended visual relationships, character and quality? | [Compare](skills/visual-review/references/specimens.md) |
| [Interaction Review](skills/interaction-review/SKILL.md) | Does the complete interaction fulfill what someone can reasonably expect, including through interruption and recovery? | [Trials](research/README.md#trials-of-the-review-skills) |
| [Accessibility Review](skills/accessibility-review/SKILL.md) | What evidence establishes that the supported accessible experience actually works? | [Try the study](skills/accessibility-review/references/specimens.md) |

The [UI foundation](ui-foundation.md) helps choose among these skills. Each package except Interaction Review carries its own examples. See the authoring notes for [Visual Organization](authoring/ui/README.md), [Information and Meaning](authoring/ui/information-and-meaning.md), [Visual Expression](authoring/ui/visual-expression.md), [Interaction and Product Behavior](authoring/ui/interaction.md), [Platform and Implementation](authoring/ui/platform.md) and [Independent UI Criticism](authoring/ui/review.md) to reproduce the studies.

## How to evaluate a skill

Try it on a change you understand. Check the behavior it preserves, what the agent leaves for the next contributor and whether it stops at the requested outcome. The [public exercises](evaluations/README.md) include intentionally flawed starting points and separate grading material. They help examine decisions. They do not establish that a given model improves when using the collection.

## Contribute

Proposals for new areas are welcome. Bring a concrete decision, a plausible mistake and a nearby case where the answer should change. Read [Contributing](CONTRIBUTING.md) and the [authoring guide](docs/authoring.md).

[Research and attribution](research/README.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
