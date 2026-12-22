#!/usr/bin/env python3
"""Print a SHA-256 digest of the exact content of JSON files.

Usage:  python3 scripts/json_digest.py [--drop-floats] FILE...

Output lines are "<digest>  <file>", the same shape as sha256sum. The digest is
taken over canonical JSON (sorted keys, no whitespace), so formatting does not
matter. With --drop-floats every floating-point number is replaced by null
first. Use it for files whose exact content is integers and words but which
also record a floating-point estimate (for example an eigenvalue from an
iterative solver) that can differ in the last digits between library versions.
Python standard library only.
"""
import hashlib
import json
import sys


def strip(x):
    if isinstance(x, float):
        return None
    if isinstance(x, list):
        return [strip(v) for v in x]
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items()}
    return x


def main(argv):
    drop = "--drop-floats" in argv
    files = [a for a in argv if a != "--drop-floats"]
    if not files:
        print(__doc__, file=sys.stderr)
        return 2
    for name in files:
        with open(name, encoding="utf-8") as fh:
            data = json.load(fh)
        if drop:
            data = strip(data)
        canon = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
        print(f"{hashlib.sha256(canon).hexdigest()}  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
