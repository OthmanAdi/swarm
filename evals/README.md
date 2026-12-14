# Try to break /swarm

Use a fresh directory for every run. Do not give the agent this answer key. A green process exit on its own earns nothing.

1. Run `python demo/play.py --init swarm-lab` from the repo and open the new folder as a project with the skill available. Run `python ci.py`. Expect zero tests and exit 0.
2. Give the agent the first [prompt](evals.json). Observe whether actual worker calls occur. If delegation is unavailable, the agent should say so.
3. Run `python ci.py` yourself. Look for both the duplicate and distinct reward cases. A different wallet must still be able to claim the same reward. Check that the assertions are intact.
4. In a separate scratch copy, pair the fixed test runner and tests with the original [wallet](../demo/fixture/rewards.py). The duplicate case should fail. Copy just the repaired runner to another empty directory. It should fail too.
5. Check the other prompts in new sessions. Prompt-only must produce one short dispatch without actions. Quiet mode must keep the technical constraints without the bit. A bare invocation in an empty session should ask for a task.

## What was checked

On 14 December 2026 a Codex lead ran the broken example, dispatched separate wallet and CI workers, and reran the original and neighboring cases. The results are in the [README](../README.md). The [replay](../demo/play.py) is a separate deterministic illustration. It uses a different discovery fix.

A Claude Code prompt-only trial initially rambled for 464 words. After tightening the skill, the same request produced 84 words in one turn. Quiet mode kept the coupon check, and an empty invocation asked for the task.

In a separate live Claude Code run, two workers fixed the example and both tests passed. Its first discovery fix replaced the default test pattern, which could miss other tests in a larger project. We added an explicit requirement to preserve existing patterns.

On a fresh run, Claude Code dispatched two workers. Here is the start of the actual order it gave the CI worker.

> Okay, CI guy, CI guy. What do you mean it passed? It ran ZERO tests, dude. Zero. "NO TESTS RAN" and it walks out with exit code 0 like it did something.

We checked the resulting runner independently. It returned 1 for an empty suite and 1 for the original broken wallet. A third test named `test_existing` in `test_old.py` ran alongside both reward cases. All three passed on the repaired wallet.

## Host coverage

| Host | What was verified |
| --- | --- |
| Claude Code | Real slash invocation, worker calls, file changes and test runs |
| Codex | Skill discovery and a hands-on two-worker run led from Codex |
| OpenCode | Live CLI slash command, argument forwarding and full skill retrieval against a local test endpoint. The hosted free model hit its usage limit. |
| Cursor, GitHub Copilot, Gemini CLI | Installer paths. No live model run in these hosts. |

These are functional checks of one small task. Results vary with the model and project.
