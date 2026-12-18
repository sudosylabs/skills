# Writing a skill

Start with a decision an agent can get wrong. Explain what makes the mistake tempting, what goes wrong for an actual user or contributor and which fact changes the answer. Preserve the user's explicit choices and leave architecture open where the problem allows it.

## A useful example changes the decision

A developer needs a list of files changed during an editing session. If the available history already contains the records, ordinary filtering may suffice. A checkout with unrelated edits exposes the difference between session activity and outstanding changes. If disclosure must be restricted before the caller sees the history, client filtering cannot establish that guarantee.

The example teaches the reader to locate the actual missing capability. “Always filter on the client” would teach an accident of the example.

## Preserve the guarantee behind the example

When presenting a simpler implementation, identify the guarantees provided by the original and establish where the alternative preserves them. Avoid teaching an improvement through an example that silently removes a difficult responsibility.

Include a nearby case in which retaining the original mechanism is appropriate when that distinction helps prevent an overly broad rule. Explain which fact changes the decision.

Teach the relationships that make a design work, the observations that reveal when it fails and the circumstances that justify a different decision.

## Keep the package independent

- Use `skills/<name>/SKILL.md` with lowercase hyphenated names and a short description of the situation in which the skill helps. In this repository, use two single-line plain-text fields in the frontmatter.
- Put the essential decision and a revealing example in the primary file. Keep longer cases in `references/examples.md` with level-two headings and links from the decision that needs them.
- Use relative links within the package. External sources can support a claim. Keep the instruction understandable without following them.
- Preserve a short path for straightforward work. State when enough evidence exists to proceed or stop. Avoid prescribing a report template or a fixed number of steps.

```markdown
---
name: example-name
description: Choose between two approaches when a particular constraint affects the result.
---

# Example name

Explain the decision, the consequence of a mistake and the evidence that would change the choice.
```

## Shortening a skill

Distinguish repeated wording from repeated judgment. Preserve the instruction that lets an agent recognize an important distinction, even when a worked example demonstrates it elsewhere. Before removing guidance, identify which decisions it influences and whether the skill remains useful independently.

## Review a contribution

Try the case that motivated the proposal and a nearby case where the answer should reverse. Check the source of the expected result independently of the suggested implementation. Ask what unnecessary work the instruction might invite. A change to an existing skill may be sufficient.

See [Contributing](../CONTRIBUTING.md) and [the public scenarios](../evaluations/README.md).
