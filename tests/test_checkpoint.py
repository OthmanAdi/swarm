import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/swarm/scripts/checkpoint.py"


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.root = Path(area.name) / "project"
        self.root.mkdir()
        self.receipt = self.root.parent / "receipt.json"
        self.wallet = self.root / "wallet.py"
        self.wallet.write_bytes(b"coins = 10")
        (self.root / "tests").mkdir()
        self.test_file = self.root / "tests" / "test wallet.py"
        self.test_file.write_bytes(b"assert coins == 10")

    def invoke(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], cwd=self.root, timeout=10,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        self.assertEqual(result.returncode, status, result.stdout)
        return result.stdout

    def test_round_trip_and_stable_order(self):
        other = self.root / "second.json"
        out = self.invoke("stamp", self.receipt, "wallet.py", "tests/test wallet.py")
        self.assertIn("STAMPED 2 files", out)
        self.invoke("stamp", other, "tests/test wallet.py", "./wallet.py")
        self.assertEqual(other.read_bytes(), self.receipt.read_bytes())
        self.assertIn("MATCH 2 files", self.invoke("check", self.receipt))

    def test_reports_same_length_change_and_missing_file(self):
        self.invoke("stamp", self.receipt, "wallet.py", "tests/test wallet.py")
        self.wallet.write_bytes(b"coins = 20")
        self.test_file.unlink()
        out = self.invoke("check", self.receipt, status=1)
        self.assertIn("CHANGED wallet.py", out)
        self.assertIn("MISSING tests/test wallet.py", out)
        self.assertIn("STALE", out)

    def test_refuses_overwrite_directory_absolute_path_and_self(self):
        self.receipt.write_bytes(b"keep")
        self.invoke("stamp", self.receipt, "wallet.py", status=2)
        self.assertEqual(self.receipt.read_bytes(), b"keep")
        for item in ("tests", self.wallet, "../receipt.json", "new.json", "absent"):
            self.invoke("stamp", "new.json", item, status=2)
            self.assertFalse((self.root / "new.json").exists())

    def test_malformed_and_wrong_directory(self):
        self.invoke("stamp", self.receipt, "wallet.py")
        self.root = self.root / "tests"
        (self.root / "wallet.py").write_bytes(self.wallet.read_bytes())
        self.invoke("check", self.receipt, status=2)
        for bad in (b"{}", b"[", b"null", b"\xff", b'{"files":[]}'):
            self.receipt.write_bytes(bad)
            self.invoke("check", self.receipt, status=2)

    def test_unsafe_path_even_with_recomputed_hash(self):
        outside = self.root.parent / "outside"
        outside.write_bytes(b"private")
        files = {"../outside": hashlib.sha256(outside.read_bytes()).hexdigest()}
        seed = os.fsencode(os.path.normcase(str(self.root))) + b"\0"
        digest = hashlib.sha256(seed + json.dumps(files).encode("ascii")).hexdigest()
        record = {"files": files, "sha256": digest}
        self.receipt.write_bytes((json.dumps(record, sort_keys=True, indent=2) + "\n").encode())
        out = self.invoke("check", self.receipt, status=2)
        self.assertIn("relative project file", out)

    def test_links_at_stamp_and_after_testing(self):
        self.invoke("stamp", self.receipt, "tests/test wallet.py")
        link = self.root / "tests"
        original = self.root / "original"
        link.rename(original)
        try:
            link.symlink_to(original, target_is_directory=True)
        except OSError as error:
            if getattr(error, "winerror", None) != 1314:
                raise
            # Windows can restrict symlink creation. Exercise a real junction.
            import _winapi
            _winapi.CreateJunction(str(original), str(link))
        self.invoke("stamp", "new.json", "tests/test wallet.py", status=2)
        self.invoke("check", self.receipt, status=2)


if __name__ == "__main__":
    unittest.main()
