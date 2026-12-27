#!/usr/bin/env python3
"""The computer checks of LINEAR_CIRCLE.md.        python3 linear_circle.py SMAX ROWS

1. [Finite] Which frozen runs can be put before a frozen stretch, S = 1..SMAX: the parts of this graph with cycles, and from
   how many possible waiting ends each part can be reached.
2. [Finite] For which slips a frozen circle with G runs exists, G = 2..11.
3. [Empirical] Random rows in front of a wall: how fast its left end grows, and where runs near it come from.  ROWS rows each.
"""
import random
import sys
from itertools import product

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components


def graph(S):
    """State: the first digit v and the lengths k_0..k_S.  One run to the left: d != v, and k_S is d or v."""
    L = 3 ** (S + 1)
    n = 3 * L
    st = np.arange(n)
    v, r = st // L + 1, st % L
    last, before = r % 3 + 1, (r // 3) % 3 + 1
    A, B = [], []
    for d in (1, 2, 3):
        ok = (d != v) & ((last == d) | (last == v))
        k = 1 + (before == d) + (last == d)
        A.append(st[ok])
        B.append(((d - 1) * L + (k - 1) * 3 ** S + r // 3)[ok])
    A, B = np.concatenate(A), np.concatenate(B)
    c, lab = connected_components(csr_matrix((np.ones(len(A), np.int8), (A, B)), shape=(n, n)), connection='strong')
    size = np.bincount(lab)
    cyc = size > 1
    cyc[lab[A[A == B]]] = True
    leaves = np.zeros(c, bool)
    leaves[lab[A[lab[A] != lab[B]]]] = True
    k0, k1 = r // 3 ** S + 1, (r // 3 ** (S - 1)) % 3 + 1
    ends = (v != 2) & (k1 == 1) & (k0 == 1 + (last == v))
    out = []
    for x in np.flatnonzero(cyc):
        R = lab == x
        while True:
            N = R.copy()
            N[A[R[B]]] = True
            if (N == R).all():
                break
            R = N
        out.append((-int(size[x]), int((ends & R).sum()), '' if leaves[x] else ' (closed)'))
    print(f"S={S}: {int(ends.sum())} waiting ends; " + "; ".join(f"part of {-a}{t}, reached from {b}" for a, b, t in sorted(out)))


def frozen_circle(G, s):
    """Is there a circle of G runs that one step with slip s leaves as it is?  k_i = 2 + e_i - e_(i+1), e_i = [k_(i+s) = v_i]."""
    for e in product((0, 1), repeat=G):
        k = [2 + e[i] - e[(i + 1) % G] for i in range(G)]
        choice = []
        for i in range(G):
            a, b = k[(i + s) % G], k[(i + s + 1) % G]
            choice.append([d for d in (1, 2, 3) if (a == d) == (e[i] == 1) and k[i] == 1 + (a == d) + (b == d)])
        if not all(choice):
            continue
        for v in product(*choice):
            if all(v[i] != v[i - 1] and k[(i + s + 1) % G] in (v[i], v[(i + 1) % G]) for i in range(G)):
                return True
    return False


def step(S, v, k, o):
    """One step; the last S + 1 runs are fixed.  Also says which runs of the old row are frozen.  o: where a run comes from."""
    n = len(v) - S - 1
    a, b, vv = k[S:S + n], k[S + 1:S + 1 + n], v[:n]
    nk = 1 + (a == vv) + (b == vv)
    ins = (b != vv) & (b != v[1:n + 1])
    frozen = np.ones(len(v), bool)
    frozen[:n] = (nk == k[:n]) & ~ins
    pos = np.arange(n) + np.concatenate(([0], np.cumsum(ins)[:-1]))
    new = np.empty((3, n + int(ins.sum())), np.int64)
    new[:, pos] = vv, nk, o[:n]
    q = pos[ins] + 1
    new[:, q] = b[ins], np.ones(len(q), np.int64), o[:n][ins]
    return np.r_[new[0], v[n:]], np.r_[new[1], k[n:]], np.r_[new[2], o[n:]], frozen


def left_end(frozen):
    z = np.flatnonzero(~frozen)
    return z[-1] + 1 if len(z) else 0


def row(S, N, rng):
    """Made from right to left: a wall, then random and frozen pieces in turn."""
    pick = lambda a: a[int(rng.random() * len(a))]
    v, k = [pick((1, 2, 3))], [pick((1, 2, 3))]

    def loose(m):
        for _ in range(m):
            v.append(pick([d for d in (1, 2, 3) if d != v[-1]]))
            k.append(pick((1, 2, 3)))

    def stiff(m):
        for _ in range(m):
            f = k[-S - 1]
            d = f if f != v[-1] else pick([x for x in (1, 2, 3) if x != v[-1]])
            k.append(1 + (k[-S] == d) + (f == d))
            v.append(d)
    loose(S)
    stiff(S + 8)
    while len(v) < N:
        if rng.random() < .5:
            stiff(5 + int(rng.random() * 145))
        else:
            loose(1 + int(rng.random() * 59))
    return np.array(v[::-1]), np.array(k[::-1])


def walls(S, rows):
    rng = random.Random(1000 + S)
    least, most, far = 99, -99, 0
    for _ in range(rows):
        v, k = row(S, 2500, rng)
        a = left_end(step(S, v, k, np.zeros(len(v), np.int64))[3])
        o = a - 1 - np.arange(len(v))
        total, old = 0, None
        for t in range(1, 251):
            V, K, O, frozen = step(S, v, k, o)
            a = left_end(frozen)
            if a < 200:
                break
            near = np.arange(a - 10, a)
            near = near[~frozen[near]]
            if len(near):
                far = max(far, int(o[near].max()))
            after = left_end(step(S, V, K, O)[3])
            gain = len(V) - (len(v) - a) - after
            total += gain
            most = max(most, total - S * t)
            if old is not None:
                least = min(least, old + gain)
            old = gain
            cut = after + S + 6
            lo = max(0, cut - 2500)
            v, k, o = V[lo:cut], K[lo:cut], O[lo:cut]
    print(f"S={S}: least gain in two steps {least}; largest gain in T steps minus ST {most}; "
          f"runs not frozen within 10 places of the wall came from at most {far} places away")


if __name__ == '__main__':
    print("frozen runs before a frozen stretch")
    for S in range(1, int(sys.argv[1]) + 1):
        graph(S)
    print("frozen circles with G runs")
    for G in range(2, 12):
        print(f"G={G}: S mod G =", *([s for s in range(G) if frozen_circle(G, s)] or ["none"]))
    print("random rows in front of a wall")
    for S in (1, 2, 3, 4, 5, 6, 8, 12, 20, 30):
        walls(S, int(sys.argv[2]))
