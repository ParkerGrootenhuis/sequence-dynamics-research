#!/usr/bin/env python3
"""Compare how far information travels (data/reach.txt) with the degree of the growth constant.  [Empirical]"""
import math
import pathlib
import re

DEGREE = dict(S0=71, S1=1757, S2=13697, S3=618400, selfleft=69, NC1=752, NC2=1533, bsum=7506, bmax=476,
              median=149, range=73, cons=127, reb=28, NC4=8031, NC4b=10895)  # S3 is an estimate


def ranks(v):
    return [sorted(v).index(x) for x in v]


def correlation(x, y):
    a, b = sum(x) / len(x), sum(y) / len(y)
    top = sum((p - a) * (q - b) for p, q in zip(x, y))
    return top / math.sqrt(sum((p - a) ** 2 for p in x) * sum((q - b) ** 2 for q in y))


rows = {}
for line in (pathlib.Path(__file__).resolve().parent.parent / "data" / "reach.txt").read_text().splitlines():
    rows[line.split()[0]] = {k: float(v) for k, v in re.findall(r"(\w+)=([\d.]+)", line)}
for k in sorted(DEGREE, key=DEGREE.get):
    print(f"{k:9s} degree {DEGREE[k]:6d}  reach {rows[k]['total']:5.2f} runs  time {rows[k]['time_mean']:.1f} steps")
for q in ("total", "time_mean", "time_q90"):
    for skip in ((), ("S3",)):
        ks = [k for k in DEGREE if k not in skip]
        r = correlation(ranks([rows[k][q] for k in ks]), ranks([DEGREE[k] for k in ks]))
        print(f"rank correlation of degree with {q}, {len(ks)} rules: {r:.2f}")
for ks in (("S0", "S1", "S2", "S3"), ("S1", "S2", "S3")):
    x, y = [rows[k]["total"] for k in ks], [math.log(DEGREE[k]) for k in ks]
    a, b = sum(x) / len(x), sum(y) / len(y)
    slope = sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x)
    print(f"fit to {' '.join(ks)}: degree times {math.exp(slope):.2f} per run; slip 4 at {math.exp(b + slope * (rows['S4']['total'] - a)):.2g}")
