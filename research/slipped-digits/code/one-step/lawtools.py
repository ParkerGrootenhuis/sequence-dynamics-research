"""Tools: the local rule on windows, the limit rule on K-windows, and window statistics.

Symbols 1, 2, 3 are stored as 0, 1, 2. A count word of length J has index sum c_m 3^(J-1-m); digit words
use the same index (words with equal neighbours have share 0). An aligned joint J-window
(c_0..c_{J-1}, v_0..v_{J-1}) has index icount * 3^J + idigit.
"""
import itertools
import numpy as np


def widx(w):
    i = 0
    for x in w:
        i = 3 * i + x
    return i


def new_runs(c, v, start_inserted, j):
    """First j runs of the word  c0 v0 c1 v1 ..., starting at the run of v0, or at the inserted count c1.
    c has at least j+1 entries, v at least max(2, j). Returns (counts, digits) or None if the start does
    not exist (no insertion between v0 and v1)."""
    ks, ds = [], []
    i = 0
    if start_inserted:
        if c[1] == v[0] or c[1] == v[1]:
            return None
        ks.append(1); ds.append(c[1])
        i = 1
    while len(ks) < j:
        ks.append(1 + (c[i] == v[i]) + (c[i + 1] == v[i])); ds.append(v[i])
        if len(ks) == j:
            break
        if c[i + 1] != v[i] and c[i + 1] != v[i + 1]:
            ks.append(1); ds.append(c[i + 1])
        i += 1
    return ks[:j], ds[:j]


_TABLES = {}


def rule_table(j):
    """For every joint (j+1)-window (counts c0..cj, digits v0..vj): the new j-windows it starts.
    Returns arrays (window index, new count word index, new digit word index)."""
    if j in _TABLES:
        return _TABLES[j]
    J = j + 1
    W, A, B = [], [], []
    for c in itertools.product(range(3), repeat=J):
        for v in itertools.product(range(3), repeat=J):
            if any(a == b for a, b in zip(v, v[1:])):
                continue
            w = widx(c) * 3 ** J + widx(v)
            for s in (0, 1):
                r = new_runs(c, v, s, j)
                if r is None:
                    continue
                ks, ds = r
                W.append(w); A.append(widx([x - 1 for x in ks])); B.append(widx(ds))
    _TABLES[j] = (np.array(W), np.array(A), np.array(B))
    return _TABLES[j]


def step_marginals(joint, j):
    """joint: law of aligned (j+1)-windows (length 9^(j+1)). Returns (new count j-law, new digit j-law, growth)."""
    W, A, B = rule_table(j)
    w = joint[W]
    g = w.sum()
    return np.bincount(A, w, 3 ** j) / g, np.bincount(B, w, 3 ** j) / g, g


def marginals(joint, J):
    M = joint.reshape(3 ** J, 3 ** J)
    return M.sum(1), M.sum(0)


def product(C, V):
    return np.outer(C, V).ravel()


def shrink(joint, J):
    """Law of (J-1)-windows from J-windows (first J-1 positions)."""
    M = joint.reshape(3 ** (J - 1), 3, 3 ** (J - 1), 3)
    return M.sum(axis=(1, 3)).ravel()


def growth_of(joint, J):
    """1 + P(insertion between v0 and v1), from a joint law of J >= 2 windows."""
    M = joint.reshape([3] * J + [3] * J)
    # axes: c0..c_{J-1}, v0..v_{J-1}
    P = M.sum(axis=tuple([0] + list(range(2, J)) + list(range(J + 2, 2 * J))))   # (c1, v0, v1)
    ins = sum(P[c, a, b] for c in range(3) for a in range(3) for b in range(3) if c != a and c != b)
    return 1 + ins / P.sum()


# ---- the limit rule on K-windows, longer count windows by the Markov rule -------------------------

def extend(x):
    f = x.reshape(-1, 3)
    d = f.sum(1)
    cond = np.divide(f, d[:, None], out=np.zeros_like(f), where=d[:, None] > 0)
    return (x[:, None] * np.tile(cond, (3, 1))).ravel()


class Limit:
    """F_K: (count K-law, digit K-law) -> new pair, through (K+1) counts (Markov) and K+1 digits (Markov)."""

    def __init__(self, K):
        self.K = K
        W, A, B = rule_table(K)
        self.W, self.A, self.B = W, A, B
        J = K + 1
        self.ci, self.vi = W // 3 ** J, W % 3 ** J

    def __call__(self, C, V):
        C1, V1 = extend(C), extend(V)
        w = C1[self.ci] * V1[self.vi]
        g = w.sum()
        return np.bincount(self.A, w, 3 ** self.K) / g, np.bincount(self.B, w, 3 ** self.K) / g, g


def digit_ok(K):
    return np.array([all(a != b for a, b in zip(w, w[1:])) for w in itertools.product(range(3), repeat=K)])


def steady(K, rounds=200, forcing=None, start=None):
    F = Limit(K)
    if start is None:
        C = np.full(3 ** K, 1.0 / 3 ** K)
        V = digit_ok(K).astype(float); V /= V.sum()
    else:
        C, V = start
    for _ in range(rounds):
        C2, V2, g = F(C, V)
        if forcing is not None:
            C2, V2 = C2 + forcing[0], V2 + forcing[1]
        C, V = C2, V2
    return C, V, g


def gprod(C, V, K):
    """Growth of a product state from its single-symbol shares: 2 - 2 sum p q."""
    c1 = C.reshape(3, -1).sum(1); v1 = V.reshape(3, -1).sum(1)
    return 2 - 2 * (c1 * v1).sum()


def mutual_information(joint, J, n):
    """Mutual information between the J counts and the J digits, minus its bias for independent data."""
    M = joint.reshape(3 ** J, 3 ** J)
    C, V = M.sum(1), M.sum(0)
    P = np.outer(C, V)
    m = M > 0
    mi = (M[m] * np.log(M[m] / P[m])).sum()
    dc, dv = (C > 0).sum(), (V > 0).sum()
    return mi - (dc - 1) * (dv - 1) / (2 * n)
