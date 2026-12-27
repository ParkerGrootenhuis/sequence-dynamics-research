#!/usr/bin/env python3
"""PAIRS.md: check the output of the two searches.      python3 pairs_check.py FILE [FILE ...]

1. Every pair is written out for 40 S + 400 places and each step is done on the text itself: A must become B and B must become A, with
   new runs as stated, one of them right behind place 0, and nothing may change from the stated place on.
2. The pairs are sorted by their rows, with the slips at which each occurs.
3. Where a slip was also searched forwards, both must give the same pairs.
Only the output of the searches is used, none of their code.
"""
import re
import sys


def step(row, S):
    """One step on a finite beginning of a row, from place 0 on. Returns the runs that are certain, and the places of the new ones."""
    text = [(row[S][1], False)]
    for i in range(len(row) - S - 1):
        text += [(row[i][0], True), (row[i + S + 1][1], False)]
    out, i = [], 0
    while i < len(text):
        j = i
        while j < len(text) and text[j][0] == text[i][0]:
            j += 1
        out.append((text[i][0], j - i, any(d for _, d in text[i:j])))
        i = j
    if not out[0][2]:
        out = out[1:]                       # the count before place 0 stands alone and does not belong to the row
    out = out[:-1]
    return [r[:2] for r in out], [p for p, r in enumerate(out) if not r[2]]


def write_out(text, n):
    head, tail = text.split("(")
    f = lambda s: [tuple(map(int, r.split("^"))) for r in s.replace(")", "").split()]
    head, tail = f(head), f(tail)
    return (head + tail * (n // len(tail) + 1))[:n], len(head)


pairs, forward, opened, slips, fslips = {}, {}, {}, {}, set()
for name in sys.argv[1:]:
    for line in open(name):
        m = re.match(r"S=(\d+) (all tails|tails up to \d+): ", line)
        if m:
            slips[int(m[1])] = m[2]
        m = re.match(r"S=(\d+) forward", line)
        if m:
            fslips.add(int(m[1]))
        m = re.match(r"  (forward|open) S=(\d+) digit (\d) (\d+) (\d+) (\d+) (\d+)", line)
        if m:
            rows = [tuple(zip(map(int, m[i]), map(int, m[i + 1]))) for i in (4, 6)]
            (forward if m[1] == "forward" else opened).setdefault(int(m[2]), []).append((int(m[3]), rows))
        m = re.match(r"  pair S=(\d+) digit (\d) tail (\d+) new (\d+)\+(\d+) changing (\d+) differ (\d+) first (\d+) A (.*\)) B (.*\))", line)
        if not m:
            continue
        S, v0, n, a, b, act, differ, first = map(int, m.groups()[:8])
        N = 40 * S + 400
        (A, la), (B, lb) = write_out(m[9], N), write_out(m[10], N)
        length = lambda R: 1 + (R[S - 1][1] == v0) + (R[S][1] == v0)
        A, B = [(v0, length(B))] + A, [(v0, length(A))] + B
        for X, Y, new in ((A, B, a), (B, A, b)):
            got, ins = step(X, S)
            k = min(len(got), len(Y))
            assert k > N // 2 and got[:k] == Y[:k] and len(ins) == new and ins[0] == 1, line
        act2 = max(la, lb)
        d = [p for p in range(1, S + 1) if A[p][1] != B[p][1]]
        assert act2 == act and len(d) == differ and d[0] == first, line
        for X in (A, B):                    # frozen from place act + 1 on: same digit, same length, no new run behind it
            for i in range(act + 1, N - S - 1):
                v, c = X[i][0], X[i + S + 1][1]
                assert X[i][1] == 1 + (X[i + S][1] == v) + (c == v) and c in (v, X[i + 1][0]), line
        pairs.setdefault((v0, n, a, b, act, m[9], m[10]), {})[S] = (differ, first)

print(f"Slips {min(slips)} to {max(slips)}; all tails for S up to {max(s for s in slips if slips[s] == 'all tails')}. Every pair checked on the written text.")
for (v0, n, a, b, act, A, B), at in sorted(pairs.items(), key=lambda z: (min(z[1]), z[0])):
    s = sorted(at)
    gaps = {y - x for x, y in zip(s, s[1:])}
    whole = len(s) > 1 and gaps == {n} and s[-1] + n > max(slips)
    print(f"digit {v0}, tail {n}, new {a}+{b}, changing part {act}: " + (f"S = {s[0]}, {s[1]}, ... (every {n}, all {len(s)} up to {max(slips)})" if whole else f"S = {', '.join(map(str, s))}")
          + f"; longer than the slip: {'yes' if any(act > x for x in s) else 'no'}; lengths that differ: " + ", ".join(str(at[x][0]) for x in s[:4]) + (", ..." if len(s) > 4 else "") + f"; first at place {', '.join(map(str, sorted({at[x][1] for x in s})))}")
    print(f"    A {A}\n    B {B}")
    assert len(s) == 1 or whole
print("waits among them:", sum(1 for at in pairs.values() for x in at.values() if x[0] == 0))
if fslips:
    for S in sorted(fslips & set(slips)):
        one = {frozenset(tuple(r[:60]) for r in rows) for _, rows in forward.get(S, [])}
        two = {frozenset(tuple(write_out(t, 60)[0]) for t in key[5:]) for key, at in pairs.items() if S in at}
        assert one == two, S
    print(f"forward search, S = {min(fslips)} to {max(fslips)}: the same pairs; left open: " + (", ".join(f"{len(opened[S])} at S = {S}" for S in sorted(opened)) or "none"))