# Use /swarm in your coding agent

The [skill](../skills/swarm/SKILL.md) contains the instructions and Codex metadata. No runtime service, hooks or model keys are bundled. Keep your existing permissions. If another project already owns the same skill or command name, install this in a fresh project first.

## Install for several agents

From your target project, choose the agents you want. This example selects all six.

```sh
npx skills add OthmanAdi/swarm --skill swarm -a claude-code -a codex -a opencode -a cursor -a github-copilot -a gemini-cli
```

Alternatively, copy the **whole** `skills/swarm` directory from this repository or the `swarm` folder in the release ZIP into your project's `.agents/skills/` directory, or `.claude/skills/` for Claude Code. The result should end in `skills/swarm/SKILL.md`. Start a new session. For a user install, put the same folder under `~/.agents/skills/` or `~/.claude/skills/`.

## Claude Code

Type `/swarm` followed by the task. For [command-only loading](https://code.claude.com/docs/en/skills), set `disable-model-invocation: true` in your Claude-specific copy of the YAML frontmatter. The shared version uses the portable Agent Skills fields.

## Codex

Type `$swarm` or choose **Swarm** from the [skills picker](https://developers.openai.com/codex/skills/). If a plugin namespace appears, choose the entry whose file ends in `swarm/SKILL.md`. Keep the bundled `agents/openai.yaml` alongside the skill.

## OpenCode

[OpenCode v2](https://opencode.ai/docs/skills/) accepts `@swarm`. To add a literal `/swarm` command, install the skill first and copy [swarm.md](opencode/swarm.md) into `.opencode/commands/` in your project or `~/.config/opencode/commands/` for your user. Create the directory if needed. Start a new session and try `/swarm prompt-only fix the build`. The [command](https://opencode.ai/docs/commands/) passes the task to the skill.

## Gemini CLI

Run `/skills reload` and ask Gemini to activate the swarm skill for your task. Confirm activation if prompted. For a [custom slash command](https://geminicli.com/docs/cli/custom-commands/), copy [swarm.toml](gemini/swarm.toml) into your project's `.gemini/commands/` directory, then restart Gemini CLI.

## Cursor and GitHub Copilot

Use the slash menu in [Cursor](https://cursor.com/docs/context/skills) or [VS Code chat](https://code.visualstudio.com/docs/agent-customization/agent-skills). In [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills), check installed skills with `/skills` and request the swarm skill explicitly.

## Other agents

For a tool without a skill loader, paste the Markdown below the frontmatter of [SKILL.md](../skills/swarm/SKILL.md), followed by your task. The host needs its own delegation tool to launch workers. For a single agent, use `solo`.
