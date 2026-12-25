"""The growth constant's exact degree for a closed list of pieces and a given polynomial.

Usage: python3 base_polynomials.py GRAPH POLY     (needs python-flint)
GRAPH is written by slip_verify or base_cuts, best after merge_states; state 0 is the start. POLY holds the integer
coefficients of a monic polynomial H, constant term first. Two things are checked:

1. H annihilates the word lengths L(t) from some step on, for ever. With N pieces, u(t) = sum of H[i] L(t+i) satisfies the
   monic recurrence of degree N given by the characteristic polynomial of the graph. So N zeros of u in a row are
   followed only by zeros. The lengths are computed as exact integers.
2. H is irreducible: the degrees of its factors modulo a few primes leave no degree for a proper factor.

Since the lengths grow, H is then their minimal recurrence. All its roots take part (they are conjugate), so the growth
constant is its largest root (positive, because lengths are) and has degree deg H exactly. Written for this repository.
"""
import sys

import flint

lines = open(sys.argv[1])
n, m = map(int, lines.readline().split())
to = [[] for _ in range(n)]
for _ in range(m):
    a, b, w = map(int, lines.readline().split())
    to[b].append((a, w))
length = list(map(int, lines.readline().split()))
assert int(lines.readline()) == 0
H = list(map(int, open(sys.argv[2]).read().split()))
d = len(H) - 1
assert H[-1] == 1

SETTLE = 100
count = [0] * n
count[0] = 1
window, zeros, terms = [], 0, SETTLE + n + d
for t in range(terms):
    if t >= SETTLE:
        window.append(sum(c * k for c, k in zip(count, length) if c))
        if len(window) > d + 1:
            window.pop(0)
        if len(window) == d + 1:
            assert sum(h * x for h, x in zip(H, window) if h) == 0, "H does not annihilate the lengths"
            zeros += 1
    count = [sum(count[a] * w for a, w in sources) for sources in to]
assert zeros == n
print(f"{n} pieces; {zeros} zeros in a row from step {SETTLE} on: the recurrence of degree {d} holds for ever")

sums, used, p = (1 << (d + 1)) - 1, [], 2
while bin(sums).count("1") > 2:
    assert p < 1000, "irreducibility not decided"
    f = flint.nmod_poly([h % p for h in H], p)
    if f.gcd(f.derivative()).degree() == 0:
        s = 1
        for g, _ in f.factor()[1]:
            s |= s << g.degree()
        if s & sums != sums:
            sums &= s
            used.append(p)
    p = next(q for q in range(p + 1, 2 * p + 2) if all(q % r for r in range(2, int(q ** .5) + 1)))
print("irreducible: its factors modulo", ", ".join(map(str, used)), "leave no degree for a proper factor")
print("PROVED: the growth constant has degree", d)
