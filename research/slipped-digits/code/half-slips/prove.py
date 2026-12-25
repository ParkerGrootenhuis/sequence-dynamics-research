"""Exact check of the scores in ../../data/half-slips/scores.json, for three rules:

  -1/2, 3/2   patterned slips alpha = 2m - 1/2 with m = 0 and m = 1
  cdc         each run writes "count digit count"

A score gives a whole number to every stretch of two or three neighbouring runs. The program lists every local
situation and proves   new score <= MU * old score + h(state before) - h(state after)   in whole numbers. It then tests
the scores on real words. Runs of symbols that can never equal a count are written (9, 1). About half a minute.
"""
import itertools
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from rule import pattern, runs as word_runs, step, write

HERE = Path(__file__).resolve().parent
SCORES = json.loads((HERE / "../../data/half-slips/scores.json").read_text())
OTHER = 9


def differ(a, b):
    """can runs of these digits stand side by side? two different 'other' digits can"""
    return a != b or a == OTHER


def runs(w):
    o = []
    for x in w:
        if o and o[-1][0] == x and x != OTHER:
            o[-1][1] += 1
        else:
            o.append([x, 1])
    return tuple((a, b) for a, b in o)


def defect(w):
    """two neighbouring runs without a 1, or a run of another digit longer than 1"""
    return any(a[0] != 1 and b[0] != 1 for a, b in zip(w, w[1:])) or any(a != 1 and n > 1 for a, n in w)


def half_slip_edges(m, k):
    """states: digits of pairs i..i+m-1, and pair i+m in full. New block i = d0 c0 c1 d1."""
    R = [(x, c) for x in (1, 2, 3) for c in (1, 2, 3)] + [(OTHER, 1)]
    P = [(a, b) for a in R for b in R if differ(a[0], b[0])]
    after = {p: [r for r in P if differ(p[1][0], r[0][0])] for p in P}
    digits = lambda p: (p[0][0], p[1][0])
    block = lambda d, p: runs((d[0], p[0][1], p[1][1], d[1]))
    states = {((), p) for p in P} if m == 0 else {((digits(p),), q) for p in P for q in after[p]}
    assert m in (0, 1)
    for ds, q in states:
        line = ds + (digits(q),)
        b = block(line[0], q)
        assert len(b) >= 2 and all(n <= 3 and (x != OTHER or n == 1) for x, n in b)
        for r in after[q]:
            nxt = (line + (digits(r),))[1:]
            w = b + block(nxt[0], r)[:k - 1]
            new = Counter(w[i:i + k] for i in range(len(b)))
            old = (q + r)[:k], (q + r)[1:k + 1]
            yield (ds, q), (nxt[:m], r), new, old


def cdc_edges(k):
    """each run writes c d c in place; the last closed run and the open run are carried along"""
    assert k == 2
    R = [(x, c) for x in range(1, 6) for c in range(1, 6)] + [(OTHER, 1)]

    def feed(open_, run):
        prev, o = open_
        new = Counter()
        for t in (run[1], run[0], run[1]):
            if o and o[0] == t and t != OTHER:
                o = (t, o[1] + 1)
            else:
                if prev:
                    new[prev, o] += 1
                prev, o = o, (t, 1)
        return (prev, o), new

    # every true state is reached from three or more true runs, so begin after three and drop short beginnings
    cur = {((None, None), None)}
    for _ in range(6):
        cur = {(feed(o, r)[0], r) for o, q in cur for r in R if q is None or differ(q[0], r[0])}
    seen, todo = set(cur), list(cur)
    while todo:
        o, q = todo.pop()
        for r in R:
            if differ(q[0], r[0]):
                o2, new = feed(o, r)
                assert all(n <= 5 for w in new for _, n in w)
                yield (o, q), (o2, r), new, ((q, r),)
                if (o2, r) not in seen:
                    seen.add((o2, r))
                    todo.append((o2, r))


