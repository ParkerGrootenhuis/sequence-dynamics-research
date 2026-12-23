#!/usr/bin/env python3
"""Certified root counts for the growth polynomials, compared with data/roots.tsv.

Usage: python3 research/algebraic-profile/code/roots_table.py [--write] small|large|NAME...
       (needs g++ with OpenMP, and libgmp-dev; small = degree up to 1757, about 2 minutes on two
        cores; large = the other three, about 25 minutes)

Compiles roots.cpp in a temporary directory, which certifies every count (see its header), and
requires each row to equal the saved one. --write replaces the saved rows instead.
Written for this repository."""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from polynomials import SOURCES, load
TABLE = os.path.join(HERE, "..", "data", "roots.tsv")
COLS = ["name", "degree", "outside", "inside", "real", "real_outside", "rho", "second_modulus"]

args = sys.argv[1:]; write = "--write" in args; args = [a for a in args if a != "--write"]
if not args:
    sys.exit(__doc__)
names = [k for k, v in SOURCES.items() if k in args or ("small" in args) == (v[1] < 2000) and {"small", "large"} & set(args)]
saved = {}
if os.path.exists(TABLE):
    saved = {r.split("\t")[0]: r.rstrip("\n") for r in open(TABLE) if not r.startswith("name")}
bad = 0
with tempfile.TemporaryDirectory() as d:
    exe = os.path.join(d, "roots")
    subprocess.run(["g++", "-O3", "-march=native", "-fopenmp", "-std=c++17", os.path.join(HERE, "roots.cpp"),
                    "-o", exe, "-lgmpxx", "-lgmp"], check=True)
    for k in names:
        H = load(k)
        r = subprocess.run([exe, "768" if len(H) > 1000 else "384"], input=f"{len(H) - 1}\n" + " ".join(map(str, H)) + "\n",
                           capture_output=True, text=True)
        f = dict(re.findall(r"(\w+) (\S+)", r.stdout)); certified = r.returncode == 0 and f.get("certified") == "yes"
        row = "\t".join([k] + [f.get(c, "?") for c in COLS[1:]])
        if write and certified:
            saved[k] = row
        ok = certified and saved.get(k) == row; bad += not ok
        print(("PASS " if ok else "FAIL ") + row.replace("\t", "  "), flush=True)
if write:
    with open(TABLE, "w") as fh:
        fh.write("\t".join(COLS) + "\n" + "".join(saved[k] + "\n" for k in SOURCES if k in saved))
sys.exit(bool(bad))
