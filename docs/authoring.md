# Writing a skill

Start with a decision an agent can get wrong. Explain what makes the mistake tempting, what goes wrong for an actual user or contributor and which fact changes the answer. Preserve the user's explicit choices and leave architecture open where the problem allows it.

## A useful example changes the decision

A developer needs a list of files changed during an editing session. If the available history already contains the records, ordinary filtering may suffice. A checkout with unrelated edits exposes the difference between session activity and outstanding changes. If disclosure must be restricted before the caller sees the history, client filtering cannot establish that guarantee.

The example teaches the reader to locate the actual missing capability. “Always filter on the client” would teach an accident of the example.

## Preserve the guarantee behind the example

When presenting a simpler implementation, identify the guarantees provided by the original and establish where the alternative preserves them. Avoid teaching an improvement through an example that silently removes a difficult responsibility.

Include a nearby case in which retaining the original mechanism is appropriate when that distinction helps prevent an overly broad rule. Explain which fact changes the decision.

Teach the relationships that make a design work, the observations that reveal when it fails and the circumstances that justify a different decision.

## Choose evidence appropriate to the design decision

A teaching example should demonstrate the judgment we want an agent to develop. A controlled example should make the relationship understandable, a realistic example should show how that relationship survives competing responsibilities, and a counterexample should establish when the decision should change.

Use a controlled specimen when the relationship is easier to understand by holding other conditions stable. Use a realistic composition when the decision depends on surrounding content, competing priorities or several simultaneous relationships. Use an interaction sequence or implemented example when the distinction depends on change over time.

Establish what each example demonstrates and which properties remain untested. Preserve realistic content and relevant constraints when comparing alternatives.

A controlled comparison may retain an arrangement that a finished product would refine. Identify that distinction when someone could reasonably adopt the specimen as a complete design recommendation.

Examine original visual examples in their rendered form. Check their geometry, content and claimed relationships through evidence capable of exposing an error in the example itself. Include a nearby case where another treatment is appropriate when that helps prevent an overly broad rule.

Keep teaching examples separate from independent evaluations. Captions, explanations, filenames and annotations can reveal the intended answer before someone examines the design.

When a comparison requires examining local detail, provide a usable way to inspect the relevant specimen independently of the complete comparison. Establish that the presentation available to the reader preserves the distinction being taught.

A visual decision should improve the relationship it is intended to serve without silently transferring difficulty to another part of the interface. Examine what becomes easier to recognize, read, compare or operate, and what the change asks the person or a future contributor to accommodate elsewhere.

## Teach how to develop a direction

Teach how to arrive at a credible design as well as how to recognize a design failure. Someone beginning with an empty surface should be able to establish a direction, make concrete decisions and explain why those decisions serve the product.

A numerical choice can be specific to an example while the reasoning behind it remains transferable. Show how dimensions, proportions and typographic relationships were chosen, what constraints they satisfy and what circumstances would change them.

When a design gives more room to one activity, establish where that room came from. Examine which information, capability or flexibility the surrounding regions surrendered and whether they can still fulfill their responsibilities.

A teaching comparison should leave room for more than one well-considered visual direction. Demonstrate how different treatments can satisfy the same obligations, and identify the circumstances in which their respective qualities become valuable.

Keep explanatory framing distinguishable from the interface under examination. A comparison board may use labels, backgrounds, rulers and containers to organize teaching material. Those treatments establish no recommendation for the product being illustrated.

Give readers the viewport and rendering assumptions needed to reproduce a comparison. Check the available width inside the example. If a browser can shrink an advertised column, label its condition or constrain the study. Keep a fixed render available when local font substitution could erase the distinction.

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
