"""Replay the double-claim bug or create a fresh challenge for a coding agent."""

import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile


FIXTURE = Path(__file__).resolve().parent / "fixture"


def create_lab(folder):
    folder.mkdir()  # Even an existing empty directory belongs to the user.
    for name in ("ci.py", "rewards.py", "check_rewards.py"):
        with (folder / name).open("xb") as target:
            target.write((FIXTURE / name).read_bytes())


def run(folder, args, expected_exit, expected_count, *evidence):
    proc = subprocess.run(
        [sys.executable, *args], cwd=folder, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, text=True, timeout=15,
    )
    output = proc.stdout
    counts = re.findall(r"\bRan (\d+) tests?\b", output)
    if (proc.returncode != expected_exit or counts != [str(expected_count)]
            or any(item not in output for item in evidence)):
        raise SystemExit(f"Unexpected result from {args} (exit {proc.returncode})\n{output}")

    print(f"$ python {' '.join(args)}")
    for line in output.splitlines():
        if line.startswith(("Ran ", "AssertionError:", "test_", "FAILED", "OK")):
            print(f"  {line}")
    print(f"  exit {proc.returncode}\n")


def replay(folder):
    create_lab(folder)
    print("/swarm  |  Scripted replay, real Python tests, no AI calls.\n")
    run(folder, ["ci.py"], 0, 0)
    print("DUDE. WHAT DO YOU MEAN IT PASSED? YOU RAN ZERO TESTS.")
    run(folder, ["-m", "unittest", "check_rewards"], 1, 2,
        "test_double_click_pays_once", "AssertionError: 20 != 10", "FAILED (failures=1)")

    print("Okay, wait. Keep the two rewards. Kill the double payout.")
    ci = folder / "ci.py"
    ci.write_text(ci.read_text().replace(
        "if result.wasSuccessful()", "if result.testsRun and result.wasSuccessful()"
    ))
    print("First, make empty CI fail.")
    run(folder, ["ci.py"], 1, 0)

    (folder / "check_rewards.py").rename(folder / "test_rewards.py")
    wallet = folder / "rewards.py"
    wallet.write_text(wallet.read_text().replace(
        "self.coins = 0", "self.coins = 0\n        self.claimed = set()"
    ).replace(
        "self.coins += 10",
        "if reward_id not in self.claimed:\n"
        "            self.claimed.add(reward_id)\n"
        "            self.coins += 10",
    ))
    print("Now discover the tests and pay once per reward ID.")
    run(folder, ["ci.py"], 0, 2, "test_double_click_pays_once",
        "test_different_rewards_both_pay", "\nOK\n")
    print("CHAT. Double click, 10 coins. Two rewards, 20. NOW IT PASSED.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init", type=Path, metavar="NEW_DIR",
                        help="leave an unfixed challenge in a new directory")
    args = parser.parse_args()
    if args.init is not None:
        try:
            create_lab(args.init)
        except FileExistsError:
            parser.error(f"{args.init} already exists. Choose a new directory.")
        except OSError as exc:
            parser.error(str(exc))
        print(f"Unfixed challenge created in {args.init}. Run python ci.py there.")
        return
    with tempfile.TemporaryDirectory(prefix="swarm-") as tmp:
        replay(Path(tmp) / "lab")


if __name__ == "__main__":
    main()
