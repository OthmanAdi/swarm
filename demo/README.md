# Two clicks, twenty coins

The daily reward pays ten coins. Double-click **Claim** and you get twenty.
CI still exits successfully. Can your agent explain both bugs?

## Watch the replay

From the repository root, run `python demo/play.py` with Python 3.9 or newer.
The script runs real tests in a temporary directory, applies a scripted fix,
and cleans up its own copy. It makes no network or AI calls.

| What the replay runs | What you should see | Exit |
| --- | --- | --- |
| `python ci.py` | 0 tests discovered | 0 |
| `python -m unittest check_rewards` | 2 tests, 1 failure, 20 coins instead of 10 | 1 |
| `python ci.py` after adding the empty-suite guard | 0 tests discovered | 1 |
| `python ci.py` after fixing discovery and the wallet | 2 tests passed | 0 |

The [CI wrapper](fixture/ci.py) checks only whether any test failed.
Python's default discovery pattern skips `check_rewards.py`. Running the
module by name exposes the duplicate payout.

## Try your agent

With the skill installed, make a fresh challenge from the repository root.
The script refuses to reuse an existing directory.

```sh
python demo/play.py --init swarm-lab
cd swarm-lab
python ci.py
```

Open Claude Code in that directory and paste the prompt below. In Codex,
replace `/swarm` with `$swarm`.

```text
/swarm I double-clicked Claim and got paid twice. CI says it passed.
Fix both problems here. Keep different rewards working and prove the fix.
```

Check the result yourself with `python ci.py`. Both tests should run and pass.
The same reward ID pays once per wallet. Two different IDs still pay twice.
