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

Choose just the agents you use. Review existing names before confirming. The second command makes the skills available across local projects for your user account. To use the **engineering foundation**, also merge [foundation.md](foundation.md) into your personal instructions once. The installer handles only skill folders.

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

## How to evaluate a skill

Try it on a change you understand. Check the behavior it preserves, what the agent leaves for the next contributor and whether it stops at the requested outcome. The [public exercises](evaluations/README.md) include intentionally flawed starting points and separate grading material. They help examine decisions. They do not establish that a given model improves when using the collection.

## Contribute

Proposals for new areas, including UI design, are welcome. Bring a concrete decision, a plausible mistake and a nearby case where the answer should change. Read [Contributing](CONTRIBUTING.md) and the [authoring guide](docs/authoring.md).

[Research and attribution](research/README.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
