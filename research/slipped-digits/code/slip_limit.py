"""The limit rule for very large slips. See ../SLIP_LIMIT.md.

A state is a pair: the law of K neighbouring counts and the law of K neighbouring digits,
drawn independently of each other. One step writes  c1 v1 c2 v2 ...  and reads off its runs.

  python3 slip_limit.py check          quick tests (exit code 1 on failure)
  python3 slip_limit.py digits K       the steady growth with windows of length K (K <= 9)
  python3 slip_limit.py starts K N     N random starts: do they reach the same state?
  python3 slip_limit.py blocks K       how pieces of each range feed each other (K <= 7)

Symbols 1, 2, 3 are stored as 0, 1, 2. Floating point throughout: numerical evidence, not proof.
"""
import itertools
import sys

import numpy as np

np.set_printoptions(linewidth=170, precision=3, suppress=True)


def code(k):
    return 3 ** np.arange(k - 1, -1, -1)


def digit_words(k):
    return np.array([w for w in itertools.product(range(3), repeat=k)
                     if all(a != b for a, b in zip(w, w[1:]))])


def runs(c, v, inserted, k):
    """First k runs of  c0 v0 c1 v1 ... , row by row. Row: k+1 counts, k digits.
    Start at the run of v0, or at the inserted count c1 (rows without one are dropped)."""
    n, r = len(c), np.arange(len(c))
    cnt, dig = np.zeros((2, n, 2 * k + 1), np.int8)
    size, ok = np.zeros(n, int), np.ones(n, bool)
    for j in range(k):
        if not (inserted and j == 0):
            cnt[r[ok], size[ok]] = (c[ok, j] == v[ok, j]).astype(np.int8) + (c[ok, j + 1] == v[ok, j])
            dig[r[ok], size[ok]] = v[ok, j]
            size[ok] += 1
        if j < k - 1:
            extra = (c[:, j + 1] != v[:, j]) & (c[:, j + 1] != v[:, j + 1])
            if inserted and j == 0:
                ok = extra.copy()
            m = extra & ok
            dig[r[m], size[m]] = c[m, j + 1]
            size[m] += 1
    return ok, cnt[:, :k], dig[:, :k]


