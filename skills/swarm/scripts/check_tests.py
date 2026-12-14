"""Check one saved, plain UTF-8 test log and its actual process exit code.

Supports verbose unittest, pytest -v --color=no and flat Node --test
--test-reporter=tap. Capture stdout and stderr together. Use - for stdin.
This checks consistency only. A log cannot authenticate its own origin.
Exit 0 for PASS, 1 for rejected evidence, 2 for usage or I/O errors.
"""

import argparse
from pathlib import Path
import re
import stat
import sys


LIMIT = 8 * 1024 * 1024
NUMBER = r"\d+(?:\.\d+)?"


def require(condition, reason="unrecognized, mixed or incomplete output"):
    if not condition:
        raise ValueError(reason)


def fields(pattern, line):
    match = re.fullmatch(pattern, line)
    require(match)
    return match.groups()


def unittest_log(lines):
    require(len(lines) >= 3)
    fields(r"-{10,}", lines[-3])
    total, = fields(rf"Ran (\d+) tests? in {NUMBER}s", lines[-2])
    require(int(total), "zero tests ran")
    skipped, = fields(r"OK(?: \(skipped=(\d+)\))?", lines[-1])
    cases = []
    for line in lines[:-3]:
        name, result = fields(r"(\w+ \([\w.]+\)) \.\.\. (ok|skipped .+)", line)
        cases.append((name, result == "ok"))
    return cases, int(total), int(skipped or 0)


def pytest_log(lines):
    passed, skipped = fields(rf"=+ (\d+) passed(?:, (\d+) skipped)? in {NUMBER}s =+", lines[-1])
    headers = ("platform ", "cachedir: ", "rootdir: ", "configfile: ", "plugins: ", "testpaths: ")
    start = 1
    while start < len(lines) and lines[start].startswith(headers):
        start += 1
    require(start < len(lines) - 1)
    collected, = fields(r"(?:collecting \.\.\. )?collected (\d+) items?", lines[start])
    rows = lines[start + 1:-1]
    require(len(rows) == int(collected), "collection count mismatch")
    cases = []
    for i, row in enumerate(rows, 1):
        name, result, percent = fields(
            r"([^:\[\]]+\.py(?:::\w+)+(?:\[[^\]]+\])?) (PASSED|SKIPPED(?: \(.*\))?) +\[ *(\d+)%\]", row
        )
        require(int(percent) == i * 100 // len(rows), "inconsistent pytest progress")
        cases.append((name, result == "PASSED"))
    return cases, int(passed) + int(skipped or 0), int(skipped or 0)


def tap_log(lines):
    require(len(lines) >= 10)
    plan, = fields(r"1\.\.(\d+)", lines[-9])
    passed, skipped = fields(
        rf"# tests {plan}\n# suites 0\n# pass (\d+)\n# fail 0\n# cancelled 0\n"
        rf"# skipped (\d+)\n# todo 0\n# duration_ms {NUMBER}", "\n".join(lines[-8:])
    )
    require(int(plan) == int(passed) + int(skipped), "inconsistent TAP plan")
    body = "\n".join(lines[1:-9]) + "\n"
    case = re.compile(
        r"# Subtest: ([^#\n]+)\nok (\d+) - \1( # SKIP(?: [^\n]+)?)?\n"
        rf"(?:  ---\n  duration_ms: {NUMBER}\n(?:  type: 'test'\n)?  \.\.\.\n)?"
    )
    cases, offset = [], 0
    while offset < len(body):
        found = case.match(body, offset)
        require(found and found[1].strip() and int(found[2]) == len(cases) + 1)
        cases.append((found[1], not found[3]))
        offset = found.end()
    return cases, int(plan), int(skipped)


def read_log(source):
    if source == "-":
        return sys.stdin.buffer.read(LIMIT + 1)
    path = Path(source)
    require(stat.S_ISREG(path.lstat().st_mode), "expected a regular log file")
    with path.open("rb") as stream:
        return stream.read(LIMIT + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("log", metavar="LOG_OR_-")
    parser.add_argument("--exit-code", type=int, required=True)
    parser.add_argument("--expect", action="append", default=[], help="literal in a passed case name")
    args = parser.parse_args()
    if any(not item.strip() for item in args.expect):
        parser.error("--expect requires a nonempty substring")
    try:
        require(args.exit_code == 0, f"runner exited {args.exit_code}")
        data = read_log(args.log)
        require(len(data) <= LIMIT, "log exceeds 8 MiB")
        text = data.decode("utf-8-sig").replace("\r\n", "\n")
        require(not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", text), "use a plain text log")
        lines = [line for line in text.split("\n") if line]
        require(lines and all(len(line) <= 8192 for line in lines), "empty log or oversized line")
        if lines[0] == "TAP version 13":
            framework, parse = "node-tap", tap_log
        elif re.fullmatch(r"=+ test session starts =+", lines[0]):
            framework, parse = "pytest", pytest_log
        else:
            framework, parse = "unittest", unittest_log
        cases, total, skipped = parse(lines)
        require(len(dict(cases)) == len(cases), "duplicate test names")
        names = [name for name, passed in cases if passed]
        require(len(cases) == total == len(names) + skipped, "conflicting test counts")
        require(names, "no tests passed")
        for expected in args.expect:
            require(any(expected in name for name in names), f"no passing case matching {expected!r}")
        print(f"PASS {framework} | {len(names)} passed, {skipped} skipped")
        return 0
    except ValueError as error:
        print("REJECT", error, file=sys.stderr)
        return 1
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())
