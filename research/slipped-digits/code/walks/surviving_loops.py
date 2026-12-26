#!/usr/bin/env python3
"""Which loops of the graph of stretches survive the rule?   See SURVIVING_LOOPS.md.

Usage: python3 surviving_loops.py RULE S START R [PRIME]

RULE is a way to write counts (below), S the slip, START a circle, R the length of the stretches in runs.
Without PRIME the characteristic polynomial is computed over the whole numbers and factored.
With PRIME it is computed modulo that prime, for large rules, and only roots of unity are split off.
Needs numpy, scipy and python-flint.
"""
import sys
from collections import Counter, deque
from itertools import groupby
import numpy as np
import flint

NUMERALS = {n: [""] + s.split() for n, s in {
    "decimal": "1 2 3 4 5 6 7 8 9",
    "ternary": "1 2 10 11 12 20 21 22 100",
    "binary": "1 10 11 100 101 110 111 1000 1001",
    "negabinary": "1 110 111 100 101 11010 11011 11000 11001",
    "gray": "1 11 10 110 111 101 100 1100 1101",
    "backwards3": "1 2 01 11 21 02 12 22 001",
    "negaternary": "1 2 120 121 122 110 111 112 100",
    "factorial": "1 10 11 20 21 100 101 110 111",
    "doubled": "11 22 33 44 55 66 77 88 99",
}.items()}
rule, S, start, R = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
prime = int(sys.argv[5]) if len(sys.argv) > 5 else None
SAY = [[int(c) for c in s] for s in NUMERALS[rule]]


def runs(text):
    """The runs (digit, length) of a circular text."""
    i = next(i for i in range(len(text)) if text[i] != text[i - 1])
    return [(d, len(list(g))) for d, g in groupby(text[i:] + text[:i])]


def step(w):
    text = []
    for j in range(len(w)):
        text += SAY[w[j][1]]
        text.append(w[j - S][0])
    return runs(text)


def children(e):
    """The stretches of R runs that begin in the image of one run, decided by the stretch e alone.  None if e is too short.

    The image of a run i is taken to be what begins in the text "count j, digit i + 1" with j = i + S + 1."""
    text, own = [], 0
    for j in range(S + 1, R):
        text += SAY[e[j][1]]
        text.append(e[j - S][0])
        own = own or len(text)
    begin = [x for x in range(len(text)) if text[x] != (text[x - 1] if x else e[0][0])]
    k = sum(x < own for x in begin)
    new = [(text[a], b - a) for a, b in zip(begin, begin[1:])]  # the last run may be cut off, so it is left out
    if len(new) < k - 1 + R + 1:  # condition (G): R + 1 runs from each of the k beginnings
        return None
    return [tuple(new[a:a + R]) for a in range(k)]


# ---- the complete list of stretches, from a late word on
w = runs([int(c) for c in start])
while len(w) < 20000:
    w = step(w)
number, todo = {}, []


def num(e):
    if e not in number:
        number[e] = len(number)
        todo.append(e)
    return number[e]


