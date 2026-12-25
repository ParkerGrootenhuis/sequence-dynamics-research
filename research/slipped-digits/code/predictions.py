#!/usr/bin/env python3
"""Degrees predicted before they were computed, from the line in neighbourhoods.py.  [Empirical]

Usage: python3 predictions.py > ../data/predictions.txt

Reads the same data files. The line is the one fitted to the 27 slipped rules, unchanged. The saved output is a prediction, so
it must not be regenerated after a degree is known: CI compares it with the program. Standard library only.
"""
import contextlib
import io
import math

with contextlib.redirect_stdout(io.StringIO()):  # that program prints its own tables
    import neighbourhoods as n

MISS = 2.6  # the worst error on the 13 rules not used for the fit
HARD = ["stutter 4 2", "stutter 5 2", "stutter 3 9"]
EASY = ["stutter 6 1", "stutter 7 1", "stutter 8 1"]

print(f"{'rule':12s} {'reach':>6s} {'neighbourhoods':>15s} {'predicted':>10s} {'from':>6s} {'to':>7s}")
for rule in HARD + EASY:
    count = n.neighbourhoods(rule)
    guess = math.exp(n.by_count[1] + n.by_count[0] * math.log(count))
    print(f"{rule:12s} {n.reach[rule]:6.2f} {count:15,.0f} {guess:10,.0f} {guess / MISS:6,.0f} {guess * MISS:7,.0f}")
