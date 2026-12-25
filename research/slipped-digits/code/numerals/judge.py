#!/usr/bin/env python3
"""Judges the predictions of PREDICTIONS_2.md by the rules fixed there. Reads predictions.txt, degrees.txt and stretches.txt."""
import math
import pathlib
import re

DATA = pathlib.Path(__file__).resolve().parent / "../../data/numerals"
text = (DATA / "degrees.txt").read_text()
degree = {f"{a} {b}": int(d) for a, b, d in re.findall(r"(\w+), S = (\d)\n.*\n.*\n.*without them (\d+)", text)}
guess = {}
for line in (DATA / "predictions.txt").read_text().splitlines():
    if line.endswith("COUNTS"):
        q = line.split()
        guess[f"{q[0]} {q[1]}"] = [int(q[6].replace(",", "")), int(q[7].replace(",", ""))]
late = {}
for line in (DATA / "stretches.txt").read_text().splitlines():
    p = dict(re.findall(r"(\d+):(\d+)", line))
    if p:
        late[line.split(" |")[0]] = (int(p["40"]) - int(p["24"])) / 16
factor = lambda a, b: max(a / b, b / a)
print(f"{'rule':14s} {'degree':>7s} {'straight':>9s} {'off by':>7s} {'curve':>6s} {'off by':>7s}   new per run at 24-40, per degree")
for r, (s, c) in guess.items():
    d = degree[r]
    print(f"{r:14s} {d:7,d} {s:9,d} {factor(s, d):7.2f} {c:6,d} {factor(c, d):7.2f}   {late[r] / d:.2f}")
typical = []
for i, name in enumerate(("straight", "curve")):
    f = [factor(guess[r][i], degree[r]) for r in guess]
    typical.append(math.exp(math.sqrt(sum(math.log(x) ** 2 for x in f) / len(f))))
    print(f"{name}: solved {len(f)} of {len(guess)}, within a factor of 2: {sum(x <= 2 for x in f)}, typical error {typical[i]:.2f}, worst {max(f):.2f}")
f = [factor(guess[r][0], degree[r]) for r in guess]
print("straight formula:", "PASSED" if sum(x <= 2 for x in f) >= 0.8 * len(f) and typical[0] <= 1.6 else "FAILED")
print("better formula:", "draw" if abs(typical[0] - typical[1]) <= 0.1 else ("straight", "curve")[typical[0] > typical[1]])