def stretches(w):
    x = w + w[:R] if len(w) >= R else w * (R // len(w) + 2)
    return [tuple(x[i:i + R]) for i in range(len(w))]


for e in stretches(w):
    num(e)
first = len(todo)
image = []
for e in todo:  # grows while we go through it
    k = children(e)
    if k is None:
        sys.exit(f"{rule} S={S}: stretches of {R} runs do not decide enough")
    image.append([num(x) for x in k])
E = len(todo)
corner = {}
tail = [corner.setdefault(e[:-1], len(corner)) for e in todo]
head = [corner.setdefault(e[1:], len(corner)) for e in todo]

# ---- test: the counts of the next three words
count, x, right = Counter(number[e] for e in stretches(w)), w, True
for _ in range(3):
    new = Counter()
    for e, c in count.items():
        for y in image[e]:
            new[y] += c
    x, count = step(x), new
    right &= Counter(number.get(e) for e in stretches(x)) == count

# ---- the loops: a spanning tree, and the action of the rule on the loops that the other arrows close
near = [[] for _ in corner]
for a in range(E):
    near[tail[a]].append((head[a], a, 1))
    near[head[a]].append((tail[a], a, -1))
order, seen, tree, parts = [], [False] * len(corner), [False] * E, 0
for root in range(len(corner)):
    if seen[root]:
        continue
    parts, seen[root], queue = parts + 1, True, deque([root])
    while queue:
        a = queue.popleft()
        for b, arrow, sign in near[a]:
            if not seen[b]:
                seen[b] = tree[arrow] = True
                order.append((a, b, arrow, sign))
                queue.append(b)
closing = [a for a in range(E) if not tree[a]]
D = len(closing)
place = [-1] * E
for i, a in enumerate(closing):
    place[a] = i
M = np.zeros((D, D), np.int64)
for lo in range(0, D, 500):  # in slices, to save memory
    hi = min(D, lo + 500)
    pot = np.zeros((len(corner), hi - lo), np.int32)
    for a, b, arrow, sign in order:
        pot[b] = pot[a]
        for y in image[arrow]:
            if lo <= place[y] < hi:
                pot[b, place[y] - lo] += sign
    for i, a in enumerate(closing):
        M[i, lo:hi] = pot[tail[a]] - pot[head[a]]
        for y in image[a]:
            if lo <= place[y] < hi:
                M[i, place[y]] += 1
    del pot
print(f"{rule} S={S} from {start}: {E} stretches of {R} runs, {parts} part, {D} loops, three real steps {'right' if right else 'WRONG'}")

# ---- the characteristic polynomial
if prime is None:
    p = flint.fmpz_mat([[int(v) for v in row] for row in M]).charpoly()
    dead, unity, rest, large = 0, Counter(), [], []
    cyclotomic = {}
    for n in range(1, 1000):
        cyclotomic[str(flint.fmpz_poly.cyclotomic(n))] = n
    for f, times in p.factor()[1]:
        if str(f) in ("x", "-x"):
            dead = times
        elif str(f) in cyclotomic:
            unity[cyclotomic[str(f)]] = times
        else:
            rest += [f.degree()] * times
            large.append((f.degree(), max(abs(complex(z)) for z, _ in f.complex_roots())))
    trivial = sum(flint.fmpz_poly.cyclotomic(n).degree() * t for n, t in unity.items())
    print(f"  die {dead}, survive {D - dead}: roots of unity {trivial} {dict(sorted(unity.items()))}, rest {sum(rest)} = irreducible {sorted(rest)}")
    print("  largest root of each: " + ", ".join(f"degree {d}: {z:.10f}" for d, z in sorted(large)))
else:
    p = flint.nmod_mat(D, D, [int(v) % prime for v in M.ravel()], prime).charpoly()
    dead = 0
    while p[dead] == 0:
        dead += 1
    p = flint.nmod_poly([int(p[i]) for i in range(dead, D + 1)], prime)
    unity = Counter()
    for n in range(1, 300):
        c = flint.nmod_poly([int(v) for v in flint.fmpz_poly.cyclotomic(n).coeffs()], prime)
        while p.degree() >= c.degree() and p % c == 0:
            p = p // c
            unity[n] += 1
    trivial = D - dead - p.degree()
    print(f"  modulo {prime}: die {dead}, survive {D - dead}: roots of unity {trivial} {dict(unity)}, rest {p.degree()}")

# ---- do the late words have one pattern?


def spread(X):
    return {y for e in X for y in image[e]}


late = set(range(first))
for _ in range(400):
    new = spread(late)
    if new == late:
        break
    late = new
else:
    late = None
origin = [[] for _ in range(E)]
for e in range(E):
    for y in image[e]:
        origin[y].append(e)


def closed_walk(arrows):
    """Do these arrows contain a closed walk?"""
    into, out = Counter(head[e] for e in arrows), {}
    for e in arrows:
        out.setdefault(tail[e], []).append(head[e])
    corners = set(into) | set(out)
    free = [c for c in corners if not into[c]]
    gone = 0
    while free:
        gone += 1
        for c in out.get(free.pop(), ()):
            into[c] -= 1
            if not into[c]:
                free.append(c)
    return gone < len(corners)


answer = "not shown"
for a in sorted(late)[::max(1, len(late) // 25)] if late else ():
    X, m = {a}, 0
    while m < 200 and not X >= late:
        X, m = spread(X), m + 1
    if not X >= late:
        continue
    X = {a}
    for n in range(1, 201):
        X = {e for y in X for e in origin[y]}
        if n % 20 == 0 and not closed_walk([e for e in late if e not in X]):
            answer = f"yes ({n} + {m} steps)"
            break
    if answer != "not shown":
        break
print(f"  late stretches {len(late) if late else '?'}, one pattern: {answer}")