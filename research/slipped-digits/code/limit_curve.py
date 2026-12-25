"""What kind of number is the growth of the limit rule? See ../WHAT_KIND_OF_NUMBER.md.

  python3 limit_curve.py check     the exact equations, the curve, and the degrees 12 and 28 (needs numpy, sympy, mpmath)
  python3 limit_curve.py eliminate the degree-28 polynomial by exact elimination (needs cypari)
  python3 limit_curve.py search K DIGITS DEGREE...
                                   growth of the K-count model to many digits, then an integer polynomial of at most
                                   the given degree, by lattice reduction (needs python-flint; K = 3 to degree 160: 20 min)
Written for this repository.
"""
import os
import sys

import numpy as np
import sympy as sp

import slip_limit as sl

L, s = sp.symbols('L s')
CURVE = L**3*(L - 1)**2 + 8*L**2*s**3 + 20*L**2*s**2 + 8*L**2*s - 24*L*s**2 - 24*L*s + 16*s
PAIRS = [(a, b) for a in range(3) for b in range(3) if a != b]
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'limit_model_degree_28.txt')


def shares():
    """Shares of 1, 2, 3 among counts and digits, from the growth L and the share s of the count 3."""
    p2 = 2/L - 1 - 2*s
    p = [1 - p2 - s, p2, s]
    return p, [x/(L - 1 + 2*x) for x in p]


def pairs():
    """Shares of 11 and 22 among neighbouring counts at any steady state (formulas: ChatGPT, issue 76)."""
    q = shares()[1]
    x = (L*s*(1 - 2*q[1]) + (L - 1)*q[1])/(q[0] + (L - 1)*q[1])
    return x, (L - 1)*(x - 1) + 2*L*s


def two_count_model():
    """The one equation that holds only in the model with two counts tracked: 22 by the Markov rule.
    Counts are taken mirror-symmetric, as they are in the model's steady state."""
    p, _ = shares()
    x, y = pairs()
    c13 = (p[0] - x - p[1] + y + s)/2
    c = [[x, p[0] - x - c13, c13], [p[0] - x - c13, y, s - c13], [c13, s - c13, 0]]
    gap = [(L - 1)/(L - 1 + 2*z) for z in p]          # share of neighbouring digits {a, b} missing this symbol
    return L*y - sum(gap[3-a-b]*(p[a] - c[a][a])*c[a][b]/p[a] for a, b in PAIRS)


def count_and_digit_pairs(C, V, K):
    dense = np.zeros(3**K)
    dense[(sl.digit_words(K) * sl.code(K)).sum(1)] = V
    return [z.reshape(9, -1).sum(1).reshape(3, 3) for z in (C, dense)]


def lopsided(starts=60, K=4):
    """Largest errors over random starts: digit pairs unsymmetric after one step; the equations for 11 and for 3
    in the step after that; and how unsymmetric the count pairs were."""
    rng, worst = np.random.default_rng(5), np.zeros(4)
    for n in range(starts):
        step = sl.Step(K)
        C, V, _ = step(*sl.random_start(K, rng, (.1, .5, 1)[n % 3]))
        c, d = count_and_digit_pairs(C, V, K)
        C, V, g = step(C, V)
        new = count_and_digit_pairs(C, V, K)[0]
        p, q, both = c.sum(1), d.sum(1), np.diag(c)
        worst = np.maximum(worst, [abs(d - d.T).max(), abs(g*new[0, 0] - ((1 - 2*q)*(p + both)).sum()),
                                   abs(g*new[2].sum() - (q*both).sum()), abs(c - c.T).max()])
    return worst


def growth_root(poly, near):
    return min(sp.Poly(poly, L).nroots(n=30, maxsteps=500), key=lambda r: abs(r - near))


def check():
    bad = 0

    def test(name, ok, note=''):
        nonlocal bad
        print('PASS' if ok else 'FAIL', name, note)
        bad += not ok

    p, q = shares()
    test('the curve follows from the mean count and the digit shares',
         sp.expand(sp.numer(sp.together(sum(q) - 1)) - CURVE) == 0 or sp.expand(sp.numer(sp.together(sum(q) - 1)) + CURVE) == 0)
    test('the curve is irreducible over the rationals', len(sp.factor_list(CURVE)[1]) == 1)
    X, Y = pairs()
    markov = two_count_model()
    for K in (4, 6):
        C, V, g = sl.steady(K)
        c, v = count_and_digit_pairs(C, V, K)
        pc, qc, at = c.sum(1), v.sum(1), {L: g, s: c[2].sum()}
        errors = [pc @ [1, 2, 3] - 2/g, (pc/(g - 1 + 2*pc)).sum() - 1, float(CURVE.subs(at)), c[2, 2],
                  g*pc[2] - sum(c[a, a]*qc[a] for a in range(3)),
                  abs(v - v.T).max(),
                  float(X.subs(at)) - c[0, 0], float(Y.subs(at)) - c[1, 1]]
        test('exact equations at the steady state, windows of %d' % K, max(map(abs, errors)) < 1e-11,
             '(largest error %.0e)' % max(map(abs, errors)))
    e = lopsided()
    test('pair equations from 60 lopsided starts', e[:3].max() < 1e-12 < 1e-2 < e[3],
         '(largest error %.0e, counts up to %.3f from symmetric)' % (e[:3].max(), e[3]))
    # one count tracked: neighbouring counts independent
    one = sp.numer(sp.together(L*s - sum(p[i]**2*q[i] for i in range(3))))
    fac = [f for f, _ in sp.factor_list(sp.resultant(one, CURVE, s))[1] if abs(complex(growth_root(f, 1.2674851237627)) - 1.2674851237627) < 1e-10]
    test('one count tracked: degree 12', len(fac) == 1 and sp.degree(fac[0], L) == 12 and sp.LC(fac[0], L) == 18)
    # two counts tracked: the saved polynomial, against the elimination modulo a prime and the simulated growth
    H = sp.Poly([int(t) for t in open(DATA).read().split('\n') if t and t[0] != '#'], L)
    root = growth_root(H, 1.2655083160208)
    test('two counts tracked: degree 28, irreducible', H.degree() == 28 and H.is_irreducible)
    test('two counts tracked: its root is the growth of the model', abs(complex(root) - sl.steady_markov2()) < 1e-11, str(root)[:18])
    N = sp.numer(sp.together(markov))
    sols = [r for r in sp.Poly(CURVE.subs(L, sp.Float(str(growth_root(H, 1.2655083160208)), 30)), s).nroots(n=25) if abs(complex(r) - .1228) < .003]
    val = abs(complex((N/sp.denom(sp.together(markov))).subs({L: root, s: sols[0]}).evalf(25)))
    test('two counts tracked: all equations hold at that root', val < 1e-15, '(error %.0e)' % val)
    print('limit curve: %s' % ('%d FAILED' % bad if bad else 'all checks passed'))
    return bool(bad)


