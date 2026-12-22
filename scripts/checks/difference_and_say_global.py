#!/usr/bin/env python3
"""Run the global-bound verifiers for Difference-and-Say in their original working-tree layout.

Usage:  python3 scripts/checks/difference_and_say_global.py [--keep]

The seventeen verifiers in research/difference-and-say/code/ that establish the global upper bound
came from several nested handoff archives. They are committed byte-identical, and they expect the
layout they were written in: their own folder, with the core grammar in prior/core/ and the
continuation graph at continuation/graph.json. This script rebuilds that layout in a temporary
directory from the committed files (decompressing data/global/**/*.xz), runs every verifier
unmodified in dependency order, and requires:

  * each verifier to exit 0 and print exactly its archived log (data/global/logs/), apart from
    the wall-clock field "seconds N" in the event-map log;
  * prior/core/graph30000.json to match data/SHA256SUMS, the hash that the `core` check
    requires of the grammar it rebuilds, tying this stored copy to the regenerated one;
  * no input file to be changed by the run. Verifiers that rewrite a result file (the event map
    rewrites event_map_result.json) must reproduce it byte for byte.

Written for this repository, not taken from an archive. Standard library, but verify_emission_closure.py
needs networkx (pinned in scripts/requirements-checks.txt).
--keep leaves the temporary directory in place and prints its path.
--only NAME runs just that verifier (for debugging; the full run is the check).
"""
import hashlib
import lzma
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.normpath(os.path.join(HERE, "..", "..", "research", "difference-and-say"))
CODE, DATA = os.path.join(PROJECT, "code"), os.path.join(PROJECT, "data")
GLOBAL = os.path.join(DATA, "global")

# Dependency order; each entry: verifier, arguments, archived log.
VERIFIERS = [
    ("verify_permanent_anchor.py", [], "permanent_anchor_verified.log"),
    ("verify_pruned_extension.py", [], "pruned_verified.log"),
    ("verify_continuation.py", [], "continuation_verified.log"),
    ("verify_parity.py", [], "parity_verified.log"),
    ("verify_frontier_reduction.py", [], "frontier_verified.log"),
    ("verify_event_map.py", ["100000"], "event_map_verified.log"),
    ("verify_bounded_event_closure.py", [], "bounded_event_closure_verified.log"),
    ("verify_emission_closure.py", [], "emission_closure_verified.log"),
    ("verify_symbolic_corridor.py", [], "symbolic_corridor_verified.log"),
    ("verify_unbounded_reset.py", [], "unbounded_reset_verified.log"),
    ("verify_nested_anchor.py", [], "nested_anchor_verified.log"),
    ("verify_corridor_signal_closure.py", [], "corridor_signal_verified.log"),
    ("verify_prefix_new.py", [], "prefix_new_verified.log"),
    ("verify_contraction.py", [], "contraction_verified.log"),
    ("verify_terminal_prefix.py", [], "terminal_prefix_verified.log"),
    ("verify_block_transfer.py", [], "block_transfer_verified.log"),
    ("verify_terminal_bootstrap.py", [], "terminal_bootstrap_verified.log"),
]
CORE_MODULES = ["grammar_reference.py", "anchor.py", "search.py"]
TIMING = re.compile(rb" seconds [0-9.]+$", re.M)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def build(work):
    for name, _, _ in VERIFIERS:
        shutil.copyfile(os.path.join(CODE, name), os.path.join(work, name))
    core = os.path.join(work, "prior", "core")
    os.makedirs(core)
    for name in CORE_MODULES:
        shutil.copyfile(os.path.join(CODE, name), os.path.join(core, name))
    shutil.copyfile(os.path.join(DATA, "core_certificate.json"), os.path.join(core, "core_certificate.json"))
    count = 0
    for dirpath, dirnames, filenames in os.walk(GLOBAL):
        dirnames[:] = [d for d in dirnames if d != "logs"]
        rel = os.path.relpath(dirpath, GLOBAL)
        target_dir = os.path.normpath(os.path.join(work, rel))
        os.makedirs(target_dir, exist_ok=True)
        for name in filenames:
            src = os.path.join(dirpath, name)
            if name.endswith(".xz"):
                with open(src, "rb") as fh, open(os.path.join(target_dir, name[:-3]), "wb") as out:
                    out.write(lzma.decompress(fh.read()))
            else:
                shutil.copyfile(src, os.path.join(target_dir, name))
            count += 1
    return count


def main():
    keep = "--keep" in sys.argv[1:]
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    work = tempfile.mkdtemp(prefix="ds-global-")
    failures = []
    try:
        n = build(work)
        print(f"rebuilt working tree: {len(VERIFIERS)} verifiers, {n} data files")

        expected = {}
        for line in open(os.path.join(DATA, "SHA256SUMS"), encoding="utf-8"):
            digest, name = line.split()
            expected[name.lstrip("*")] = digest
        got = sha256(os.path.join(work, "prior", "core", "graph30000.json"))
        if got == expected["graph30000.json"]:
            print("PASS prior/core/graph30000.json matches data/SHA256SUMS")
        else:
            failures.append("graph30000.json hash")
            print("FAIL prior/core/graph30000.json does not match data/SHA256SUMS")

        before = {}
        for dirpath, _, filenames in os.walk(work):
            for name in filenames:
                p = os.path.join(dirpath, name)
                before[os.path.relpath(p, work)] = sha256(p)

        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for name, args, log in VERIFIERS:
            if only and name != only:
                continue
            start = time.time()
            proc = subprocess.run([sys.executable, name, *args], cwd=work, env=env,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            took = time.time() - start
            want = open(os.path.join(GLOBAL, "logs", log), "rb").read()
            same = TIMING.sub(b"", proc.stdout) == TIMING.sub(b"", want)
            if proc.returncode == 0 and same:
                print(f"PASS {name}{(' ' + ' '.join(args)) if args else ''}: output equals logs/{log} ({took:.0f} s)")
            else:
                failures.append(name)
                why = f"exit {proc.returncode}" if proc.returncode else f"output differs from logs/{log}"
                print(f"FAIL {name}: {why} ({took:.0f} s)")
                tail = (proc.stdout + proc.stderr).decode(errors="replace").strip().splitlines()[-8:]
                for line in tail:
                    print("    " + line[:200])
            sys.stdout.flush()

        changed = []
        for rel, digest in before.items():
            p = os.path.join(work, rel)
            if not os.path.exists(p) or sha256(p) != digest:
                changed.append(rel)
        if changed:
            failures.append("inputs changed")
            print("FAIL the run changed: " + ", ".join(sorted(changed)))
        else:
            print(f"PASS no input changed ({len(before)} files, including rewritten results)")
    finally:
        if keep:
            print(f"working tree kept at {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)

    if failures:
        print(f"\n{len(failures)} failure(s): {', '.join(failures)}")
        return 1
    print("\nthe selected verifier reproduces its archived results" if only
          else f"\nall {len(VERIFIERS)} global-bound verifiers reproduce their archived results")
    return 0


if __name__ == "__main__":
    sys.exit(main())
