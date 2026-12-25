"""Why the approach is a damped wave: decay rates in the limit state.  See ONE_STEP.md, part 5.  [Numerical]

mu   eigenvalues of the chain of runs that one step makes from the limit state: the dependence between a run's digit
     and the count d runs on is a sum of terms mu^d.
nu   growth per place of the sum over all paths in which every insertion carries a factor mu. The dependence that one
     generation creates at slip S is then a sum of terms nu^S.

  python3 rates.py        limit state as Markov chains of order 2, 3, 4; about 1 minute
"""
import numpy as np

import one_generation as O

for m in (2, 3, 4):
    st = O.setup(m)
    n = len(st['cs']) * len(st['vs'])
    T = np.kron(st['TC'], st['TV'])                                 # places: state = (count word, digit word)
    ins = st['ins'].ravel()
    ix = np.nonzero(ins)[0]
    N = n + len(ix)
    U = np.zeros((N, N))                                            # runs: a place, or the inserted run after it
    for i in range(n):
        if ins[i]:
            U[i, n + np.searchsorted(ix, i)] = 1
        else:
            U[i, :n] = T[i]
    U[n:, :n] = T[ix]
    mu = np.linalg.eigvals(U)
    mu = [z for z in mu[np.argsort(-abs(mu))] if abs(z) > 0.25 and abs(z - 1) > 1e-9 and z.imag > -1e-12][:8]
    rows = []
    for z in mu:
        # dependence at slip S sums over S = places + insertions: one place counts 1, an insertion counts 1 more
        M = np.zeros((2 * n, 2 * n), complex)
        M[:n, :n], M[:n, n:], M[n:, :n] = (T * ~ins[:, None]).T, z * (T * ins[:, None]).T, np.eye(n)
        if n < 900:
            w = np.linalg.eigvals(M)
            w = w[np.argmax(abs(w))]
        else:                                                       # power iteration
            v = np.random.default_rng(1).standard_normal(2 * n) + 0j
            for _ in range(400):
                v = M @ v
                v /= np.linalg.norm(v)
            w = v.conj() @ (M @ v)
        rows.append((z, w))
    print('chains of order %d' % m)
    for z, w in sorted(rows, key=lambda t: -abs(t[1])):
        a = abs(np.angle(w))
        print('   mu: size %.3f, angle %5.1f   ->   nu: size %.4f, angle %5.2f   (%s)' % (
            abs(z), abs(np.degrees(np.angle(z))), abs(w), np.degrees(a),
            'changes sign every %.1f slips' % (np.pi / a) if a > 1e-6 else 'no sign change'))
