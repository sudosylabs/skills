# Install and use Skills

For personal use, install once for each agent on each computer where you work. One command can target more than one agent. Projects keep their own instructions. A teammate will need their own installation unless the team chooses project scope.

## Choose a scope

| Goal | Use |
|---|---|
| Try one decision on a single assignment | Provide the relevant `SKILL.md` as context. Include its worked case only if helpful. |
| Make skills available across local projects | Use the personal installation below. |
| Share a selection with one team | Install from the team's project root without `--global` and review what will be committed. |
| Run inside a container, remote workspace or hosted service | Use that environment's supported configuration. A personal installation on your laptop may be invisible there. |

## Install the skill folders

**With Node.js and the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).** The tested CLI release was 1.11.0, which declares Node.js 22.20.0 or newer. Review the source and your existing skills for name collisions first. Existing packages with matching names may be replaced or shadowed.

From a checkout or extracted copy of **this** repository, run the following to list the available skills.

```sh
npx skills add . --list
```

For every skill in this checkout in Codex and Claude Code, run the following from the same directory. The wildcard includes any UI packages present alongside the 16 engineering skills.

```sh
npx skills add . --global --agent codex claude-code --skill '*'
```

For just one skill in Codex, use this form instead.

```sh
npx skills add . --global --agent codex --skill abstraction-and-ownership
```

For a **project install**, change into the project that should receive the skills. Replace the sample path with the path to this checkout. Review the installation scope before confirming.

```sh
npx skills add /path/to/skills --agent codex claude-code --skill readable-logic --copy
```

Review the resulting skill directories and lockfile before committing. Local source paths in lockfiles may be machine-specific. For shared updates from GitHub use the actual `OWNER/skills@v1.0.0` source once the tag is available, replacing `OWNER` with the publisher. Keep an exact tag if you want repeatable installations. Omit the tag only when you want the source branch.

**Without Node.js.** Copy the desired directories from `skills/` into the appropriate location in the [agent guide](supported-agents.md). For example, copy the complete `skills/readable-logic/` folder. Its `SKILL.md` and `references/examples.md` must stay together. Copying the outer catalog directory as one package creates the wrong layout.

## Add the optional engineering foundation

The CLI discovers individual packages. It does not merge [foundation.md](../foundation.md) into your instructions. Read the file, then merge its contents once into the personal or project instructions you control. Keep existing instructions, scope boundaries and project terminology. If you already have the foundation, replace only your previous copy. You can also supply it directly for one task.

The foundation is a routing guide for the engineering collection. A partial selection is fine. If you prefer a skill without standing guidance, request it by name.

## Confirm the result

In a fresh local conversation, look for the installed names in your agent's skill list or picker. Try asking the agent to use `readable-logic` to explain a branch whose order matters, without changing code. Check that the answer identifies which input would change the result. Presence in a list establishes discovery alone. Check [agent-specific behavior](supported-agents.md) if the expected names are missing.

## Update or remove

- For CLI installations, inspect `npx skills list --global` and `npx skills check`. Review the scope before using `npx skills update --global` as it may update other skills too. For a pinned release or local source, reinstall the desired packages from the reviewed version.
- To remove one CLI-managed personal skill, use `npx skills remove --global readable-logic` and confirm only the intended agents. Omit the global flag from the relevant project for project installs.
- For manual copies, replace or remove only the packages you installed. Remove only the foundation text you added. A new conversation avoids depending on earlier instructions already in context.

Return to the [catalog](../README.md).
