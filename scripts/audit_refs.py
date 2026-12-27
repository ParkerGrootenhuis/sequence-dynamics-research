#!/usr/bin/env python3
"""Report filenames mentioned in reports that are absent from the repository.

Many reports were written against an extracted handoff archive, so they name
programs and certificates that are not in the tree. A mention in a document under
research/<project>/ counts as present only if that project holds a file of that
name (or lists it in a SHA256SUMS or JSON_DIGESTS, meaning it is rebuilt and
hash-checked; a compressed X.xz counts as X);
documents elsewhere are resolved against the whole repository. Those are recorded in
scripts/known_missing.txt as a baseline. This script fails only when a document
gains a NEW missing reference, so the backlog can shrink without blocking work.

Usage:
  python3 scripts/audit_refs.py             check against the baseline
  python3 scripts/audit_refs.py --list      print every missing reference
  python3 scripts/audit_refs.py --update    rewrite the baseline
  python3 scripts/audit_refs.py --all       also count historical documents (see HISTORICAL)

Shrinking the baseline is the goal: each entry removed is one more claim that a
reader can check from a clone alone. Python standard library only.
"""
import argparse
import os
import re
import sys

MENTION = re.compile(r'((?:\.{1,2}/|[A-Za-z0-9_.\-]+/)*[A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:py|cpp|c|sh|json|jsonl|csv|txt|md))\b')
LINK = re.compile(r'\[[^\]]*\]\(([^)\s#:]+)(?:#[^)]*)?\)')
SKIP_DIRS = {".git"}
BASELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "known_missing.txt")

# Historical documents, kept verbatim for provenance. They name the working files of the
# archives they came from, which nobody needs to restore, so their mentions are not counted
# (pass --all to include them). Paths are relative to the repository root; a trailing slash
# means everything under that folder.
HISTORICAL = (
    "research/PROJECT_INDEX.md",                 # original handoff index (marked historical)
    "research/rg/proof_guides/",                 # one-sided RG checkpoint guides 1-40
    "research/difference-and-say/reports/",      # earlier handoff reports the global proof cites
    "research/sporadic-look-and-say/checkpoints-01-19/",   # early working checkpoints
    "research/rg/checkpoint-41/",                # working folders of single checkpoints
    "research/rg/checkpoint-42/",
)


def historical(rel):
    return any(rel == h or (h.endswith("/") and rel.startswith(h)) for h in HISTORICAL)


def scope_of(rel):
    """The folder a document's mentions are resolved in: its project under research/,
    otherwise the whole repository."""
    parts = rel.split("/")
    if len(parts) >= 3 and parts[0] == "research":
        return "/".join(parts[:2])
    return ""


def scan(root, include_historical=False):
    # Filenames present in each scope. A file listed in a SHA256SUMS or JSON_DIGESTS
    # (scripts/json_digest.py) counts as present:
    # it is rebuilt by the project's checks and verified against that hash rather than
    # committed (for example because it is over the data size limit).
    present = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        rel_dir = os.path.relpath(dirpath, root).replace(os.sep, "/")
        rel_dir = "" if rel_dir == "." else rel_dir
        names = set(filenames) | {n[:-3] for n in filenames if n.endswith(".xz")}
        for manifest in ("SHA256SUMS", "JSON_DIGESTS"):
            if manifest not in filenames:
                continue
            for line in open(os.path.join(dirpath, manifest), encoding="utf-8"):
                fields = line.split()
                if len(fields) == 2:
                    names.add(os.path.basename(fields[1].lstrip("*")))
        scope = scope_of(rel_dir + "/x") if rel_dir else ""
        for key in {scope, ""}:
            present.setdefault(key, set()).update(names)

    found, skipped = set(), set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            text = open(path, encoding="utf-8", errors="replace").read()
            rel = os.path.relpath(path, root).replace(os.sep, "/")
            if not include_historical and historical(rel):
                skipped.add(rel)
                continue
            here = present.get(scope_of(rel), set())
            # A link to a file that exists is not a missing mention, even in another project
            # (scripts/audit_links.py checks the links themselves).
            text = LINK.sub(lambda m: "" if os.path.exists(os.path.join(dirpath, m[1])) else m[0], text)
            # A web address may name a file of another repository.
            text = re.sub(r'https?://[^\s)>]+', '', text)
            for match in MENTION.finditer(text):
                mention = match.group(1)
                base = os.path.basename(mention)
                if "/" in mention:
                    # Written with a path: resolve it from the document, then from the root.
                    if any(os.path.exists(os.path.normpath(os.path.join(b, mention)))
                           for b in (os.path.dirname(path), root)):
                        continue
                if base not in here:
                    found.add(f"{rel}: {base}")
    return found, skipped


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
    ap.add_argument("--all", action="store_true", help="also count historical documents")
    args = ap.parse_args()

    found, skipped = scan(os.path.abspath(args.root), include_historical=args.all)
    if skipped:
        print(f"({len(skipped)} historical documents not counted; --all includes them)")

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
