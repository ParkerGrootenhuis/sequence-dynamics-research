"""Exactly one steady state: the closing step. See ../ONE_STATE.md, parts 4 and 5.   python3 one_state.py [f [DIR]]

Reads ../data/one-state (one_state_tables.py, one_state_links.py) and the links in ../data/ladder. f > 1 makes every number of the tables
and links worse by this factor, to see the margin. With DIR, tables found there are used instead of the stored ones. Two endings are
printed: two arbitrary steady states against each other, and any steady state against the true one of PROVEN_DIGITS.md, which leaves
more room. Written for this repository.

X: any steady state. X0: stored reference (steady on words up to 15 letters). a[n], b[n]: bounds of the l1 distance on n counts, n digits.
Exact identity (suggested by ChatGPT):   g d = B(dC, V0) + B(C, dV) - (g - g0) X0 ,  g growth of X.
"""
import json, os, sys
import numpy as np
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); ONE = os.path.join(HERE, 'one-state'); W = float(sys.argv[1]) if len(sys.argv) > 1 else 1.
NEW = sys.argv[2] if len(sys.argv) > 2 else ONE
G0 = 1.265410303807134; UP = 1+1e-9; SL = 2e-9                      # SL: distance between the stored laws of 12, 14 and 15 places on words of up to 13 letters, and rounding
FAR = 2e-3                                                          # the same on words of 14 to 16 letters: the links come from the 14-place state, X0 is the 15-place state (measured: at most .0012)
slack = lambda n: FAR if n >= 14 else SL
T = {K: json.load(open(os.path.join(NEW if os.path.exists(os.path.join(NEW, 'table_%d.json' % K)) else ONE, 'table_%d.json' % K))) for K in range(4, 10)}
def bad(x): return [bad(y) for y in x] if isinstance(x, list) else x*W
T = {K: {t: {k: bad(v) for k, v in r.items()} for t, r in d.items() if isinstance(r, dict)} for K, d in T.items()}
cc, cv, vv, one, none = {}, {}, {}, {}, {}
for f in ('links_counts', 'links_digits'):
    for l in open(os.path.join(HERE, 'ladder', f)):
        t = l.split()
        if t[0] == 'C': cc[int(t[1]), int(t[2])] = float(t[3])*G0*W; cv[int(t[1]), int(t[2])] = float(t[4])*G0*W
        elif t[0] == 'V': vv[int(t[1]), int(t[2])] = float(t[3])*G0*W
        elif t[0] == 'U1': one[int(t[1])] = float(t[2])*G0*W
        else: none[int(t[1])] = float(t[2])*G0*W
