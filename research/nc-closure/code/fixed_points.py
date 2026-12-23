#!/usr/bin/env python3
"""[Finite] The periodic blocks behind the two rules the cut method does not close.

Usage: python3 research/nc-closure/code/fixed_points.py      (standard library only, about a second)

1. Right-only, count first (f = l + 1): the block 3^3 2^2 3^2 2^1 4^2 is a fixed point: a long
   periodic word maps to itself symbol for symbol away from its ends.
2. Of the block's five run boundaries, exactly two (after 2^1 and after 4^2) map to themselves at the
   same place in the pattern; the other three merge at once. In a periodic region the two are
   therefore permanent for as long as the periodic surroundings last.
3. The cut certificate in research/nc4/code/ncgen2.py (Rule.cert) still rejects such a boundary: it
   needs the evolved window to regrow to the original window, but the rule preserves length here and
   each step loses known context at the window's outer ends.
4. NC Range (research/nc-variants): the block 2^3 0^1 2^3 1^1 2^3 0^1 is also a fixed point.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seeded

nc = seeded.load((1,))
ok = True


def report(cond, msg):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + msg)


def block(runs):
    return tuple(x for v, k in runs for x in [v] * k)


def fixed_point(rule, runs, copies=40):
    b = block(runs); w = b * copies; out = rule.step(w); n = len(b)
    return out[n * 5:n * (copies - 5)] == w[n * 5:n * (copies - 5)]


right_only = nc.Rule((0, 0, 1), 1, "fv")
PR = [(3, 3), (2, 2), (3, 2), (2, 1), (4, 2)]
report(fixed_point(right_only, PR), "right-only: the block 3^3 2^2 3^2 2^1 4^2 is a fixed point")

P = block(PR); runs3 = nc.runs(P * 3); out = right_only.step(P * 4)
permanent = []
for j in range(5, 10):
    before = sum(k for _, k in runs3[:j]); img = 2 * j        # each run emits one pair
    if out[img - 1] != out[img] and (img - before) % len(P) == 0:
        permanent.append(runs3[j - 1])
report(sorted(permanent) == sorted([(2, 1), (4, 2)]),
       f"right-only: exactly the boundaries after {permanent} map to themselves; the other three merge")

rr = nc.runs(P * 12); j = 5 * 6 + 4                            # a boundary after 2^1, deep inside
l, r = nc.expand(rr[j - 24:j]), nc.expand(rr[j:j + 24]); L0 = l; sizes = [len(l)]; same = True
for _ in range(3):
    l, r = right_only.evolve(l, r); sizes.append(len(l)); same &= (l[-1], r[0]) == (L0[-1], 4)
report(right_only.cert(nc.expand(rr[j - 24:j]), nc.expand(rr[j:j + 24]), 60, 300) is None and same and sizes == sorted(sizes, reverse=True),
       f"right-only: Rule.cert rejects that permanent boundary (known left context {' -> '.join(map(str, sizes))} symbols, "
       f"boundary symbols unchanged)")

rng = seeded.variant_rule("range", nc)
report(fixed_point(rng, [(2, 3), (0, 1), (2, 3), (1, 1), (2, 3), (0, 1)]), "NC Range: the block 2^3 0^1 2^3 1^1 2^3 0^1 is a fixed point")
print("\nall checks pass" if ok else "\nFAILURES"); sys.exit(0 if ok else 1)
