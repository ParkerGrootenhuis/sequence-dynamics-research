#!/usr/bin/env python3
"""Check that every relative Markdown link in the repository resolves.

Usage:  python3 scripts/audit_links.py [--root DIR]

Exits non-zero if any relative link points at a path that does not exist.
External links (http, https, mailto) and pure anchors are not checked.
Python standard library only.
"""
import argparse
import os
import re
import sys

LINK = re.compile(r'\[(?:[^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
SKIP_DIRS = {".git"}


def repo_root(start):
    return os.path.abspath(start)


def markdown_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in sorted(filenames):
            if name.endswith(".md"):
                yield os.path.join(dirpath, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(os.path.dirname(__file__), ".."))
    args = ap.parse_args()
    root = repo_root(args.root)

    broken = []
    checked = 0
    for path in markdown_files(root):
        text = open(path, encoding="utf-8", errors="replace").read()
        for match in LINK.finditer(text):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            checked += 1
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                broken.append((os.path.relpath(path, root), match.group(1)))

    print(f"checked {checked} relative links")
    if broken:
        print(f"\n{len(broken)} broken:")
        for source, target in broken:
            print(f"  {source} -> {target}")
        return 1
    print("all relative links resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
