"""Pack a graph for circle_recurrence_gpu.py.

Usage: python3 pack_graph.py GRAPH OUT.npz PRIME     (needs numpy, scipy; PRIME below 2^31)
GRAPH is the output of merge_states, whose state 0 is the start. The states with most different children come first, and the first
3,000 lengths are stored for comparison. Written for this repository.
"""
import sys

import numpy as np
import scipy.sparse as sp

source, out, prime = sys.argv[1], sys.argv[2], int(sys.argv[3])
f = open(source)
n, m = map(int, f.readline().split())
T = np.array([f.readline().split() for _ in range(m)], dtype=np.int64)
length = np.array(f.readline().split(), dtype=np.int64)
assert int(f.readline()) == 0

children = np.bincount(T[:, 0], minlength=n)
order = np.argsort(-children, kind="stable")
new = np.empty(n, np.int64)
new[order] = np.arange(n)
a, b, w = new[T[:, 0]], new[T[:, 1]], T[:, 2]
s = np.lexsort((b, -w, a))
a, b, w = a[s], b[s], w[s]
first = np.r_[True, a[1:] != a[:-1]]
place = np.arange(m) - np.maximum.accumulate(np.where(first, np.arange(m), 0))     # j-th child of its state
level = [place == j for j in range(children.max())]
for q in level:
    assert (a[q] == np.arange(q.sum())).all()

A = sp.csr_matrix((T[:, 2], (T[:, 0], T[:, 1])), shape=(n, n), dtype=np.int64)
x, check = length % prime, []
for _ in range(3000):
    check.append(int(x[0]))
    x = (A @ x) % prime
np.savez_compressed(out, prime=prime, child=np.concatenate([b[q] for q in level]).astype(np.int32),
                    weight=np.concatenate([w[q] for q in level]).astype(np.int32),
                    sizes=np.array([q.sum() for q in level]), length=length[order].astype(np.int32),
                    start=new[0], check=np.array(check, dtype=np.int64))
