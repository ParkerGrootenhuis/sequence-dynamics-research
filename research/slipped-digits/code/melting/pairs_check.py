#!/usr/bin/env python3
"""PAIRS.md: check the output of the two searches.      python3 pairs_check.py FILE [FILE ...]

1. Every pair is written out for 40 S + 400 places and each step is done on the text itself: A must become B and B must become A, with
   new runs as stated, one of them right behind place 0, and nothing may change from the stated place on.
2. The pairs are sorted by their rows, with the slips at which each occurs. Each is also tried at the slips 1 to 120, again on the text.
   It must be a pair exactly where Theorem Q says.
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
        assert act2 == act and len(d) == differ and next(iter(d), 0) == first, line
        for X in (A, B):                    # frozen from place act + 1 on: same digit, same length, no new run behind it
            for i in range(act + 1, N - S - 1):
                v, c = X[i][0], X[i + S + 1][1]
                assert X[i][1] == 1 + (X[i + S][1] == v) + (c == v) and c in (v, X[i + 1][0]), line
        pairs.setdefault((v0, n, a, b, act, m[9], m[10]), {})[S] = (differ, first)

top = max(slips)
print(f"Slips {min(slips)} to {top}; all tails for S up to {max(s for s in slips if slips[s] == 'all tails')}. Every pair checked on the written text.")
tried = 0
for (v0, n, a, b, act, A, B), at in sorted(pairs.items(), key=lambda z: (min(z[1]), z[0])):
    s = sorted(at)
    rows = [[(v0, 1)] + write_out(x, 900)[0] for x in (A, B)]
    p = next(h for h in range(1, n + 1) if all(X[i][1] == X[i + h][1] for X in rows for i in range(act + 1, act + n + 1)))
    works = []
    for T in range(1, 121):                 # the length at place 0 is left out: it is set by the rule
        yes = True
        for X, Y in (rows, rows[::-1]):
            got, ins = step(X, T)
            yes = yes and bool(ins) and ins[0] == 1 and got[1:] == Y[1:len(got)]
        tried += 1
        works += [T] * yes
    rule = [T for T in range(1, 121) if T == s[0] or (act <= min(T, s[0]) and (T - s[0]) % p == 0)]
    assert works == rule, (works, rule)
    if act <= s[0]:                         # the last new run of the two steps lands exactly at place act
        assert max(max(step(X, s[0])[1]) for X in rows) == act
    missing = [T for T in rule if T in slips and T not in at]
    print(f"digit {v0}, tail {n}, new {a}+{b}, changing part {act}: "
          + (f"S = {', '.join(map(str, s[:3]))}, ... (every {p}, all {len(s)} up to {top})" if len(s) > 1 and not missing else f"S = {', '.join(map(str, s))}" + (f" MISSING {missing}" if missing else ""))
          + f"; longer than the slip: {'yes' if any(act > x for x in s) else 'no'}; lengths that differ: " + ", ".join(str(at[x][0]) for x in s[:4]) + (", ..." if len(s) > 4 else "") + f"; first at place {', '.join(map(str, sorted({at[x][1] for x in s})))}")
    print(f"    A {A}\n    B {B}")
print(f"tried at other slips: {tried} times, always as Theorem Q says")
print("waits among them:", sum(1 for at in pairs.values() for x in at.values() if x[0] == 0))
if fslips:
    for S in sorted(fslips & set(slips)):
        m = 8 * S + 80                      # all that the forward search prints
        assert all(len(r) == m for _, rows in forward.get(S, []) for r in rows)
        one = {(v0, frozenset(rows)) for v0, rows in forward.get(S, [])}
        two = {(key[0], frozenset(tuple(write_out(t, m)[0]) for t in key[5:])) for key, at in pairs.items() if S in at}
        assert one == two, S
    print(f"forward search, S = {min(fslips)} to {max(fslips)}: the same pairs; left open: " + (", ".join(f"{len(opened[S])} at S = {S}" for S in sorted(opened)) or "none"))