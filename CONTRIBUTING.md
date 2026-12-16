# Contributing to Skills

Start with the decision an agent got wrong. A short issue with a reproducible example is useful even without a patch. Remove private data, project identifiers, credentials and conversation history. Use a constructed case when the original cannot be shared.

## Change an existing skill

Explain what the agent did, which fact should have changed its decision and how the revised text helps it notice that fact. Include a nearby case where the proposed advice would be harmful if applied automatically. Keep useful existing alternatives and state what you did and did not verify.

## Propose a new skill

A new skill should own a recurring decision that the existing collection cannot teach clearly. Explain how an agent would distinguish it from neighboring skills. For a new area such as UI design, include a real user task, the relevant interaction and a way to evaluate the result. A preferred screenshot alone rarely establishes whether a workflow succeeds.

Follow the [authoring guide](docs/authoring.md). Keep each package under `skills/<name>/`. Update the README catalog. Add a routing question to [the engineering foundation](foundation.md) only for an engineering skill that belongs there. Independent collections can be listed under their own heading.

## Check the change

Run `python3 scripts/validate.py` from the repository root with Python 3.10 or newer. Stage any new files first. The script reads Git’s tracked file list and checks the working copies using only the Python standard library. Check the rendered Markdown and try the changed instruction against a relevant example. The local validator and CI check structure and links. Human review decides whether the guidance improves a decision.

No particular agent, model, subscription or operating system is required. Describe any tool or version your observation depends on. Keep exercises and grading material separate as described in [Evaluations](evaluations/README.md).

## Attribution

Submit only material you have the right to contribute under the [MIT license](LICENSE). Link to original work in the [research notes](research/README.md), explain what you adapted and include any required notices. Do not copy third-party manuals or private transcripts. Contributions are intended to be distributed under this repository's license.
