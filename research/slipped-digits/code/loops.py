#!/usr/bin/env python3
"""All loops of slipped look-and-say with digits 1 to 3: circles that one step does not change.

In a loop no new run is made, so the count written between two runs equals one of the two digits beside it. Such rows are the
walks through a finite graph. Its corners are windows of S + 2 runs. A loop that passes a window twice can be cut there into
two loops, so every loop can be cut until only loops without a repeated window are left. The program lists those, and then
leaves out every one that can be cut in two in some other place. What remains are the building blocks.

  python3 loops.py        the building blocks for S = 1, 2, 3, how many loops have n runs, and the factor per extra run

Every loop is also put through the literal rule, and all circles of up to 6 runs are tried one by one. The words up to 6 runs
may turn round in the step; the graph finds only loops that stay in place. Standard library only; a few seconds.
"""
import itertools
import math
from collections import Counter


def runs(w):
    """The runs of a circular word as pairs (length, digit)."""
    k = next(i for i in range(len(w)) if w[i] != w[i - 1])
    return [(len(list(g)), int(d)) for d, g in itertools.groupby(w[k:] + w[:k])]


def word(r):
    return "".join(str(d) * c for c, d in r)


def step(r, S):
    return "".join(f"{r[(i + S) % len(r)][0]}{r[i][1]}" for i in range(len(r)))


def turned(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def is_loop(r, S):
    return len(r) > 1 and all(r[i][1] != r[i - 1][1] for i in range(len(r))) and turned(step(r, S)) == turned(word(r))


def graph(S):
    """{window of S + 2 runs: the windows that can come next}, only those on endless rows."""
    def fits(w):
        for j in range(1, len(w)):
            if w[j][1] == w[j - 1][1] or j + S < len(w) and w[j + S][0] not in (w[j - 1][1], w[j][1]):
                return False
            if j + S + 1 < len(w) and w[j][0] != 1 + (w[j + S][0] == w[j][1]) + (w[j + S + 1][0] == w[j][1]):
                return False
        return True
    rows = [()]
    for _ in range(S + 3):
        rows = [w + (x,) for w in rows for x in itertools.product((1, 2, 3), repeat=2) if fits(w + (x,))]
    edges = {(w[:-1], w[1:]) for w in rows}
    while True:
        first, last = {x for x, _ in edges}, {y for _, y in edges}
        kept = {(x, y) for x, y in edges if x in last and y in first}
        if kept == edges:
            break
        edges = kept
    out = {}
    for x, y in sorted(edges):
        out.setdefault(x, []).append(y)
    return out


def blocks(S):
    out, found = graph(S), set()

    def walk(start, at, path):
        for y in out[at]:
            if y == start:
                found.add(turned(word([w[0] for w in path])))
            elif y > start and y not in path:
                walk(start, y, path + [y])
    for start in out:
        walk(start, start, [start])
    keep = []
    for w in sorted(found, key=lambda w: (len(w), w)):
        r = runs(w)
        assert is_loop(r, S)
        turns = [r[i:] + r[:i] for i in range(len(r))]
        if not any(is_loop(q[:k], S) and is_loop(q[k:], S) for q in turns for k in range(2, len(r) - 1)):
            keep.append(w)
    return len(out), len(found), keep


def every_circle(S, most):
    """All loops with 2 to `most` runs, from the literal rule alone. One step of a loop has as many symbols as twice its runs."""
    found = set()
    for n in range(2, most + 1):
        for d in itertools.product((1, 2, 3), repeat=n):
            if all(d[i] != d[i - 1] for i in range(n)):
                for c in itertools.product((1, 2, 3), repeat=n):
                    if sum(c) == 2 * n and is_loop(list(zip(c, d)), S):
                        found.add(turned(word(zip(c, d))))
    return found


def rows(n, S):
    """Rows of n runs in a circle that stay as they are. b[j] = 1 if the count between runs j - 1 and j joins run j."""
    total = 0
    for b in itertools.product((0, 1), repeat=n):
        count = [2 + b[(j + S) % n] - b[(j + S + 1) % n] for j in range(n)]
        for first in (1, 2, 3):
            ways = {first: 1}                                    # {digit of the last run: number of ways}
            for j in range(n):
                new = Counter()
                for p, k in ways.items():
                    for d in ((count[j],) if b[j] else (1, 2, 3)):
                        if d != p and (b[j] or p == count[j]):
                            new[d] += k
                ways = new
                if not ways:
                    break
            total += ways.get(first, 0)
    return total


def factor(S, steps):
    """By what the number of rows is multiplied for each extra run. State: S + 1 of the bits b, and the last digit."""
    h, v, logs = 1 << S, {d: [1.0] * (2 << S) for d in (1, 2, 3)}, []
    for _ in range(steps):
        new = {}
        for d in (1, 2, 3):
            line = new[d] = []
            for y in range(2 * h):
                t, low = y >> S, (y & (h - 1)) << 1              # the new bit, and the state before without its lowest bit
                s = 0.0
                for top in (0, 1) if S == 0 else (low >> S,):
                    c = 2 + top - t
                    for p in (1, 2, 3):
                        if p != d:
                            s += (v[p][low] if p == c else 0) + (v[p][low + 1] if d == c else 0)
                line.append(s)
        size = math.fsum(math.fsum(x) for x in new.values())
        logs.append(math.log(size))
        v = {d: [x / size for x in new[d]] for d in new}
    return math.exp(math.fsum(logs[steps // 2:]) / (steps - steps // 2))


def main():
    small = {}
    for S in (1, 2, 3):
        windows, simple, keep = blocks(S)
        print(f"S={S}: {windows} windows, {simple} loops without a repeated window, {len(keep)} building blocks")
        for w in keep:
            print("  ", w)
        small[S] = every_circle(S, 6)
    M = 12
    count = {(n, s): rows(n, s) for n in range(2, M + 1) for s in range(n)}
    print(f"loops with n runs that are no repetition of a shorter one, n = 2 to {M}")
    for S in range(1, 13):
        line = []
        for n in range(2, M + 1):
            new = {}
            for k in range(2, n + 1):                            # rows whose shortest period is k
                if n % k == 0:
                    new[k] = count[k, S % k] - sum(new[j] for j in new if k % j == 0)
            assert new[n] % n == 0
            line.append(new[n] // n)
        print(f"  S={S:2d}: " + " ".join(f"{x:2d}" for x in line))
        if S in small:
            direct = Counter(len(runs(w)) for w in small[S] if (w + w).find(w, 1) == len(w))
            assert [direct[n] for n in range(2, 7)] == line[:5], "the literal rule gives other loops"
    print("for each extra run the number of rows is multiplied by")
    for S in range(1, 11):
        print(f"  S={S}: {factor(S, 1200):.4f}")
    print("PASSED: the literal rule gives the same loops up to 6 runs")


main()