import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
GUARD = ROOT / "skills/swarm/scripts/check_tests.py"
PYTEST = """================ test session starts ================
platform win32 -- Python 3.14.0, pytest-9.0.3
rootdir: my project
collecting ... collected 2 items

test_wallet.py::test_daily PASSED                     [ 50%]
test_wallet.py::test_weekly SKIPPED (test_later)      [100%]

============= 1 passed, 1 skipped in 0.01s =============
"""
TAP = """TAP version 13
# Subtest: claim twice
ok 1 - claim twice
  ---
  duration_ms: 0.21
  type: 'test'
  ...
# Subtest: weekly
ok 2 - weekly # SKIP
1..2
# tests 2
# suites 0
# pass 1
# fail 0
# cancelled 0
# skipped 1
# todo 0
# duration_ms 45.3
"""


class CheckTests(unittest.TestCase):
    def guard(self, text, *flags, code=0, status=0, path="-"):
        result = subprocess.run(
            [sys.executable, GUARD, path, "--exit-code", str(code), *flags],
            input=text.encode("utf-8"), capture_output=True, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        if status == 0:
            self.assertTrue(result.stdout.startswith(b"PASS "))
        elif status == 1:
            self.assertTrue(result.stderr.startswith(b"REJECT "))
        return result.stdout + result.stderr

    def test_real_demo_false_pass_failure_and_fix(self):
        with tempfile.TemporaryDirectory() as temp:
            lab = Path(temp) / "lab with spaces"
            shutil.copytree(ROOT / "demo/fixture", lab)
            log = lab / "captured stderr.log"

            def run_ci(code, status):
                result = subprocess.run(
                    [sys.executable, "ci.py"], cwd=lab, capture_output=True, timeout=10,
                    env={**os.environ, "NO_COLOR": "1", "PYTHONIOENCODING": "utf-8"},
                )
                self.assertEqual(result.returncode, code)
                log.write_bytes(result.stderr)
                return self.guard("", "--expect", "test_double_click_pays_once",
                                  "--expect", "test_different_rewards_both_pay",
                                  path=log, status=status, code=result.returncode)

            self.assertIn(b"zero tests", run_ci(0, 1))
            (lab / "check_rewards.py").rename(lab / "test_rewards.py")
            run_ci(1, 1)
            self.guard(log.read_text(encoding="utf-8"), status=1)  # Wrong exit code cannot hide failure.
            (lab / "rewards.py").write_text(
                "class Wallet:\n"
                "    def __init__(self): self.ids = set()\n"
                "    def claim(self, reward_id): self.ids.add(reward_id)\n"
                "    @property\n"
                "    def coins(self): return len(self.ids) * 10\n"
            )
            self.assertIn(b"2 passed", run_ci(0, 0))

    def test_expect_matches_only_passing_names(self):
        self.guard(PYTEST, "--expect", "test_daily")
        self.guard(TAP, "--expect", "claim twice")
        for log, name in [(PYTEST, "test_weekly"), (PYTEST, "test_later"),
                          (PYTEST, "my project"), (PYTEST, "test_.*"), (TAP, "weekly")]:
            with self.subTest(name=name):
                self.guard(log, "--expect", name, status=1)

    def test_rejects_bad_evidence(self):
        cases = [
            "", "all tests passed", PYTEST + TAP, TAP + TAP, PYTEST + PYTEST,
            PYTEST.replace("1 passed", "2 passed"), PYTEST.replace("PASSED", "FAILED"),
            PYTEST.split("test_weekly")[0], TAP.split("# duration_ms")[0],
            TAP.replace("ok 1", "not ok 1"), TAP.replace("# fail 0", "# fail 1"),
            TAP.replace("1..2", "1..3"), TAP.replace("# SKIP", "# TODO"),
            TAP.replace("weekly", "claim twice"), PYTEST.replace("test_weekly", "test_daily"),
            "test_x (mod.X.test_x) ... skipped 'offline'\n----------\n"
            "Ran 1 test in 0.01s\nOK (skipped=1)\n",
        ]
        for i, log in enumerate(cases):
            with self.subTest(case=i):
                self.guard(log, status=1)
        self.guard(PYTEST, code=1, status=1)
        self.guard(TAP, "--expect", "", status=2)


if __name__ == "__main__":
    unittest.main()
