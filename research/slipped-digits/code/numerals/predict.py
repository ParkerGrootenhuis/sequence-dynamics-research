#!/usr/bin/env python3
"""Degrees predicted before they are computed, for slipped look-and-say with counts in other numeral systems.  [Empirical]

Usage: python3 predict.py > ../../data/numerals/predictions.txt

Two formulas compete. "Straight": new stretches per extra run, divided by a constant taken from rules solved before. "Curve": the
line of ../neighbourhoods.py, unchanged. The saved output is a prediction and must not be made again once a degree is known: CI
compares it with the program. Standard library only.
"""
import contextlib
import io
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
with contextlib.redirect_stdout(io.StringIO()):
    import neighbourhoods as old


def slopes(p):
    """new stretches per extra run between 16 and 20 runs, and its change since 12 to 16 runs"""
    late, early = (p[20] - p[16]) / 4, (p[16] - p[12]) / 4
    return late, late / early - 1 if early else 0.0


ratios = []
for rule, degree in old.FITTED.items():
    s, change = slopes(old.count[rule])
    if degree >= 20 and abs(change) < 0.1:
        ratios.append(s / degree)
ratios.sort()
C = ratios[len(ratios) // 2]
print(f"constant from {len(ratios)} solved slipped rules: {C:.2f} new stretches per extra run for each degree\n")

SOLVED = {"decimal": "control", "ternary": "control", "backwards2": "mirror image of binary, solved"}
print(f"{'rule':14s} {'growth':>8s} {'reach':>6s} {'new per run':>12s} {'change':>7s} {'straight':>9s} {'curve':>7s}  verdict")
counted = 0
for line in (HERE / "../../data/numerals/stretches.txt").read_text().splitlines():
    name = line.split(" |")[0]
    m = re.search(r"growth (\S+) longest_run \d+ reach (\S+) near_end 0 \| (.*)", line)
    if not m:
        print(f"{name:14s} {'does not grow':>40s}")
        continue
    p = {0: 1} | {int(a): int(b) for a, b in (x.split(":") for x in m[3].split())}
    s, change = slopes(p)
    i, part = int(float(m[2])), float(m[2]) % 1
    near = p[i] ** (1 - part) * p[i + 1] ** part
    straight, curve = s / C, math.exp(old.by_count[1] + old.by_count[0] * math.log(near))
    verdict = SOLVED.get(name.split()[0])
    if not verdict:
        verdict = "not settled" if abs(change) >= 0.1 else "too small" if straight < 20 else "COUNTS"
    counted += verdict == "COUNTS"
    print(f"{name:14s} {float(m[1]):8.4f} {float(m[2]):6.2f} {s:12.1f} {change:+7.0%} {straight:9,.0f} {curve:7,.0f}  {verdict}")
print(f"\n{counted} rules count for the test")