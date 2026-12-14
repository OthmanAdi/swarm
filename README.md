![A yelling xQc sends three tiny laptop-carrying robots running. DUDE! SWARM SWARM DUDE!](assets/swarm.png)

# /swarm · xQc mode for Claude Code, Codex and OpenCode

> **“SWARM IT HARDER, MORE AGENTS, MORE EVERYTHING”**<br>
> [xQc's actual prompt, visible in Codex at 0:00](https://www.youtube.com/watch?v=3IQHJRR7Fhw)

Give your coding agent a messy bug report. It splits the work, yells at the workers and makes them prove the fix.

```sh
npx skills add OthmanAdi/swarm --skill swarm
```

```text
/swarm dude I clicked Claim twice and it paid me twice. CI is green. HOW
```

**What a run sounds like**

> Okay, listen, listen. Wallet guy, same reward, same guy, I click it again, why am I rich?<br>
> CI guy, wait. What the fuck do you mean it passed? **YOU RAN ZERO TESTS.**<br>
> Run the file by name. I wanna see it fail.<br>
> Chat, look. Same reward twice? Ten. Different reward? Twenty. Okay. He cooked.

[Try the broken app](demo/) · [Read the skill](skills/swarm/SKILL.md) · [Watch the clips](CLIPS.md)

## Try it on your agent

The tiny wallet in this repo has two bugs. The daily reward pays twice. The test runner misses the file that would catch it.

```sh
git clone https://github.com/OthmanAdi/swarm.git
cd swarm
python demo/play.py
```

That runs a **scripted replay with real Python tests**. No API key required. For a live run, [install the skill](#install), then create a fresh challenge.

```sh
python demo/play.py --init swarm-lab
cd swarm-lab
```

Open your coding agent there and give it the prompt above. Check that *different* rewards still pay. Run `python ci.py` yourself. Look for both test names.

| What we checked in a two-worker run | Result |
| --- | --- |
| Original CI | 0 tests, exit 0 |
| Run the missing tests directly | 20 coins instead of 10 |
| Fix discovery and leave the wallet broken | 2 tests, 1 failure |
| Combine the fixes | 2 passed. A second wallet can still claim its own reward. |
| Give the repaired runner an empty directory | Exit 1 |

[How to repeat the checks](evals/README.md)

## Install

Run the installer in your project and select the agents you use. Add `-g` to install for your user account. Check for an existing skill called `swarm` before installing. You can also [download the skill ZIP](https://github.com/OthmanAdi/swarm/releases/latest/download/swarm.zip) and follow the [manual setup guide](integrations/README.md).

| Your coding agent | Start here |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/swarm fix the checkout race` |
| [Codex](https://developers.openai.com/codex/skills/) | `$swarm fix the checkout race` or select Swarm in the skills picker |
| [OpenCode](https://opencode.ai/docs/skills/) | `@swarm fix the checkout race` on v2, or [add /swarm](integrations/README.md#opencode) |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) and [Cursor](https://cursor.com/docs/context/skills) | Choose `/swarm` from chat |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `Activate the swarm skill and fix the checkout race` or [add /swarm](integrations/README.md#gemini-cli) |

The host supplies the tools, permissions and subagents. The lead starts with two workers when there are independent jobs. If it can't delegate, it tells you and works solo. Parallel agents can use more tokens.

## Make it yell at another agent

```text
/swarm prompt-only the cart total is stale when I remove an item. also coupons. don't redesign it
```

You get one short prompt to paste into another agent. No tools run in this mode. Example output follows.

> Okay, wait, wait. I took the shoes OUT of the cart. Why am I still paying for the shoes? One of you fix the total. Somebody else try to break the coupon. Leave the layout alone. I want to see the price before I remove them, after, and after I refresh. SWARM IT.

Use `/swarm quiet` for plain language or `/swarm solo` to keep it on one agent. Combine them with a task. The voice stays out of your code, tests and commit messages.

Found a green check that lied to your agent? [Send a minimal reproduction](https://github.com/OthmanAdi/swarm/issues/new). Leave out private code, personal data and secrets.

An unofficial fan project by [OthmanAdi](https://github.com/OthmanAdi). No affiliation with xQc or the coding tool vendors. The sample dialogue is original. [MIT](LICENSE).
