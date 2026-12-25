#!/usr/bin/env python3
"""Do the neighbourhoods of the size of the reach predict the degree?  [Empirical]

Reads data/neighbourhoods.txt, data/slip_reach.txt and data/reach.txt. Fits log(degree) against log(neighbourhoods) on the 27
slipped rules, then uses that line unchanged for 13 rules that were not used: 11 others of the repository, and two more slips. Standard library only.
"""
import math
import pathlib
import re

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
FITTED = {"plain 10": [71, 1757, 13697, 618365], "plain 2": [3, 60], "plain 3": [3, 191, 149, 4440, 32131],
          "stutter 10": [415, 628, 17715], "stutter 2": [4, 24], "stutter 3": [8, 14, 20, 57, 175, 335, 675],
          "stutter 4": [25, 195], "stutter 5": [46, 580]}
FITTED = {f"{k} {s}": d for k, v in FITTED.items() for s, d in enumerate(v)}
OTHERS = dict(selfleft=69, NC1=752, NC2=1533, bsum=7506, bmax=476, median=149, range=73, cons=127, reb=28, NC4=8031,
              NC4b=10895) | {"stutter 3 7": 1094, "stutter 3 8": 3174}

reach = {}
for line in (DATA / "slip_reach.txt").read_text().splitlines():
    kind, base, slip, r = re.match(r"(\w+) base=(\d+) slip=(\d+) reach=([\d.]+)", line).groups()
    reach[f"{kind} {base} {slip}"] = float(r)
for line in (DATA / "reach.txt").read_text().splitlines():
    if line.split()[0] in OTHERS:
        reach[line.split()[0]] = float(re.search(r"total=([\d.]+)", line)[1])
count = {}
for line in (DATA / "neighbourhoods.txt").read_text().splitlines():
    name, _, numbers = line.split("|")
    count[name.strip()] = [1] + [int(x) for x in numbers.split()]


def neighbourhoods(rule):
    """The number of different stretches as long as the reach, interpolated between whole numbers of runs."""
    i = int(reach[rule])
    part = reach[rule] - i
    return count[rule][i] ** (1 - part) * count[rule][i + 1] ** part


def line_fit(x, y):
    a, b = sum(x) / len(x), sum(y) / len(y)
    slope = sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x)
    return slope, b - slope * a


def rank_correlation(x, y):
    def ranks(v):
        return [sum(a < b for a in v) + (sum(a == b for a in v) - 1) / 2 for b in v]
    x, y = ranks(x), ranks(y)
    a, b = sum(x) / len(x), sum(y) / len(y)
    return sum((p - a) * (q - b) for p, q in zip(x, y)) / math.sqrt(sum((p - a) ** 2 for p in x) * sum((q - b) ** 2 for q in y))


logs = [math.log(d) for d in FITTED.values()]
by_count = line_fit([math.log(neighbourhoods(k)) for k in FITTED], logs)
by_reach = line_fit([reach[k] for k in FITTED], logs)
print(f"line from the {len(FITTED)} slipped rules: degree = {math.exp(by_count[1]):.2f} x neighbourhoods^{by_count[0]:.2f}\n")
for title, group in (("fitted", FITTED), ("not used for the fit", OTHERS)):
    print(f"{title}\n{'rule':13s} {'degree':>7s} {'reach':>6s} {'neighbourhoods':>15s} {'line gives':>11s} {'reach alone':>12s}")
    first, second = [], []
    for k, d in sorted(group.items(), key=lambda q: q[1]):
        first.append(math.exp(by_count[1] + by_count[0] * math.log(neighbourhoods(k))))
        second.append(math.exp(by_reach[1] + by_reach[0] * reach[k]))
        print(f"{k:13s} {d:7d} {reach[k]:6.2f} {neighbourhoods(k):15,.0f} {first[-1]:11,.0f} {second[-1]:12,.0f}")
    degrees = sorted(group.values())
    for name, guess in (("neighbourhoods", first), ("reach alone", second)):
        off = [abs(math.log(g / d)) for g, d in zip(guess, degrees)]
        typical = math.exp(math.sqrt(sum(x * x for x in off) / len(off)))
        print(f"  {name}: rank correlation {rank_correlation(guess, degrees):.3f}, typically off by a factor {typical:.2f}, at worst {math.exp(max(off)):.1f}")
    print()
