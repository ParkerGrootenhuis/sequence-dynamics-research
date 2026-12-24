#!/usr/bin/env python3
"""Lemma 5 of LIMIT_PROOF.md: random walk from the centre of a disc, stopped on its outer neighbours.

For every radius up to 60, finds the largest r*H (H: chance of stopping at a given site) and the smallest
G (expected visits) over sites within r/2. Needs numpy and scipy.
"""
import numpy as np
from scipy.sparse import csr_matrix, identity
from scipy.sparse.linalg import spsolve

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))
largest, smallest = 0.0, 9.0
for r in range(1, 61):
    sites = [(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y < r * r]
    index = {s: i for i, s in enumerate(sites)}
    rows, cols = [], []
    for (x, y), i in index.items():
        for a, b in STEPS:
            j = index.get((x + a, y + b))
            if j is not None:
                rows.append(i)
                cols.append(j)
    walk = csr_matrix((np.full(len(rows), 0.25), (rows, cols)), shape=(len(sites),) * 2)
    start = np.zeros(len(sites))
    start[index[(0, 0)]] = 1
    visits = np.atleast_1d(spsolve((identity(len(sites)) - walk).tocsc(), start))
    stop = {}
    for (x, y), i in index.items():
        for a, b in STEPS:
            w = (x + a, y + b)
            if w not in index:
                assert r * r <= w[0] ** 2 + w[1] ** 2 < (r + 1) ** 2
                stop[w] = stop.get(w, 0) + visits[i] / 4
    assert abs(sum(stop.values()) - 1) < 1e-9
    largest = max(largest, r * max(stop.values()))
    smallest = min(smallest, min(visits[i] for (x, y), i in index.items() if 4 * (x * x + y * y) <= r * r))
    if r in (1, 2, 5, 10, 20, 40, 60):
        print(f"radius {r}: so far r*H at most {largest:.4f}, G at least {smallest:.4f}")
assert largest < 1 and smallest > 0.3
print("PASSED")