def transitions(c, k):
    """For all given count words (length k+1) and all digit words (length k):
    (count row, digit row, new count word, new digit row)."""
    v = digit_words(k)
    nv, vk = len(v), (v * code(k)).sum(1)
    out = []
    block = max(1, 400000 // nv)
    for a in range(0, len(c), block):
        part = c[a:a + block]
        cc, vv, i = np.repeat(part, nv, 0), np.tile(v, (len(part), 1)), np.arange(len(part) * nv)
        for inserted in (0, 1):
            ok, cn, dg = runs(cc, vv, inserted, k)
            out.append((a + i[ok] // nv, i[ok] % nv, (cn[ok] * code(k)).sum(1),
                        np.searchsorted(vk, (dg[ok] * code(k)).sum(1))))
    return [np.concatenate(x) for x in zip(*out)]


def extend(x):
    """Law of k symbols -> law of k+1, by the Markov rule."""
    f = x.reshape(-1, 3)
    d = f.sum(1)
    cond = np.divide(f, d[:, None], out=np.zeros_like(f), where=d[:, None] > 0)
    return (x[:, None] * np.tile(cond, (3, 1))).ravel()


class Step:
    """The limit rule on windows of length k, longer windows by the Markov rule."""

    def __init__(self, k):
        self.k, self.v, self.support = k, digit_words(k), None

    def __call__(self, C, V):
        E = extend(C)
        s = np.nonzero(E > 1e-15)[0]
        if self.support is None or not np.array_equal(self.support, s):
            self.support = s
            self.t = transitions(s[:, None] // code(self.k + 1) % 3, self.k)
        ci, vi, a, b = self.t
        w = E[s][ci] * V[vi]
        growth = w.sum()
        return np.bincount(a, w, 3 ** self.k) / growth, np.bincount(b, w, len(V)) / growth, growth


def steady(K):
    C, V = np.full(27, 1 / 27), np.full(12, 1 / 12)
    for k in range(3, K + 1):
        if k > 3:
            full = np.zeros(3 ** (k - 1))
            full[(digit_words(k - 1) * code(k - 1)).sum(1)] = V
            C, V = extend(C), extend(full)[(digit_words(k) * code(k)).sum(1)]
        step = Step(k)
        for _ in range(60):
            C, V, growth = step(C, V)
    return C, V, growth


def steady_markov2(state=False):
    """The steady state when only pairs of neighbouring counts and digits are tracked."""
    C, V, step = np.full(9, 1 / 9), np.full(6, 1 / 6), Step(2)
    for _ in range(120):
        C, V, growth = step(C, V)
    return (C, V, growth) if state else growth


def random_start(k, rng, spread):
    """A random Markov chain of counts, and one of digits."""
    A = rng.dirichlet([spread] * 3, 3) + 1e-6
    B = (rng.dirichlet([spread] * 3, 3) + 1e-3) * (1 - np.eye(3))
    out = []
    for M, words in ((A, np.array(list(itertools.product(range(3), repeat=k)))), (B, digit_words(k))):
        M = M / M.sum(1)[:, None]
        s = np.linalg.lstsq(np.vstack([M.T - np.eye(3), np.ones(3)]), np.array([0, 0, 0, 1.]), rcond=None)[0]
        p = s[words[:, 0]]
        for j in range(k - 1):
            p = p * M[words[:, j], words[:, j + 1]]
        out.append(p / p.sum())
    return out


def starts(k, n):
    C, V, _ = steady(k)
    rng, step, worst = np.random.default_rng(1), Step(k), 0
    for i in range(n):
        c, v = random_start(k, rng, (.03, .1, 1)[i % 3])
        for _ in range(100):
            c, v, _ = step(c, v)
        worst = max(worst, abs(c - C).sum() + abs(v - V).sum())
    return worst


# ---- pieces by range ---------------------------------------------------------------------

class Words:
    """All words of each length with their steady probabilities, and the ways to extend them."""

    def __init__(self, law, K, digits):
        self.digits, self.K, self.w, self.ix, self.p, self.memo = digits, K, {}, {}, {}, {}
        for k in range(K + 1):
            ws = [w for w in itertools.product(range(3), repeat=k)
                  if not digits or all(a != b for a, b in zip(w, w[1:]))]
            self.w[k], self.ix[k] = ws, {w: i for i, w in enumerate(ws)}
        self.p[K] = law
        for k in range(K - 1, -1, -1):
            self.p[k] = np.bincount([self.ix[k][w[:k]] for w in self.w[k + 1]], self.p[k + 1], len(self.w[k]))

    def next(self, y, right):
        """Law of the symbol after (or before) y, from the longest part of y that occurs."""
        if (y, right) not in self.memo:
            z = y
            while z and self.p[len(z)][self.ix[len(z)][z]] <= 1e-14:
                z = z[1:] if right else z[:-1]
            q = np.zeros(3)
            for a in range(3):
                w = z + (a,) if right else (a,) + z
                if w in self.ix[len(w)]:
                    q[a] = self.p[len(w)][self.ix[len(w)][w]]
            self.memo[y, right] = q / q.sum()
        return self.memo[y, right]

    def grow(self, d, order, right):
        e = {}
        for w, x in d.items():
            q = self.next((w[len(w) - order:] if right else w[:order]) if order else (), right)
            for a in range(3):
                if q[a]:
                    u = w + (a,) if right else (a,) + w
                    e[u] = e.get(u, 0) + x * q[a]
        return e

    def place(self, d, k, m, order):
        """All ways to put a signed law of k-words inside an m-word."""
        total, base = {}, d
        for right in range(m - k + 1):
            e = base
            for _ in range(m - k - right):
                e = self.grow(e, order, False)
            for w, x in e.items():
                total[w] = total.get(w, 0) + x
            if right < m - k:
                base = self.grow(base, order, True)
        return total

    def matrix(self, k, m):
        """Piece of range k -> its share in the law of m-words."""
        M = np.zeros((len(self.w[m]), len(self.w[k])))
        for c, w in enumerate(self.w[k]):
            if k == 1 and self.digits and m > 1:
                # neighbours differ, so a change of single digits fixes a symmetric change of pairs
                pairs = {(a, b): -1. for a in range(3) for b in range(3) if a != b and 3 - a - b == w[0]}
                d = self.place(pairs, 2, m, 1)
                if m > 2:  # minus the overlaps: single digits strictly inside
                    ends = {}
                    for n in (0, m - 1):
                        e = {w: 1.}
                        for _ in range(n):
                            e = self.grow(e, 1, True)
                        for _ in range(m - 1 - n):
                            e = self.grow(e, 1, False)
                        for u, x in e.items():
                            ends[u] = ends.get(u, 0) + x
                    for u, x in self.place({w: 1.}, 1, m, 1).items():
                        d[u] = d.get(u, 0) - x
                    for u, x in ends.items():
                        d[u] = d.get(u, 0) + x
            else:
                d = self.place({w: 1.}, k, m, max(k - 1, 1) if self.digits else k - 1)
            for u, x in d.items():
                M[self.ix[m][u], c] += x
        return M

    def centre(self, k):
        """Projection onto signed laws whose sums over the first and over the last symbol vanish."""
        ws, n = self.w[k], len(self.w[k])
        if k == 1:
            return np.eye(n) - self.p[1][:, None]
        if k == 2 and self.digits:
            S = np.array([[w[i] == a for w in ws] for i in (0, 1) for a in range(3)], float)
            return np.eye(n) - np.linalg.pinv(S) @ S
        R, L = np.zeros((2, n, n))
        for c, w in enumerate(ws):
            r, l = self.next(w[1:-1], True), self.next(w[1:-1], False)
            for a in range(3):
                if r[a]:
                    R[self.ix[k][w[:-1] + (a,)], c] += r[a]
                if l[a]:
                    L[self.ix[k][(a,) + w[1:]], c] += l[a]
        return (np.eye(n) - L) @ (np.eye(n) - R)


def blocks(K):
    """Derivative of the limit rule at the steady state, sorted by range.
    Returns {(kind out, j, kind in, k): matrix} for j < K, k <= K."""
    C, V, growth = steady(K)
    J = K - 1
    S = {'C': Words(C, K, False), 'V': Words(V, K, True)}
    ci, vi, a, b = transitions(np.array(S['C'].w[K]), J)
    nC, nV = 3 ** J, len(S['V'].w[J])
    A, B = np.zeros((nC + nV, 3 ** K)), np.zeros((nC + nV, nV))
    for t in (a, nC + b):
        np.add.at(A, (t, ci), S['V'].p[J][vi])
        np.add.at(B, (t, vi), C[ci])
    B = B[:, [S['V'].ix[J][w[:J]] for w in S['V'].w[K]]]
    X = np.concatenate([S['C'].p[J], S['V'].p[J]])
    err = max(abs(A @ C / growth - X).max(), abs(B @ V / growth - X).max())
    A, B = [(M - np.outer(X, M[:nC].sum(0))) / growth for M in (A, B)]
    D = {('C', 'C'): A[:nC], ('V', 'C'): A[nC:], ('C', 'V'): B[:nC], ('V', 'V'): B[nC:]}
    take, put = {}, {}
    for o, s in S.items():
        for k in range(1, K + 1):
            put[o, k] = s.matrix(k, K) @ s.centre(k)
        for j in range(1, J + 1):
            M = np.zeros((len(s.w[j]), len(s.w[J])))
            for c, w in enumerate(s.w[J]):
                M[s.ix[j][w[:j]], c] = 1
            for k in range(1, j):
                M -= s.matrix(k, j) @ take[o, k]
            take[o, j] = M
    return {(o, j, i, k): take[o, j] @ (D[o, i] @ put[i, k])
            for o in 'CV' for i in 'CV' for j in range(1, J + 1) for k in range(1, K + 1)}, err


def radius(M):
    return max(abs(np.linalg.eigvals(M)))


def whole(B, J):
    names = [(o, k) for k in range(1, J + 1) for o in 'CV']
    return radius(np.block([[B[o, j, i, k] for i, k in names] for o, j in names]))


def size(M):
    return abs(M).sum(0).max()


# ---- checks --------------------------------------------------------------------------------

def check():
    bad = []

    def test(name, ok, note=''):
        print('PASS' if ok else 'FAIL', name, note)
        if not ok:
            bad.append(name)

    # 1. the rule against real words: independent rows of a long circle, runs read off directly
    rng, n, k = np.random.default_rng(3), 400000, 3
    c = rng.choice(3, n, p=[.5, .3, .2])
    v = np.cumsum(rng.integers(1, 3, n)) % 3
    v[-1] = next(a for a in range(3) if a != v[-2] and a != v[0])
    word = np.stack([c, v], 1).ravel()
    word = np.roll(word, -np.nonzero(word != np.roll(word, 1))[0][0])
    first = np.nonzero(word != np.roll(word, 1))[0]
    length, digit = np.diff(np.append(first, 2 * n)) - 1, word[first]
    P = np.array([.5, .3, .2])
    C = np.einsum('i,j,k->ijk', P, P, P).ravel()
    C2, V2, g = Step(k)(C, np.full(12, 1 / 12))
    freq = lambda x: np.bincount(sum(np.roll(x, -i) * 3 ** (k - 1 - i) for i in range(k)), minlength=27) / len(x)
    dk = (digit_words(k) * code(k)).sum(1)
    e = max(abs(freq(length) - C2).max(), abs(freq(digit)[dk] - V2).max(), abs(len(first) / n - g))
    test('one step agrees with a random word of 800,000 symbols', e < .004, '(largest difference %.4f)' % e)

    # 2. the last case of the existence proof: no steady state without growth
    ok = True
    for a, b in ((0, 1), (0, 2), (1, 2)):
        for s in (0, 1):
            cs, vs = [(a, b)[(i + s) % 2] for i in range(8)], [(a, b)[i % 2] for i in range(8)]
            ok &= {1 + (cs[i] == vs[i]) + (cs[i + 1] == vs[i]) for i in range(7)} == {2}
    for x in (0, 1, 2):
        for others in itertools.product([d for d in range(3) if d != x], repeat=2):
            ok &= {1 + 2 * (x == d) for d in (x,) + others} == {1, 3}
    test('cases of the proof that the steady growth is above 1', ok)

    # 3. steady growth, known digits
    for k, value in ((3, 1.2653973711), (4, 1.2654096010), (5, 1.2654103014)):
        g = steady(k)[2]
        test('steady growth, windows of %d' % k, abs(g - value) < 1e-9, '%.10f' % g)

    # 4. all starts lead to the same state
    d = starts(4, 12)
    test('12 random starts reach the same state', d < 1e-10, '(largest distance %.0e)' % d)

    # 5. the range rule, and the rate against a direct measurement
    B, err = blocks(5)
    test('steady state is fixed', err < 1e-12)
    zero = max(size(M) for (o, j, i, k), M in B.items()
               if (i == 'V' and j < k) or (i == 'C' and o == 'C' and j < k - 1) or (i == 'C' and o == 'V' and 1 < k and j <= k))
    test('range rule: forbidden links vanish', zero < 1e-10, '(largest %.0e)' % zero)
    r = whole(B, 4)
    C, V, _ = steady(5)
    step, (x, y) = Step(5), random_start(5, rng, 1)
    dist = []
    for _ in range(30):
        x, y, _ = step(x, y)
        dist.append(abs(x - C).sum() + abs(y - V).sum())
    direct = (dist[29] / dist[17]) ** (1 / 12)
    test('shrink rate, two ways', abs(r - direct) < .002, '%.4f and %.4f' % (r, direct))
    print('slip limit: %s' % ('%d FAILED' % len(bad) if bad else 'all checks passed'))
    return bool(bad)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if mode == 'check':
        sys.exit(check())
    K = int(sys.argv[2])
    if mode == 'digits':
        C, V, g = steady(K)
        print('K = %d  growth %.15f' % (K, g))
        print('shares of 1, 2, 3 among counts', np.round(C.reshape(3, -1).sum(1), 6),
              'and digits', np.round(V.reshape(3, -1).sum(1), 6))
    elif mode == 'starts':
        print('largest distance after 100 steps: %.1e' % starts(K, int(sys.argv[3])))
    elif mode == 'blocks':
        B, _ = blocks(K)
        for i in 'CV':
            for o in 'CV':
                print({'C': 'count', 'V': 'digit'}[i], 'pieces (columns, range k) ->', {'C': 'counts', 'V': 'digits'}[o], '(rows, range j): size')
                print(np.array([[size(B[o, j, i, k]) for k in range(1, K + 1)] for j in range(1, K)]))
        for i in 'CV':
            print({'C': 'counts', 'V': 'digits'}[i], 'to themselves, long-run factor per step:',
                  np.array([radius(B[i, k, i, k]) for k in range(1, K)]))
        print('everything together: %.4f per step' % whole(B, K - 1))
