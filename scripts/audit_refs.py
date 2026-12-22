#!/usr/bin/env python3
"""Report filenames mentioned in reports that are absent from the repository.

Many reports were written against an extracted handoff archive, so they name
programs and certificates that are not in the tree. Those are recorded in
scripts/known_missing.txt as a baseline. This script fails only when a document
gains a NEW missing reference, so the backlog can shrink without blocking work.

Usage:
  python3 scripts/audit_refs.py             check against the baseline
  python3 scripts/audit_refs.py --list      print every missing reference
  python3 scripts/audit_refs.py --update    rewrite the baseline

Shrinking the baseline is the goal: each entry removed is one more claim that a
reader can check from a clone alone. Python standard library only.
"""
import argparse
import os
import re
import sys

MENTION = re.compile(r'\b([A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:py|cpp|c|sh|json|jsonl|csv|txt|md))\b')
SKIP_DIRS = {".git"}
BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "known_missing.txt")


def scan(root):
    present = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        present.update(filenames)

    found = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            text = open(path, encoding="utf-8", errors="replace").read()
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            for match in MENTION.finditer(text):
                base = os.path.basename(match.group(1))
                if base not in present:
                    found.add(f"{rel}: {base}")
    return found


def read_baseline():
    if not os.path.exists(BASELINE):
        return set()
    out = set()
    for line in open(BASELINE, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            out.add(line)
    return out


def write_baseline(entries):
    with open(BASELINE, "w", encoding="utf-8") as fh:
        fh.write(
            "# Files named in reports but absent from the repository.\n"
            "# Regenerate with: python3 scripts/audit_refs.py --update\n"
            "# Each line is  <document>: <missing filename>.\n"
            "# Shrinking this list is a goal, not a chore: see README 'Reproducing results'.\n"
        )
        for entry in sorted(entries):
            fh.write(entry + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--update", action="store_true")
    args = ap.parse_args()

    found = scan(os.path.abspath(args.root))

    if args.list:
        for entry in sorted(found):
            print(entry)
        print(f"\n{len(found)} missing references")
        return 0

    if args.update:
        write_baseline(found)
        print(f"baseline updated: {len(found)} missing references")
        return 0

    baseline = read_baseline()
    new = found - baseline
    fixed = baseline - found

    print(f"{len(found)} missing references ({len(baseline)} in baseline)")
    if fixed:
        print(f"\n{len(fixed)} now resolved - run --update to shrink the baseline:")
        for entry in sorted(fixed):
            print(f"  + {entry}")
    if new:
        print(f"\n{len(new)} NEW missing references:")
        for entry in sorted(new):
            print(f"  - {entry}")
        return 1
    print("no new missing references")
    return 0


if __name__ == "__main__":
    sys.exit(main())