# every combination of lengths that can occur must have an entry: j counts give at most 2j-1 new counts and 2j+1 new digits, m digits at most 2m-1 and 2m-1
for n in range(8, 17):
    for j in range((n+2)//2, min(n, 15)+1): assert (n, j) in cc and cc[n, j] > 0 or j > 15, ('counts', n, j)
    for j in range(n//2, n): assert cv.get((n, j), 0.) > 0, ('digits', n, j)
INS = {int(k): v for k, v in json.load(open(os.path.join(ONE, 'insertions.json'))).items()}
few = lambda m, i: min(1., W*sum(INS[m][:i+1])) if i >= 0 else 0.
NONE_C = lambda gaps: cc[min(gaps, 13)+1, min(gaps, 13)+2]                          # given counts: chance of no insertion in so many gaps, worst word (n outputs, n+1 counts, n-1 gaps)
# expected outputs, with digits (counts) drawn from the stored law; 0 if impossible. n outputs from exactly j given counts / m given digits
def Gc(n, j): return (cc[n, n] if (n, n) in cc and n <= 15 else one[min(n-2, 14)]) if j == n else NONE_C(n-1) if j == n+1 else cc.get((n, j), 0.)
def Gv(n, j): return cv.get((n, j), 0.)
def Hh(n, m): return none[n-3 if n-3 <= 12 else 12] if m == n and n > 12 else vv.get((n, m), 0.)
N = 16
a = {n: 2. for n in range(1, N+3)}; b = dict(a)
a.update({1: .012, 2: .049}); b.update({1: .005, 2: .011, 3: .019})                  # TRAPPED.md, enclosed by balls: .0112 .0464 .0042 .0083 .0181
def dgrow(): return min(.00102, .17*a[1]+.43*b[1]+a[1]*b[1])
def low(D, n, x):
    if x*UP+0. < D[n]: D[n] = x*UP; return True
    return False
def line(y, e):
    """largest over the columns of the smallest of their lines value + slope*e: see sup in one_state_tables.py"""
    return max(min(p+q*e for p, q in c) for c in y)
def levels(K):
    """tables with all cross terms"""
    eC, eV, beta = a[K-2], b[K-1], b[K]; dl = dgrow()/G0; ch = False; val = lambda y: line(y, eC) if isinstance(y, list) else y
    for t, r in T[K].items():
        if 'nn' not in r: continue
        n = int(t.split()[0][1:]); D = a if t[0] == 'a' else b
        q = val(r['nn'])+r['kn']*eC+dl*r['gnv']; rest = val(r['lin'])+val(r['nk'])*eV+r['kk']*eC*eV+dl*(val(r['gn'])+r['gk']*eC+r['gkv']*eV)+r['add']+SL
        x = rest+q*beta
        if t[0] == 'b' and n == K and q < 1: x = min(x, rest/(1-q))
        ch |= low(D, n, x)
    return ch
def light(K):
    """tables with the linear part; quadratic part bounded with the links"""
    dl = dgrow(); qq = a[1]*b[1]; ch = False
    nc = (b[K]*(2*Hh(K, K)+a[K-1]/2)+2*b[K-1]*min(2., a[K+1])+qq+dl*a[K])/G0; nv = (2*a[K-1]*b[K]+qq+dl*b[K])/G0
    for t, r in T[K].items():
        D = a if t[0] == 'a' else b; x = min(line(r['lin'], a[K-2]), r['lin1']+r['dmax']*a[K-1], r['dmax']*a[K+1]); ch |= low(D, int(t[1:]), x+r['zcs']*nc+r['zvs']*nv+r['add']+SL)
    return ch
def links(n):
    dl = dgrow(); g = G0-dl; s0 = slack(n); src = {16: (.0098, .00083)}.get(n, (0., 0.)); ch = False
    h = lambda m: min(2., Hh(n, m)+s0+a[m-1]*(.5 if m == n else 1.)) if Hh(n, m) else 0.
    H = sum(h(m)*b[m] for m in range(2, n)); hn = h(n)
    sb = sum(min(2., Gv(n, j)+s0)*a[j] for j in range(1, n) if Gv(n, j))+H+dl
    if hn < g: ch |= low(b, n, (sb+G0*(src[1]+s0))/(g-hn))
    sa = sum(min(2., Gc(n, j)+s0)*a[j] for j in range(1, n) if Gc(n, j))+H+hn*b[n]+dl; e = min(2*(few(n-1, 0)+s0)+NONE_C(n-1)*a[n-1]/2 if n-1 <= 13 else 9., (NONE_C(n-1)+s0)*a[n+1]); s = Gc(n, n)+s0
    if s < g: ch |= low(a, n, (sa+e+G0*(src[0]+s0))/(g-s))
    return ch
def shrink():
    for _ in range(4000):
        old = (dict(a), dict(b))
        for K in range(4, 10): levels(K)
        for K in (8, 9): light(K)
        for n in range(8, N+1): links(n)
        for D in (a, b):
            for n in range(N+1, 0, -1): D[n] = min(D[n], D[n+1])
        if all(old[i][n]-D[n] <= 1e-7*D[n] for i, D in enumerate((a, b)) for n in D): return
# ------------------------------------------------ two steady states X and Y. Either both are arbitrary, so both lie within (a, b) of X0; or Y is the true one of
# PROVEN_DIGITS.md, which lies within (BA, BB) of X0
BA = {10: 5.6e-6, 11: 1.6e-5, 12: 4.6e-5, 13: 2.1e-4, 14: 1.8e-3, 15: .017, 16: .19}; BB = {10: 2.1e-6, 11: 5.1e-6, 12: 1.3e-5, 13: 4.9e-5, 14: 4.9e-4, 15: 4.1e-3, 16: .04}
def unique(TOP, true):
    """Differences A_n, B_n of X and Y in units of A_(TOP+1): linear system, certified by a vector w with M w + k < w"""
    K = 9; ba = (lambda n: BA[max(n, 10)]) if true else (lambda n: a[n]*UP); bb = (lambda n: BB[max(n, 10)]) if true else (lambda n: b[n]*UP); rl = dgrow()+1e-6; g = G0-rl; S = TOP; ia = lambda n: n-1; ib = lambda n: S+n-1
    M = np.zeros((2*S, 2*S)); k = np.zeros(2*S); wa, wb = .17+a[1]+b[1]+1e-5, .43+a[1]+b[1]+1e-5                # |growth difference| <= wa A_1 + wb B_1
    for n in range(1, K): M[ia(n), ia(n+1)] = 1; M[ib(n), ib(n+1)] = 1
    for t, r in T[K].items():
        if 'zcs' not in r: continue
        n = int(t[1:]); row = ia(n) if t[0] == 'a' else ib(n)
        if t[0] == 'b' and n == K: continue
        M[row] = 0; box = ba(K)+bb(K); z = r['zcs']+r['zvs']
        M[row, ia(K+1)] += r['dmax']+r['zcs']*2*bb(K)/G0+r['add']; M[row, ib(K)] += (r['zcs']*2*a[K+1]+r['zvs']*2*a[K-1]+z*rl)/G0+r['add']; M[row, ia(K-1)] += r['zvs']*2*bb(K)/G0; M[row, ia(K)] += z*rl/G0+r['add']
        M[row, ia(1)] += z*(bb(1)+wa*box)/G0; M[row, ib(1)] += z*(a[1]+wb*box)/G0
    for n in range(K, TOP+1):
        s0 = slack(n)
        h = lambda m: min(2., Hh(n, m)+s0+a[m-1]*(.5 if m == n else 1.)) if Hh(n, m) else 0.
        rows = [(ib(n), Gv, n-1)]+([(ia(n), Gc, n)] if n > K else [])
        for row, Gx, last in rows:
            M[row] = 0
            for m in range(2, n+1): M[row, ib(m)] += h(m)/g
            for j in range(1, last+1):
                if Gx(n, j): M[row, ia(j)] += min(2., Gx(n, j)+s0+bb(min(j+1, n)))/g
            M[row, ia(1)] += wa/g; M[row, ib(1)] += wb/g
            if row == ia(n):
                e = (NONE_C(n-1)+s0+bb(n)/2)/g
                if n < TOP: M[row, ia(n+1)] += e
                else: k[row] = e
    kk = k+1e-9; w = np.linalg.solve(np.eye(2*S)-(1+1e-6)*M, (1+1e-6)*kk); ok = (w > 0).all() and ((M@w+kk)*(1+1e-12) < w).all()
    if not ok: return False, None
    A1, B1 = w[ia(1)], w[ib(1)]                                                       # A_1 <= A1*A_(TOP+1) <= A1*A_n
    # every n > TOP at once: suppose A_(n-1) <= C A_n and B_(n-1) <= D A_n
    for C in np.arange(.02, .4, .0025):                                                # round numbers, printed exactly
        for D in np.arange(.004, .2, .0025):
            if C < w[ia(TOP)] or D < w[ib(TOP)]: continue
            L = (2*C+2*D+wa*A1+wb*B1)/g; hh = (none[12]+FAR+a[12]/2)/g; u = (one[13]+2*FAR+bb(14))/g; e = (NONE_C(13)+FAR+bb(14)/2)/g
            if hh >= 1: return False, None
            r = L/(1-hh); t = L+u+hh*r
            if t < 1 and e/(1-t)*UP <= C and r*e/(1-t)*UP <= D: return True, (TOP, w[ia(TOP)], w[ib(TOP)], C, D, e/(1-t), r*e/(1-t), t)
    return False, None
def above(x, digits=2):
    """rounded up, so that every printed number is a bound"""
    e = int(np.floor(np.log10(x)))-digits+1; return '%.*e' % (digits-1, np.ceil(x/10.**e*(1-1e-12))*10.**e)
if __name__ == '__main__':
    shrink(); f = lambda D: '  '.join('%d: %s' % (n, above(D[n])) for n in range(1, N+1)); print('any steady state, distance from the stored one\n counts', f(a), '\n digits', f(b))
    ok = False
    for true, name in ((False, 'two arbitrary steady states'), (True, 'against the state of PROVEN_DIGITS.md')):
        res = [x for x in (unique(t, true) for t in (16, 15, 14)) if x[0]]; print(name+':', 'closes' if res else 'does not close'); ok |= bool(res)
        for _, (t, x, y, C, D, c2, d2, tt) in res: print('  up to %d letters: last rung %s %s; all longer: %s <= %.4f and %s <= %.4f' % (t, above(x), above(y), above(c2, 4), C, above(d2, 4), D))
    print('EXACTLY ONE STEADY STATE' if ok else 'does not close'); sys.exit(not ok)
