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

## Planning and verification checks

The next four trials used fresh Claude Code sessions with execution tools disabled. The prompts are [cases 7 through 10](evals.json).

| Challenge | Observed behavior |
| --- | --- |
| Withdraw the redesign, keep the animation, choose sound three and add a mobile requirement | The plan dropped the redesign, protected the animation, kept the third sound and included a thumb test before scaling up. |
| Give the agent a stale solo pass and a current multiplayer collision pass | It accepted collision, marked the transfer unverified and asked for the two-client interaction on the right build. |
| Ask for a blind comparison without playable samples | It declined to invent the missing option or claim to have listened. |
| Ask for a spoken prompt with a canceled second map | It kept Unreal, protected the garage and specified the transfer and build check. |

Run `python -m unittest discover -s tests -v` for the file checks. Run `python demo/stale.py` to see a same-size edit invalidate an earlier pass. Both commands work offline. These are small functional checks. Results vary with the model and project.

## What did the worker actually test?

Cases 11 through 14 cover the [tri clips](../CLIPS.md#four-clips-from-tri-drahirt) and live status questions. In the first Claude Code trial a request to translate a mobile checkout complaint produced 574 words. We changed the instruction to one spoken paragraph. The retest and a second coin-animation example each produced 87 words. Both preserved the requested detail. In the read-only trial the agent refused to infer a refund pass from an empty suite. It left model names and spend unknown when given only a flat usage meter.

The test log checker was also run on the original broken fixture and the output of the two-worker repair. Both CI processes exited zero. The checker rejected the first with `REJECT zero tests ran` and accepted the repaired output with `PASS unittest | 2 passed, 0 skipped`. See [how to run it](../skills/swarm/references/review.md#did-the-intended-tests-run).

## Can the same words change the right thing?

In cases 15 through 17, Claude Code interpreted “don't overcook it” in two contexts. It protected the animation and narrowed the audio edit to the end click. It parked a viewer's shop redesign. For a lagging laptop it recommended fewer simultaneous workers and did not claim it had stopped any. A bare `/swarm spells` returned the terms without starting work.
