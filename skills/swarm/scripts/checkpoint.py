"""Stamp explicit project files before testing. Check them again at handoff.

Exit 0 for STAMPED or MATCH, 1 for STALE, 2 for invalid input or I/O errors.
Matching bytes do not prove that tests passed or that the file list is complete.
Receipts are local and unsigned. Anyone able to replace one can make a new stamp.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys


MAX_RECEIPT = 1024 * 1024


def project_path(name, receipt):
    path = Path(name)
    if (path.anchor or not path.parts or ".." in path.parts or ":" in name
            or any(c in name for c in "\r\n\0") or path.absolute() == receipt):
        raise ValueError(f"expected a relative project file, got {name!r}")
    if os.name == "nt" and any(
        (os.path.isreserved(part) if hasattr(os.path, "isreserved") else Path(part).is_reserved())
        or part.endswith((" ", ".")) for part in path.parts
    ):
        raise ValueError(f"invalid Windows path {name!r}")
    return path


def regular(path):
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode)
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"link or reparse point {str(path)!r}")
    return stat.S_ISREG(info.st_mode)


def digest(path):
    for parent in reversed(path.parents):
        regular(parent)  # Reject linked directories before following their children.
    if not regular(path):
        raise ValueError(f"expected a regular file {str(path)!r}")
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def snapshot(files):
    root = os.fsencode(os.path.normcase(os.getcwd()))
    payload = json.dumps(files, sort_keys=True).encode("ascii")
    signature = hashlib.sha256(root + b"\0" + payload).hexdigest()
    return {"files": files, "sha256": signature}


def encode(record):
    return (json.dumps(record, sort_keys=True, indent=2) + "\n").encode("ascii")


def stamp(receipt, names):
    paths = [project_path(name, receipt) for name in names]
    if len(set(paths)) != len(paths):
        raise ValueError("duplicate input files")
    record = snapshot({path.as_posix(): digest(path) for path in paths})
    data = encode(record)
    if len(data) > MAX_RECEIPT:
        raise ValueError("receipt exceeds 1 MiB")
    with receipt.open("xb") as stream:
        stream.write(data)
    print("STAMPED", len(paths), "files", record["sha256"])


def check(receipt):
    if not regular(receipt):
        raise ValueError("expected a regular receipt file")
    with receipt.open("rb") as stream:
        data = stream.read(MAX_RECEIPT + 1)
    if len(data) > MAX_RECEIPT:
        raise ValueError("receipt exceeds 1 MiB")
    record = json.loads(data.decode("ascii"))
    files = record.get("files") if isinstance(record, dict) else None
    if (not isinstance(files, dict) or not files
            or any(not isinstance(d, str) or not re.fullmatch("[0-9a-f]{64}", d)
                   for d in files.values())
            or data != encode(snapshot(files))):
        raise ValueError("invalid receipt or different working directory")
    paths = [project_path(name, receipt) for name in files]
    if len(set(paths)) != len(paths) or [p.as_posix() for p in paths] != list(files):
        raise ValueError("invalid receipt paths")
    stale = False
    for path in paths:
        try:
            if digest(path) == files[path.as_posix()]:
                continue
            print("CHANGED", path.as_posix())
        except (FileNotFoundError, NotADirectoryError):
            print("MISSING", path.as_posix())
        stale = True
    if stale:
        print("STALE")
        return 1
    print("MATCH", len(files), "files", record["sha256"])
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("stamp", help="create a new receipt before testing")
    create.add_argument("receipt", metavar="RECEIPT")
    create.add_argument("files", metavar="FILE", nargs="+")
    verify = commands.add_parser("check", help="compare from the same directory at handoff")
    verify.add_argument("receipt", metavar="RECEIPT")
    args = parser.parse_args()
    try:
        receipt = Path(os.path.abspath(args.receipt))
        if args.action == "stamp":
            stamp(receipt, args.files)
            return 0
        return check(receipt)
    except (OSError, ValueError, RecursionError) as error:
        print("ERROR", error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
