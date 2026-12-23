#!/usr/bin/env python3
"""[Empirical] More compute does not close the "away" rules, and why: the uncut fragment.

Usage: python3 research/nc-closure/code/escalate.py      (needs ./bm as for family.py; about 15 minutes)

For right-only count-first and its mirror, left-only value-first (seed 1,2,1):
1. Escalated cut search: initial census 60,000 samples, 24-run windows, 60-step horizon; up to 10
   refinement rounds inside the largest fragment (20,000 samples, 80-step horizon). Prints the
   certificates found and whether the grammar closes.
2. For the uncut fragment of the default run of right-only: how much of it is one periodic region
   of the block 3^3 2^2 3^2 2^1 4^2, and why each of 2,000 sampled candidate cuts fails: the sides
   merge across the cut (forced, since evolve only uses known context), or the known context runs
   out first. Permanent boundaries of a length-preserving region end up in the second group.
"""
import collections, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seeded

nc = seeded.load((1, 2, 1))
BLOCK = [(3, 3), (2, 2), (3, 2), (2, 1), (4, 2)]


def escalated(rule):
    a, gen, lens = nc.simulate(rule)
    lib = nc.census(rule, a, samples=60000, h=60, cap=200, win=24)
    periods = sorted(collections.Counter(len(p) for p in lib.values()).items())
    g = nc.Grammar(rule, lib); assert g.verify(min(gen, 14))
    states, edges, closed = g.graph(); rounds = 0; added = []
    while not closed and rounds < 10:
        big = max(states, key=lambda z: len(z[0]))[0]
        extra = nc.census(rule, tuple(big) + rule.step(tuple(big)), samples=20000, seed=rounds + 7, h=80, cap=300, win=24)
        new = {k: v for k, v in extra.items() if k not in lib}; added.append((len(big), len(new)))
        if not new:
            break
        lib.update(new); g = nc.Grammar(rule, lib); assert g.verify(min(gen, 14))
        states, edges, closed = g.graph(); rounds += 1
    return dict(rule=rule.name(), certificates=len(lib), periods=periods, closed=closed, states=len(states),
                refinements=[f"fragment {b} symbols: {n} new" for b, n in added])


def regions(rr, minlen=10):
    out, i, n = [], 0, len(rr)
    while i < n:
        best = i
        for ph in (q for q in range(5) if BLOCK[q] == rr[i]):
            j = i
            while j < n and rr[j] == BLOCK[(ph + j - i) % 5]:
                j += 1
            best = max(best, j)
        if best - i >= minlen:
            out.append((i, best - 1))
        i = max(best, i + 1)
    return out


def fragment_diagnosis(rule):
    a, gen, lens = nc.simulate(rule)
    lib = nc.census(rule, a, samples=30000, h=36, cap=160, win=16)
    states, edges, closed = nc.Grammar(rule, lib).graph()
    rr = nc.runs(tuple(max(states, key=lambda z: len(z[0]))[0]))
    rs = regions(rr); cov = sum(e - s + 1 for s, e in rs)
    print(f"uncut fragment: {len(rr)} runs; largest periodic region {max(e - s + 1 for s, e in rs)} runs; "
          f"periodic regions cover {100 * cov / len(rr):.1f}%; irregular runs at the ends: {rs[0][0]} left, {len(rr) - 1 - rs[-1][1]} right")
    random.seed(3); reasons = collections.Counter(); steps = []
    for i in random.sample(range(24, len(rr) - 24), 2000):
        l, r = nc.expand(rr[i - 24:i]), nc.expand(rr[i:i + 24]); why = "known context ran out first"
        for t in range(1, 201):
            if not l or not r:
                break
            if l[-1] == r[0]:
                why = "sides merge across the cut"; steps.append(t); break
            l, r = rule.evolve(l, r)
        reasons[why] += 1
    for k, v in reasons.most_common():
        print(f"  {v:5d} / 2000  {k}")
    s = sorted(steps); print(f"  merges after a median of {s[len(s) // 2]} steps, 90% within {s[int(.9 * len(s))]}")


if __name__ == "__main__":
    for w, order in (((0, 0, 1), "fv"), ((1, 0, 0), "vf")):
        print(json.dumps(escalated(nc.Rule(w, 1, order))), flush=True)
    fragment_diagnosis(nc.Rule((0, 0, 1), 1, "fv"))