def prove(name, edges):
    s = SCORES[name]
    unit, mu = s["unit"], Fraction(s["mu"])
    score = {tuple(map(tuple, w)): v for w, v in s["scores"]}
    assert all(isinstance(v, int) and v >= (unit if defect(w) else 0) for w, v in score.items())
    p, q = mu.numerator, mu.denominator
    E = [(u, v, q * sum(n * score[w] for w, n in new.items()) - p * sum(score[w] for w in old)) for u, v, new, old in edges]
    h = {x: 0 for e in E for x in e[:2]}
    for sweep in range(1000):                    # longest paths; they exist only if no loop gains
        moved = False
        for u, v, g in E:
            if h[u] + g > h[v]:
                h[v] = h[u] + g
                moved = True
        if not moved:
            break
    assert all(h[u] + g <= h[v] for u, v, g in E)
    print(f"{name}: score proved to grow by at most {mu} per step, apart from ends; {len(score)} scores, "
          f"{len(h)} states, {len(E)} inequalities")
    return score, p, q


def total(score, c, d, k, top):
    r = [(int(x) if x <= top else OTHER, int(n)) for x, n in zip(d, c)]
    return sum(score[tuple(r[(i + j) % len(r)] for j in range(k))] for i in range(len(r)))


def cdc(w, circle=False):
    c, d = word_runs(w, circle)
    return np.stack((c, d, c), 1).ravel()


def one_runs(w, circle):
    c, d = word_runs(w, circle)
    return int(((d == 1) & (c == 1)).sum()), int(((d == 1) & (c > 1)).sum())


rng = np.random.default_rng(9)
for name, k, top, edges, new_word, times in (
        ("-1/2", 2, 3, half_slip_edges(0, 2), lambda w, o: step(w, "-1/2", True, o), 2),
        ("3/2", 3, 3, half_slip_edges(1, 3), lambda w, o: step(w, "3/2", True, o), 2),
        ("cdc", 2, 5, cdc_edges(2), lambda w, o: cdc(w, True), 3)):
    score, p, q = prove(name, edges)
    tests = 0
    for _ in range(6000):                        # circles have no ends: the inequality must hold exactly
        w = rng.choice([1, 1, 1, 2, 3, 3, 4, 6][:int(rng.integers(4, 9))], int(rng.integers(6, 60)))
        old = None
        for t in range(7):
            c, d = word_runs(w, True)
            even = len(c) % 2 == 0 or name == "cdc"
            if len(c) < 4:
                break
            if t >= 2:                           # from here on no run is too long
                try:
                    now = total(score, c, d, k, top)
                except KeyError:                 # an exceptional run left by the seam of an odd circle
                    assert name != "cdc"
                    now = None
                if old is not None and now is not None:
                    assert q * now <= p * old
                    tests += 1
                old = now if even else None
            w = new_word(w, int(rng.integers(0, 2)))
    assert tests > 5000
    print(f"   tested on {tests} steps of real circles")

# words without defects: 1-runs of length 1 (A) and longer (B) follow A' = 2B, B' = A for every m; A' = 3B for cdc
for m in range(-6, 7):
    for _ in range(200):
        pairs = int(rng.integers(1, 12))
        w = [x for _ in range(pairs) for x in [1] * int(rng.integers(1, 4)) + [int(rng.integers(2, 4))]]
        for t in range(5):
            a, b = one_runs(w, True)
            c, d = word_runs(w, True)
            w = write(c, d, pattern(len(c), Fraction(4 * m - 1, 2), int(rng.integers(0, 2))), True)
            assert one_runs(w, True) == (2 * b, a)
for _ in range(2000):
    w = [x for _ in range(int(rng.integers(1, 12))) for x in [1] * int(rng.integers(1, 6)) + [int(rng.integers(2, 6))]]
    a, b = one_runs(w, True)
    assert one_runs(cdc(w, True), True) == (3 * b, a)
print("words without defects: A' = 2B, B' = A at 2m - 1/2 for m = -6..6; A' = 3B, B' = A for count digit count")

# the start 1 on a line at -1/2: free of defects, and y = A + sqrt2 B passes 1/(sqrt2 - 1) = 2.414...
w = np.array([1])
for t in range(1, 30):
    w = step(w, "-1/2")
    c, d = word_runs(w)
    a, b = one_runs(w, False)
    assert not defect(list(zip(d.tolist(), c.tolist())))
    if a + 1.41421 * b > 2.42:
        print(f"-1/2 from 1: no defect, and A = {a}, B = {b} at step {t}, enough to grow for ever")
        break
else:
    raise AssertionError
print("PROVED: scores for -1/2, 3/2 and count digit count")