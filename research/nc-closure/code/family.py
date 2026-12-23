#!/usr/bin/env python3
"""The direction family: six radius-1 rules f = a*p + b*k + c*l + d, each in both output orders.

Usage: python3 research/nc-closure/code/family.py [rule-name ...]   (default: all twelve runs)

Every run starts from the palindromic seed (1,2,1), which is its own mirror image. Reversing the
word turns (a,b,c,d,count-first) into (c,b,a,d,value-first), so mirror pairs must have the same
growth constant; disagreement in closure between mirror partners would point at the method.
Prints one tab-separated line per run. Needs a compiled research/nc4/code/bm.cpp as ./bm in the
working directory (run from a scratch folder). About 30 minutes for all twelve on two cores.
"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seeded

FAMILY = [  # name, weights (p, k, l), d
    ("left-only", (1, 0, 0), 1), ("right-only", (0, 0, 1), 1),
    ("left+self", (1, 1, 0), 0), ("right+self", (0, 1, 1), 0),
    ("blind-sum", (1, 0, 1), 0), ("NC2", (1, 1, 1), 0),
]


def one(job):
    name, w, d, order = job
    nc = seeded.load((1, 2, 1)); t0 = time.time()
    res = nc.run(nc.Rule(w, d, order), "./bm", log=lambda m: None)
    return f"{name}\t{'count-first' if order == 'fv' else 'value-first'}\t{time.time() - t0:.0f}s\t{json.dumps(res)}"


if __name__ == "__main__":
    want = set(sys.argv[1:])
    jobs = [(n, w, d, o) for n, w, d in FAMILY for o in ("fv", "vf") if not want or n in want]
    with ProcessPoolExecutor(max_workers=2) as ex:
        for line in ex.map(one, jobs):
            print(line, flush=True)
