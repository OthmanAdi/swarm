![A yelling xQc sends three tiny laptop-carrying robots running. DUDE! SWARM SWARM DUDE!](assets/swarm.png)

# /swarm · xQc mode for Claude Code, Codex and OpenCode

> **“SWARM IT HARDER, MORE AGENTS, MORE EVERYTHING”**<br>
> [xQc's actual prompt, visible in Codex at 0:00](https://www.youtube.com/watch?v=3IQHJRR7Fhw)

Give your coding agent a messy request. One lead tracks your corrections, yells at the workers and checks the build you're about to open.

[Install on skills.sh](https://www.skills.sh/othmanadi/swarm/swarm) · [Download the skill ZIP](https://github.com/OthmanAdi/swarm/releases/latest/download/swarm.zip)

```sh
npx skills add OthmanAdi/swarm --skill swarm
```

```text
/swarm dude I clicked Claim twice and it paid me twice. CI is green. HOW
```

## See it in Claude Code

> Wait wait wait. What do you mean it's green? It ran ZERO tests, dude. Zero.

That's the actual message the lead sent its CI agent. Watch the terminal at **0:10**. At **0:32**, the lead forces an empty run again to check that it fails.

https://github.com/user-attachments/assets/593b506a-1b44-46cb-8581-3d26ef37bc73

[Download the 45-second demo in 1080p](https://github.com/OthmanAdi/swarm/releases/download/v0.3.1/swarm-terminal.mp4) · [English captions](https://github.com/OthmanAdi/swarm/releases/download/v0.3.1/swarm-terminal.srt)

The terminal shows excerpts from a real Claude Code session. We shortened the waits and animated the agents. One fixed the wallet, the other fixed test discovery. The two original tests stayed unchanged.

[Try the broken app](demo/) · [Read the skill](skills/swarm/SKILL.md) · [Watch the clips](CLIPS.md) · [Check a build](skills/swarm/references/review.md)

## Tell it what feels wrong

In [tri’s clip of xQc and Lauren Tan](https://x.com/drahirt/status/2132409581922070632), xQc wants a translator for the technical words he doesn't know. That's what `translate` does. It writes one short prompt and stops.

```text
/swarm translate dude the car's on ice. wait, the drift is sick.
when I let go it just keeps going sideways. keep the drift.
```

> Keep the drift while I'm steering. When I release the stick, check how quickly sideways speed drops. Run the same corner at the same speed with the stick held, then released. Show me that I can straighten out sooner and still hold the original drift.

### ZERG IT

[Another clip from @drahirt](https://x.com/drahirt/status/2132225614715502898) caught xQc turning the intensity up. In this skill `zerg` means challenge the weakest claim with a different test.

```text
/swarm zerg the daily reward survived a double click. try two clients at once.
```

The lead tries the race in a safe test environment, checks the final balance and reports what it could verify. If there is only one client, the multiplayer claim stays open. Saying “zerg it” never authorizes extra spend.

### The spellbook

Type `/swarm spells` for the short version. You can also talk normally.

- **“Don't overcook it.”** Keep the part I like. Fix the one thing I pointed at. If the machine is struggling, ease off on parallel work.
- **“Heckler alert.”** Someone in chat has an idea. Evaluate it before acting on it.
- **“You cooked.”** Protect the thing I just praised when I ask for the next change.
- **“Stop yapping.”** Less commentary. Show the result.

[Where the shorthand came from](CLIPS.md#the-spellbook)

## One chat, even when you change your mind

```text
/swarm plan-only redo the shop. Wait, forget that. Keep the animation.
Kill the glare. I like sound three, just take the edge off.
Oh, also, can I buy with one thumb? Show me a batch before you do the other 30.
```

The lead drops the redesign, protects the animation and gives each change its own check. Remove `plan-only` to let the crew work. If your project already uses [Planning with Files](https://github.com/OthmanAdi/planning-with-files), the lead reuses the active plan. The skill works on its own too.

| Ask your agent | What you get |
| --- | --- |
| `/swarm checkpoint what's ready to play?` | The build, what to try and which claims still need a test. Read-only. |
| `/swarm blind compare these two sounds` | A and B against the same action. Pick before learning who made each. |
| `/swarm quiet fix the transfer bug` | Same checks, plain language. |
| `/swarm solo fix the transfer bug` | One agent handles it. |
| `/swarm prompt-only fix the transfer bug` | One paste-ready dispatch with no edits. |

### “Wait. That's the old crate.”

An agent tests a blue crate. Another worker swaps in a gray one. The filename and size stay the same. Should you trust the first result?

Run `python demo/stale.py` from the clone to see [the optional checker](skills/swarm/scripts/checkpoint.py) flag the changed file and the retest fail. The checker compares selected files before and after a test. The lead still has to verify which version the app actually loaded.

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

**Catch the same false pass in your own project.** The optional [test log checker](skills/swarm/scripts/check_tests.py) rejects zero tests, skipped-only runs and missing named passes in supported Python and Node logs. [See the exact formats and limitations](skills/swarm/references/review.md#did-the-intended-tests-run).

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

The voice stays out of your code, tests and commit messages.

Found a green check that lied to your agent? [Send a minimal reproduction](https://github.com/OthmanAdi/swarm/issues/new). Leave out private code, personal data and secrets.

An unofficial fan project by [OthmanAdi](https://github.com/OthmanAdi). No affiliation with xQc or the coding tool vendors. The sample dialogue is original. [MIT](LICENSE).
