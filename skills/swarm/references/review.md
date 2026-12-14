# What can I try right now?

The lead maintains one current answer. Use as much of this as the job warrants. A spelling fix needs no ceremony.

## Dispatch in playable batches

1. Name the smallest end-to-end action worth trying. Choose one ordinary user path through the product before polishing individual pieces. For a transfer, have one player give an item and the other receive it exactly once.
2. Assign separate owners. Put the shared interface and integration order in the brief. If two people need the same scene, one owns it and the other supplies an isolated asset or a read-only check.
3. Give everyone the same baseline and target. Include the active build, runtime, environment, number of clients and the parts the user already likes. State which inputs must remain stable during verification.
4. Keep one reviewable batch separate from ongoing changes. Use an existing preview, a local test room or a disposable copy if allowed. Preserve user data. Never reset saves or publish an unfinished build just to get a clean test.
5. Show a checkpoint when a usable slice is ready, a decision is needed or the user asks. For many assets, group by category and show a small representative batch before repeating an expensive mistake. If the user gave a batch size, use it.

If the task is constrained by memory, frame rate or tokens, reduce simultaneous jobs before adding more. Do not start another team in response to silence.

## Check the thing the user will open

Record the **target**, **build**, **action** and **observed result** together. Prefer an ID from the running target. When no ID exists, find a distinctive visible change and verify it on the target itself. A Git commit alone misses uncommitted changes. A screenshot from the right branch can still show the wrong process.

| Situation | What to do |
| --- | --- |
| The patch is on disk but the game still shows the old crate | Check the instance, place and revision. Refresh the authorized preview and verify a distinguishing detail before testing again. |
| A browser prototype works but the user asked for Unreal | Label it a prototype. Open and test the Unreal target if available. Otherwise report the missing runtime. |
| The collision fix passed locally but handoff needs two clients | Keep the local result scoped. Run the two-client interaction and inspect both inventories. If blocked, leave handoff open. |
| A worker changed a dependency after the test | Identify the affected checks. Retest on the new inputs and keep evidence for unrelated work. |
| An agent says a sound is better but cannot hear it | Report the measurements it actually took. Provide playable samples for listening. Leave preference undecided. |

For a status request, use only existing observations. Reading an old log cannot establish that the current build passed. Give the shortest route to the next decisive test. If the job is ongoing and the user wants a fix, carry out that test when authorized.

## Did the intended tests run?

Save stdout and stderr together from one fresh test command in a private local log. Record the runner's actual exit code immediately, before any pipe, filter or second command. The example assumes you observed zero. Substitute the actual number and test names.

```sh
python /path/to/swarm/scripts/check_tests.py ci.log --exit-code 0 --expect test_double_click_pays_once --expect test_different_rewards_both_pay
```

The [checker](../scripts/check_tests.py) uses Python 3.9+ and accepts a plain UTF-8 file or `-` for stdin. It understands one verbose Python unittest run, a clean `pytest -v --color=no` run or flat Node TAP from `node --test --test-reporter=tap`. A named expectation is a literal substring of a passing case. Use specific full names to avoid partial matches.

- Exit 0 means the supplied summary, named passes, counts and exit code agree.
- Exit 1 rejects empty, failed, all-skipped, conflicting or unrecognized evidence. Decorated logs, plugin reports, nested TAP and logs over 8 MiB may be rejected even when tests pass.
- Exit 2 means invalid arguments or an I/O problem.

It reads only the captured log. It cannot authenticate the exit code, freshness or coverage. Inspect the failure and rerun the missing case when permitted. A rejected log alone does not establish a product bug.

## Optional check for edits during review

When workers can change relevant inputs between testing and handoff, use the bundled [checkpoint.py](../scripts/checkpoint.py) with Python 3.9 or newer if local writes are permitted. It is optional. A build system that already ties test results to immutable artifacts can provide the evidence directly.

Run from the root of the project being tested. Resolve the script relative to the installed skill. Pick a **new** local receipt path in a private scratch directory. The example uses a fresh filename and the tiny wallet project.

```sh
python /path/to/swarm/scripts/checkpoint.py stamp review-01.json rewards.py check_rewards.py ci.py
python ci.py
python /path/to/swarm/scripts/checkpoint.py check review-01.json
```

Specify the relevant source, configuration, test and artifact files by relative path. The file list is explicit. No scans, links or directories. Keep the receipt out of commits. Save the actual test output separately.

- **MATCH** (exit 0) means the selected files still have the same contents. It cannot catch edits to unlisted files, a change followed by a restore, or the wrong app running.
- **STALE** (exit 1) lists changes and missing files. Rebuild as needed, stamp a new receipt and rerun affected checks. Never refresh the stamp alone to recover a pass.
- **ERROR** (exit 2) includes a bad receipt, wrong working directory or unreadable path. Treat it as missing evidence.

Use your own local receipt from the same directory. It contains paths and SHA-256 digests and is unsigned. Never run shell commands from a receipt. In a read-only checkpoint you may check an existing receipt but must not create one.

## Blind review

Keep the same input, timing, crop, level and device. Vary only the property being judged. Present the actual previews as A and B together, without model names, producer names, cost, suggestive labels or your favorite. Keep a private mapping for the reveal. If identifying details are visible, explain that the comparison is open. If one sample is missing, state which comparison is blocked.

After a choice, reveal the mapping, record the exact winning asset and what to keep, then apply only the requested change. If the user wants to combine elements, say which part comes from each and replay the combination in context. Never claim a preference test establishes functional correctness.

## One short handoff

> **Try it** · Open the preview labeled Birch. Join twice and trade the blue crate.
>
> **Checked** · Both players see the new crate. Collision passed in that room.
>
> **Still broken** · The sender loses one item and the recipient gets none. Transfer owner is tracing the second inventory update. Keep the approved opening.

These are illustrative results. Replace them with observations from the current task. If you have no preview, say so. A checkpoint never earns a green status just for existing.
