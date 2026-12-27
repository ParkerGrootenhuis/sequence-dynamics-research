#!/usr/bin/env python3
"""PAIRS_PROOFS.md, by Claude: the eight places of section 3 again, and the numbers of section 2.      python3 pairs_facts_second.py"""
import itertools


def digits(N):
    """The digits (Y, X) at the places 1, 0, -1, ..., -N. A block has 3 1 in one row and 2 2 in the other. At place 0 it is Y that has 3 1."""
    for blocks in itertools.product([("Y", 1), ("Y", 3), ("X", 1), ("X", 3)], repeat=N // 2 + 1):
        if blocks[0][0] != "Y":
            continue
        D = {}
        for q, (row, v) in enumerate(blocks):
            D[-2 * q], D[1 - 2 * q] = ((2, 3), (v, 1)) if row == "Y" else ((3, 2), (1, v))
        if all(D[p][r] != D[p - 1][r] for p in D if p - 1 in D for r in (0, 1)):
            yield {p: D[p] for p in range(1, -N, -1)}


def solutions(N):
    """Lengths and new runs at the places 0 to 1 - N of both rows that break no rule."""
    total, seen = 0, set()
    for D in digits(N):
        if tuple(D.values()) in seen:
            continue
        seen.add(tuple(D.values()))

        def walk(p, l, new, last):          # new: new runs so far in each row; last: was the run to the right a new one?
            nonlocal total
            if p < 1 - N:
                total += 1
                return
            for t in itertools.product((1, 2, 3), repeat=2):
                if p == 0 and (t[0] == 3 or t[1] == 2):
                    continue                # both lengths at place 0 differ from the tail
                l[p] = t
                ways = []
                for r in (0, 1):
                    s = p + new[r]          # the old run stands at s - S and sees the other row at s and s + 1
                    h, c, w = l[s][1 - r], l[s + 1][1 - r], D[p][r]
                    ways.append([0] * (t[r] == 1 + (h == w) + (c == w) and (last[r] or c in (w, D[p + 1][r])))
                                + [1] * (not last[r] and c == w and t[r] == 1))
                for o in itertools.product(*ways):
                    walk(p - 1, l, (new[0] + o[0], new[1] + o[1]), o)
                del l[p]

        walk(0, {1: (1, 2)}, (0, 0), (0, 0))
    return total


print("Section 3, places tried and solutions:", ", ".join(f"{N}: {solutions(N)}" for N in (2, 4, 6, 8)))

b = [None, 1]
for t in range(1, 30):
    b.append(2 * b[t] if t % 2 else b[t] + 1)


def longest(S):
    """The largest L that (4) and L <= n allow, over all periods n up to 2S."""
    return max(min([n] + [min(t * S % n, -t * S % n) + t + 3 * b[t] + 4 for t in range(1, 20)]) for n in range(2, 2 * S + 1))


least = lambda S: max(S + 1, S + (S + 1) // 2 - longest(S))
print("Section 2, S and the least m of a wait:", ", ".join(f"{S}: {least(S)}" for S in (35, 50, 75, 100, 200, 400, 1000, 4000)))
print("last slip up to 1000 with no more than m > S:", max(S for S in range(1, 1001) if least(S) == S + 1))