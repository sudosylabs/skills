# Agent support

The shared format is a folder with a Markdown entry point, a name and a description. The first collection uses optional examples within each package. Agents differ in discovery, selection, context budgets and instruction precedence.

## Local defaults

| Agent | Personal skills | Project skills | Personal instructions | Project instructions |
|---|---|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` | `~/.codex/AGENTS.md` | `AGENTS.md` |
| Claude Code, including local sessions in Claude Desktop's Code tab | `~/.claude/skills/` | `.claude/skills/` | `~/.claude/CLAUDE.md` | `CLAUDE.md` |

These are default locations. Check custom configuration roots, existing overrides and organization policy. Use personal scope to avoid adding files in every repository. Keep the guidance out of shared projects unless the team intends to adopt it.

### Codex

Codex can discover both personal and repository skills. Use the skill picker where available. In the CLI or IDE, an explicit request can use `$problem-framing`. If a newly installed skill does not appear, restart the client. A nonempty global `AGENTS.override.md` takes precedence over the normal global file. Check the effective instructions before editing either.

[OpenAI skill guide](https://developers.openai.com/codex/skills/) · [Instruction precedence](https://developers.openai.com/codex/guides/agents-md/)

### Claude Code

Use the slash-command picker to look for an installed skill such as `/problem-framing`. Check for matching names in account, user and project skills. An existing project can rely on `AGENTS.md` discovery. Adding a project `CLAUDE.md` may change which instructions load. Prefer the personal file when adding personal preferences. Local Code, SSH, cloud and Cowork sessions have different sources.

[Anthropic skill guide](https://code.claude.com/docs/en/skills) · [Instruction discovery](https://code.claude.com/docs/en/memory) · [Desktop reference](https://code.claude.com/docs/en/desktop)

### Other agents

Use a documented skill directory if your agent accepts this format. Otherwise provide [the foundation](../foundation.md) and a relevant skill as context. Copy the specific example into the conversation if the agent cannot resolve the package link. You can also use the questions as a human reviewer.

## What has been checked

The release checks cover package structure, local links and installation into disposable project directories for the Codex and Claude Code targets. They do not establish that a specific desktop version, account or model will select a skill, receive its full text or produce better work. See [installation](installation.md) and [evaluation](../evaluations/README.md).