def eliminate():
    """The degree-28 polynomial by exact elimination (needs cypari; a few seconds)."""
    import cypari
    pari = cypari.pari
    t = lambda e: pari(str(sp.expand(e)).replace('**', '^'))
    R = pari.polresultant(t(sp.numer(sp.together(two_count_model()))), t(CURVE), 's')
    for f, e in zip(*pari.factor(R)):
        print('degree', pari.poldegree(f), 'multiplicity', e)
        if pari.poldegree(f) == 28:
            print('\n'.join(str(x) for x in pari.Vec(f)))


def digits(K, n):
    """Growth of the K-count model to n digits: Newton steps with a fixed double-precision Jacobian."""
    from flint import arb, ctx, fmpz
    C, V, _ = sl.steady(K) if K > 2 else sl.steady_markov2(True)
    ci, vi, a, b = sl.transitions(np.arange(3**(K+1))[:, None] // sl.code(K+1) % 3, K)
    sup = np.nonzero(C > 1e-13)[0]
    at, nC, nV = {int(x): i for i, x in enumerate(sup)}, len(sup), len(V)
    words = [(w, w//3, w % 3**K, (w//3) % 3**(K-1)) for w in range(3**(K+1)) if w//3 in at and w % 3**K in at]
    ok = {w[0] for w in words}
    group = {}
    for i, j, x, y in zip(ci.tolist(), vi.tolist(), a.tolist(), b.tolist()):
        if i in ok:
            group.setdefault((i, j), []).append((at[x], nC + y))

    def step(z, zero):
        mid = {}
        for w, i in at.items():
            mid[w//3] = mid.get(w//3, zero) + z[i]
        ex = {w: z[at[l]]*z[at[r]]/mid[m] for w, l, r, m in words}
        out = [zero]*(nC + nV)
        for (i, j), targets in group.items():
            m = ex[i]*z[nC + j]
            for u, y in targets:
                out[u] += m
                out[y] += m
        growth = sum(out[:nC], zero)
        return [t/growth for t in out], growth

    z0 = np.concatenate([C[sup], V])
    J = np.array([(np.array(step(list(z0 + h), 0.)[0]) - np.array(step(list(z0 - h), 0.)[0]))/2e-6 for h in 1e-6*np.eye(len(z0))]).T
    M = [[fmpz(int(round(t*2**40))) for t in r] for r in np.linalg.inv(np.eye(len(z0)) - J)]
    ctx.dps = n + 30
    z, small, unit = [arb(float(t)) for t in z0], arb(10)**-(n + 10), arb(2)**-40
    while True:
        y, growth = step(z, arb(0))
        d = [(p - q).mid() for p, q in zip(y, z)]
        if max(d, key=abs) < small and min(d) > -small:
            return growth.mid()
        z = [(t + sum((m*u for m, u in zip(r, d)), arb(0))*unit).mid() for t, r in zip(z, M)]


def search(K, n, degrees):
    from flint import arb, fmpz_mat, fmpz_poly
    g = digits(K, n)
    print('growth', g.str(40, radius=False), flush=True)
    for d in degrees:
        rows, power = [], arb(10)**n
        for i in range(d + 1):
            rows.append([int(i == j) for j in range(d + 1)] + [power.floor().unique_fmpz()])
            power = (power*g).mid()
        reduced = fmpz_mat(rows).lll()
        v = [reduced[0, j] for j in range(d + 1)]
        size = max(len(str(abs(int(t)))) for t in v)
        print('degree up to %d: smallest coefficients %d digits, by chance %d' % (d, size, n//(d + 1)), flush=True)
        if size < .7*n/(d + 1):
            print('FOUND, factor degrees', [(f.degree(), e) for f, e in fmpz_poly(v).factor()[1]])
            return


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if mode == 'check':
        sys.exit(check())
    if mode == 'eliminate':
        eliminate()
    if mode == 'search':
        search(int(sys.argv[2]), int(sys.argv[3]), [int(t) for t in sys.argv[4:]])
