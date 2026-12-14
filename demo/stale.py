"""Show how a passing result goes stale while another worker is still editing."""

from pathlib import Path
import subprocess
import sys
import tempfile


CHECKER = Path(__file__).resolve().parents[1] / "skills/swarm/scripts/checkpoint.py"


def run(root, command, status, expected):
    result = subprocess.run(
        [sys.executable, *command], cwd=root, text=True, timeout=15,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if result.returncode != status or expected not in result.stdout:
        raise SystemExit(f"Unexpected result from {command}\n{result.stdout}")
    print(expected, f"(exit {status})")


def main():
    print("Scripted replay. Two local builds and one very short memory.")
    with tempfile.TemporaryDirectory(prefix="swarm-review-") as directory:
        root = Path(directory)
        preview = root / "preview.txt"
        preview.write_text("blue crate")
        (root / "test_preview.py").write_text(
            "from pathlib import Path\n"
            "import unittest\n"
            "class Preview(unittest.TestCase):\n"
            "    def test_new_crate(self):\n"
            "        self.assertEqual(Path('preview.txt').read_text(), 'blue crate')\n"
        )
        test = ["-m", "unittest", "-v", "test_preview"]
        stamp = [CHECKER, "stamp", "review.json", "preview.txt", "test_preview.py"]
        check = [CHECKER, "check", "review.json"]
        run(root, stamp, 0, "STAMPED 2 files")
        run(root, test, 0, "test_new_crate")
        run(root, check, 0, "MATCH 2 files")
        print("Another worker replaced the preview. Same filename. Same length.")
        preview.write_text("gray crate")
        run(root, check, 1, "CHANGED preview.txt")
        print("WAIT. THAT'S THE OLD CRATE. RUN IT AGAIN.")
        run(root, test, 1, "'gray crate' != 'blue crate'")
        print("The old pass belonged to a different preview. Replay complete.")


if __name__ == "__main__":
    main()
