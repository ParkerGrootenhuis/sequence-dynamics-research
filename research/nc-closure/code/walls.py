#!/usr/bin/env python3
"""[Empirical] Periodic regions only grow: track their edges from generation to generation.

Usage: python3 research/nc-closure/code/walls.py      (standard library only, about a minute)

Run j of one generation emits pair j, at symbol 2j, of the next. So a periodic region covering runs
a..b maps to symbols 2a..2b+2, and the region found there in the next generation shows how far each
edge moved (positive = outward). For right-only (seed 1,2,1) and NC Range (seed 1), follow the largest
region from 30 generations before the end of the simulation and print each step.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seeded


def regions(rr, block, minlen):
    out, i, n, P = [], 0, len(rr), len(block)
    while i < n:
        best = i
        for ph in (q for q in range(P) if block[q] == rr[i]):
            j = i
            while j < n and rr[j] == block[(ph + j - i) % P]:
                j += 1
            best = max(best, j)
        if best - i >= minlen:
            out.append((i, best - 1))
        i = max(best, i + 1)
    return out


def track(title, rule, seed, block, minlen, maxlen):
    a, hist = tuple(seed), []
    for _ in range(90):
        rr = seeded_nc.runs(a); st = [0]
        for _, k in rr:
            st.append(st[-1] + k)
        hist.append((rr, st)); b = rule.step(a)
        if len(b) > maxlen:
            break
        a = b
    T = len(hist) - 1; rr, st = hist[T]; rs = regions(rr, block, minlen)
    cover = sum(e - s + 1 for s, e in rs)
    print(f"\n{title}: generation {T}, {len(rr)} runs; {len(rs)} periodic regions of at least {minlen} runs "
          f"cover {100 * cover / len(rr):.1f}% of runs; largest {max(e - s + 1 for s, e in rs)} runs")
    t0 = T - 30; s0, e0 = max(regions(hist[t0][0], block, minlen), key=lambda d: d[1] - d[0])
    print(f"  largest region at generation {t0}: {e0 - s0 + 1} runs")
    print("  gen   runs   left edge   right edge   (symbols moved, + = outward)")
    for t in range(t0, T):
        rr2, st2 = hist[t + 1]; lo, hi = 2 * s0, 2 * (e0 + 1)
        hit = [d for d in regions(rr2, block, minlen) if st2[d[0]] < hi and st2[d[1] + 1] > lo]
        if not hit:
            print(f"  {t + 1:3d}  region lost"); return
        s1, e1 = max(hit, key=lambda d: d[1] - d[0])
        print(f"  {t + 1:3d} {e1 - s1 + 1:6d} {lo - st2[s1]:+10d} {st2[e1 + 1] - hi:+12d}")
        s0, e0 = s1, e1


seeded_nc = seeded.load((1,))
track("Right-only, count first (f = l + 1)", seeded_nc.Rule((0, 0, 1), 1, "fv"), (1, 2, 1),
      [(3, 3), (2, 2), (3, 2), (2, 1), (4, 2)], 10, 600000)
track("NC Range", seeded.variant_rule("range", seeded_nc), (1,),
      [(2, 3), (0, 1), (2, 3), (1, 1), (2, 3), (0, 1)], 12, 700000)
