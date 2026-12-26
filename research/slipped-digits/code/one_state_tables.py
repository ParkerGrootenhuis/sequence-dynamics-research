"""Tables for "exactly one steady state". See ../ONE_STATE.md, parts 2 and 3.

  LADDER_DIR=DIR python3 one_state_tables.py K [K ...]       writes DIR/table_K.json ; needs DIR/state from ladder_laws.py 12
                 python3 one_state_tables.py compare K ...   compares DIR/table_K.json with ../data/one-state
  LADDER_DIR=DIR python3 one_state_tables.py support         checks that every word left out because its stored share is 0 is impossible
Times on 16 cores: K=7 a few seconds, K=8 some minutes, K=9 about 20 minutes and 12 GB. BLOCK (default 8e7) sets the memory use.

Written from the rule itself. It shares no code with the ladder programs, or with the first version of these tables, which gave the
same numbers. The word is  c0 v0 c1 v1 c2 ...  ; counts and digits are independent and stationary; the new counts and digits are
read off its runs. Every printed number is an upper bound: the rounding of all matrix steps is measured (residuals) or bounded,
and collected in "add". Symbols 1,2,3 are stored as 0,1,2.
"""
import os, sys, time, json
import numpy as np, scipy.sparse as sp, scipy.linalg as sla
from scipy.optimize import linprog

HERE = os.environ.get('LADDER_DIR', '.')
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'one-state')
U = 2.0**-53
T0 = time.time()


def say(*a):
    print(*a, '%ds' % (time.time() - T0), flush=True)


# ------------------------------------------------------------------ the stored state
raw = open(os.path.join(HERE, 'state'), 'rb').read()
KK = int(np.frombuffer(raw, np.int32, 1)[0])
_c = np.frombuffer(raw, float, 3**KK, 4)
_v = np.frombuffer(raw, float, 3*2**(KK-1), 4 + 8*3**KK)


def turn_to_base3(k):
    """digit words are stored as first digit and turns (+1 or +2); give their base-3 codes"""
    i = np.arange(3*2**(k-1)); d = i >> (k-1); code = d.copy()
    for j in range(k-2, -1, -1):
        d = (d + 1 + ((i >> j) & 1)) % 3; code = code*3 + d
    return code


def C_law(n):
    x = _c.reshape(3**n, -1).sum(1); return x/_c.sum()


def V_law(n):
    """dense in base 3"""
    y = _v.reshape(3*2**(n-1), -1).sum(1)/_v.sum(); out = np.zeros(3**n); out[turn_to_base3(n)] = y; return out


# ------------------------------------------------------------------ the rule, event by event
def events(K, kind):
    """All ways to produce K output letters. Returns {(j, m): (count word of j letters, digit word of m letters, output word)}.
    Only the letters that are really needed are recorded."""
    done = {}

    def finish(j, m, c, v, o):
        done.setdefault((j, m), []).append((c, v, o))
    # one job = (outputs so far, j, m, count code, digit code, output code, last count, last digit) as arrays
    jobs = []
    if kind == 'counts':
        x, a = [t.ravel() for t in np.meshgrid(range(3), range(3), indexing='ij')]
        jobs.append((0, 1, 1, x, a, 0*x, x, a))                                      # a run that starts with an old digit a, count x before it
        x, a, b = [t.ravel() for t in np.meshgrid(range(3), range(3), range(3), indexing='ij')]
        k = (a != b) & (x != a) & (x != b); x, a, b = x[k], a[k], b[k]
        jobs.append((1, 1, 2, x, a*3+b, 0*x, x, b))                                   # it starts with an inserted count x between a and b: one letter, output "1" = 0
        if K == 1: finish(1, 2, x, a*3+b, 0*x)
    else:
        a = np.arange(3); jobs.append((1, 0, 1, 0*a, a, a, 0*a, a))
        x, a, b = [t.ravel() for t in np.meshgrid(range(3), range(3), range(3), indexing='ij')]
        k = (a != b) & (x != a) & (x != b); x, a, b = x[k], a[k], b[k]
        jobs.append((2, 1, 2, x, a*3+b, x*3+b, x, b))
        assert K >= 2
    pool = {}
    for J in jobs: pool.setdefault(J[:3], []).append(J[3:])
    while pool:
        key = min(pool); parts = pool.pop(key); s, j, m = key
        c, v, o, l, a = [np.concatenate(t) for t in zip(*parts)]
        if s >= K:
            if key != (1, 1, 2) or K > 1: finish(j, m, c, v, o)
            continue
        n = len(c); x = np.tile(np.arange(3), n); c, v, o, l, a = [np.repeat(t, 3) for t in (c, v, o, l, a)]
        c2 = c*3 + x
        if kind == 'counts':
            o = o*3 + (l == a) + (x == a); s += 1                                     # the run of a is now complete
            if s == K: finish(j+1, m, c2, v, o); continue
        n = len(c2); b = np.tile(np.arange(3), n); c2, v, o, x, a = [np.repeat(t, 3) for t in (c2, v, o, x, a)]
        k = b != a; c2, v, o, x, a, b = [t[k] for t in (c2, v, o, x, a, b)]
        ins = (x != a) & (x != b); v2 = v*3 + b
        for w, add in ((ins, 1), (~ins, 0)):
            cc, vv, oo, xx, bb = c2[w], v2[w], o[w], x[w], b[w]
            if kind == 'counts': pool.setdefault((s+add, j+1, m+1), []).append((cc, vv, oo*3 if add else oo, xx, bb))
            else:
                if add:
                    if s + 1 == K: finish(j+1, m+1, cc, vv, oo*3+xx); continue
                    pool.setdefault((s+2, j+1, m+1), []).append((cc, vv, (oo*3+xx)*3+bb, xx, bb))
                else: pool.setdefault((s+1, j+1, m+1), []).append((cc, vv, oo*3+bb, xx, bb))
    return {k: tuple(np.concatenate(t) for t in zip(*p)) for k, p in done.items()}


def allowed7():
    """Words of 7 counts that can occur at a steady state: start with all, keep those that can be produced from kept ones."""
    ev = events(7, 'counts'); ok = np.ones(3**7, bool)
    while True:
        pre = {}
        for j in range(1, 9):
            w = np.arange(3**j)
            if j <= 7:
                left = np.zeros(3**j, bool); left[np.nonzero(ok)[0]//3**(7-j)] = True; pre[j] = left
            else: pre[j] = ok[w//3] & ok[w % 3**7]
        new = np.zeros(3**7, bool)
        for (j, m), (c, v, o) in ev.items(): new[o[pre[j][c]]] = True
        new &= ok
        if (new == ok).all(): return ok
        ok = new


def language(n, ok):
    if n <= 7:
        return np.unique(np.nonzero(ok)[0]//3**(7-n))
    w = np.nonzero(ok)[0]
    for _ in range(n-7):
        e = (w[:, None]*3 + np.arange(3)).ravel(); w = e[ok[e % 3**7]]
    return w


def odd_ones(w, n):
    """which words of n counts have an odd number of 1s between any two neighbouring 3s. At a steady state all do: PROVEN_DIGITS.md, "Possible words" """
    ok = np.ones(len(w), bool); seen = np.zeros(len(w), bool); odd = np.zeros(len(w), bool)
    for i in range(n):
        x = w//3**(n-1-i) % 3; three = x == 2; ok &= ~(three & seen & ~odd); odd = np.where(three, False, odd ^ (x == 0)); seen |= three
    return ok


def support(n, ok, share=None):
    """Level leaves out all events whose count word has stored share 0. That is right only if no steady state contains the word, as then its
    difference is 0 too. Here every such word of the language is checked with the exact rule. Returns how many were left out."""
    w = language(n, ok); out = w[(C_law(n) if share is None else share)[w] == 0]
    if odd_ones(out, n).any(): raise SystemExit('SUPPORT: a word of %d counts has stored share 0 but is not excluded by the rule for 3s' % n)
    return len(out)


one = lambda M: float(np.abs(M).sum(0).max())
up = lambda x: float(x)*(1+1e-9)


TANGENTS = (1e-4, .01, .05, .3)


def low(lines, e): return min(x+y*e for x, y in lines)


def tidy(lines):
    """the lines that are the smallest somewhere on 0 <= e <= 2"""
    keep = []
    for x, y in sorted(set(lines)):                                                         # smallest value first: a later line matters only if it is flatter
        if not keep or y < keep[-1][1]: keep.append((x, y))
    grid = np.r_[0., np.geomspace(1e-7, 2, 400)]; best = set(np.argmin([[x+y*e for x, y in keep] for e in grid], axis=1).tolist())
    return [keep[i] for i in sorted(best)]


def largest(cols):
    """drop columns that lie below another one for every 0 <= e <= 2 (both are concave with few corners: checked at all corners)"""
    corners = {0., 2.}
    for c in cols:
        for (x, y), (x2, y2) in zip(c, c[1:]): corners.add(min(2., max(0., (x2-x)/(y-y2))))
    es = np.array(sorted(corners)); F = np.array([[low(c, e) for e in es] for c in cols]); order = np.argsort(-F.sum(1), kind='stable'); keep = []
    for i in order:
        if not any((F[i] <= F[k]).all() for k in keep): keep.append(i)
    return [cols[i] for i in keep]


class Level:
    def __init__(L, K):
        L.K = K; ok = allowed7(); L.ok = ok
        L.cw = language(K+1, ok); L.ck = language(K, ok); L.vk = np.sort(turn_to_base3(K)); nC, nV, k = len(L.ck), len(L.vk), len(L.cw); L.nC, L.nV, L.k = nC, nV, k; N = L.N = nC+nV
        assert np.array_equal(np.unique(np.r_[L.cw//3, L.cw % 3**K]), L.ck)
        C = C_law(K+1); assert C.sum()-C[L.cw].sum() < 1e-13; L.C = C[L.cw]; L.V = V_law(K)[L.vk]
        L.Ck = C_law(K)[L.ck]; L.X = np.r_[L.Ck, L.V]
        for n in range(1, K+2): support(n, ok)                                         # the filter "good" below
        L.head = np.searchsorted(L.ck, L.cw//3); L.tail = np.searchsorted(L.ck, L.cw % 3**K)
        # events as sparse linear maps
        A = sp.csr_matrix((N, N)); E = sp.csr_matrix((N, k)); starts = 0.
        ev = [(0, L.ck, events(K, 'counts')), (nC, L.vk, events(K, 'digits'))]; L.ev = ev; L.nev = sum(len(x[0]) for _, _, d in ev for x in d.values())
        massA = np.zeros(N); massE = np.zeros(k); lam = 0.
        for off, words, d in ev:
            for (j, m), (c, v, o) in d.items():
                pc = C_law(j) if j else np.ones(1); pv = V_law(m); good = pc[c] > 0
                c, v, o = c[good], v[good], o[good]; r = np.searchsorted(words, o); assert (words[r.clip(max=len(words)-1)] == o).all()
                if off: lam += float((pc[c]*pv[v]).sum())
                # digits: spread over all K-letter words that begin with v
                sub = np.arange(3**m); lo = np.searchsorted(L.vk, v*3**(K-m)); cnt = 2**(K-m)
                col = (lo[:, None]+np.arange(cnt)).ravel()
                M = sp.csr_matrix((np.repeat(pc[c], cnt), (np.repeat(off+r, cnt), nC+col)), (N, N)); A = A+M
                if off: massA += np.asarray(M.sum(0)).ravel()
                if j == 0: continue                                                    # no count needed: constant, no difference
                tgt, W = (E, L.cw) if j == K+1 else (A, L.ck); ln = K+1 if j == K+1 else K
                lo = np.searchsorted(W, c*3**(ln-j)); hi = np.searchsorted(W, (c+1)*3**(ln-j)); cn = hi-lo; ii = np.repeat(np.arange(len(c)), cn)
                col = np.arange(cn.sum())-np.repeat(np.cumsum(cn)-cn, cn)+np.repeat(lo, cn); M = sp.csr_matrix((pv[v][ii], (off+r[ii], col)), (N, k if j == K+1 else N))
                if j == K+1:
                    E = E+M
                    if off: massE += np.asarray(M.sum(0)).ravel()
                else:
                    A = A+M
                    if off: massA += np.asarray(M.sum(0)).ravel()
        L.lam = lam
        # state check: one step reproduces the stored shares
        out = np.zeros(N)
        for off, words, d in ev:
            for (j, m), (c, v, o) in d.items(): np.add.at(out, off+np.searchsorted(words, o).clip(max=len(words)-1), (C_law(j)[c] if j else 1.)*V_law(m)[v])
        L.defect = float(np.abs(out/lam-L.X).sum()); assert L.defect < 1e-11 and abs(lam-1.265410303807134) < 1e-11
        A = A/lam; E = E/lam; massA /= lam; massE /= lam
        B = np.zeros((N, N), order='F')
        for i in range(0, N, 1000): B[:, i:i+1000] = np.outer(L.X, massA[i:i+1000])-A[:, i:i+1000].toarray()
        B[np.arange(N), np.arange(N)] += 1                                              # 1 - A
        nB = one(B); G = np.linalg.inv(B); nG = one(G); f = 0.
        F = np.empty(N)
        for i in range(0, N, 1000):
            Y = G@B[:, i:i+1000]; Y[np.arange(i, i+Y.shape[1]), np.arange(Y.shape[1])] -= 1; F[i:i+1000] = np.abs(Y).sum(0)
        L.F = F.max()+1.1*(N+2)*U*nG*nB; del B, Y
        R = np.empty((N, k))
        for i in range(0, k, 1000): R[:, i:i+1000] = G@(E[:, i:i+1000].toarray()-np.outer(L.X, massE[i:i+1000]))
        nE = float(abs(E).sum(0).max()+np.abs(massE).max()); L.rR = 1.1*(N+4)*U*nG*nE; L.G, L.R, L.nG = G, R, nG
        # error made in one use of the level equation: left inverse, product, and the stored shares (relative error 1e-11 of every entry)
        L.eps = 4*L.F+2*L.rR+nG*(4e-11*(nB+nE+4)+4*L.defect)
        say('level', K, 'sizes', N, k, 'events', L.nev, 'defect %.0e inverse %.1f left residual %.0e error per use %.1e' % (L.defect, nG, L.F, L.eps))
        L.conditions()

    def conditions(L):
        k, nC = L.k, L.nC; r = np.arange(k)
        L.PQ = sp.csc_matrix((np.r_[np.ones(k), -np.ones(k)], (np.r_[L.head, L.tail], np.r_[r, r])), (nC, k)); L.P = sp.csc_matrix((np.ones(k), (L.head, r)), (nC, k)); L.nS = 2*nC+1

    def S(L, i, j):
        """conditions on a difference d of (K+1)-letter count laws: stationary; its K-letter law equals R_C d + quadratic; total 0"""
        B = np.empty((L.nS, j-i)); B[:L.nC] = L.PQ[:, i:j].toarray(); B[L.nC:-1] = L.P[:, i:j].toarray()-L.R[:L.nC, i:j]; B[-1] = 1; return B

    # ---------------------------------------------------------- bounds of E_C d + E_C0 d over all admissible count laws C
    def prep(L, know):
        K, n = L.K, L.K+1; L.know = know; L.win = []
        vals = np.unique(np.concatenate([L.cw//3**(n-know-p) % 3**know for p in range(n-know+1)])); L.qC = len(vals)
        for p in range(n-know+1):
            ix = np.searchsorted(vals, L.cw//3**(n-know-p) % 3**know); L.win.append(ix)
        kd = K-1; dv = np.unique(np.concatenate([L.vk//3**(K-kd-p) % 3**kd for p in range(2)])); L.qV = len(dv); L.winV = [np.searchsorted(dv, L.vk//3**(K-kd-p) % 3**kd) for p in range(2)]
        L.useLP = L.k < 1000
        if L.useLP: L.SLP = np.vstack([L.PQ.toarray(), sp.csr_matrix((np.ones(L.k), (L.win[0], np.arange(L.k))), (L.qC, L.k)).toarray(), np.ones((1, L.k))]); L.sC = L.SLP@L.C

    def group(L, D, wins=None, chunk=400):
        """cheap valid bound for all columns: C-shares of the known window times the largest value"""
        D = D.reshape(L.k, -1); best = np.full(D.shape[1], np.inf)
        for ix in (wins or L.win):
            o = np.argsort(ix, kind='stable'); first = np.flatnonzero(np.r_[True, np.diff(ix[o]) > 0]); m = np.add.reduceat(L.C[o], first)
            for i in range(0, D.shape[1], chunk): best[i:i+chunk] = np.minimum(best[i:i+chunk], m@np.maximum.reduceat(D[o, i:i+chunk], first, axis=0))
        return L.C@D+best

    def sup(L, D):
        """Bound of E_C d + E_C0 d for every column d of D and every admissible C, as a function of the error e of the known shares.
        Returns a list of columns, each a list of lines (value, slope). Every line value + slope*e bounds its column for every e, so the
        bound for all columns is the largest over the columns of the smallest over the lines. Columns that are never the largest are dropped.
        The lines are dual solutions of the linear program "largest average within a distance e", at the errors TANGENTS."""
        D = D.reshape(L.k, -1); g = L.group(D); top = D.max(0); cols = []
        if not L.useLP: return [[(up(g.max()), up(top.max()))]]                               # one line for all columns
        for v in range(D.shape[1]):
            lines = [(float(g[v]), float(top[v]))]; d = D[:, v]; m = L.nC+L.qC+1; q0 = L.qC       # the cheap bound
            for e in TANGENTS:
                s = np.zeros((m, 2*q0)); s[L.nC:L.nC+q0, :q0] = -np.eye(q0); s[L.nC:L.nC+q0, q0:] = np.eye(q0)      # shares = stored + s+ - s-
                q = linprog(np.r_[-d, np.zeros(2*q0)], A_eq=np.hstack([L.SLP, s]), b_eq=L.sC, A_ub=np.r_[np.zeros(L.k), np.ones(2*q0)][None], b_ub=[e], bounds=(0, None), method='highs')
                if q.status == 0:                                                       # any multipliers h give a true bound; their rounding is repaired by h0
                    h = -q.eqlin.marginals; h0 = max(0., float((d-h@L.SLP).max())); kn = h[L.nC:L.nC+q0]
                    lines.append((float(L.C@d+h@L.sC+h0), float(kn.max()-kn.min())/2))
            cols.append(tidy([(up(x)+1e-13, up(y)) for x, y in lines]))
        return largest(cols)

    def target(L, nm, n, cross, know=None):
        K, nC, nV, N, k = L.K, L.nC, L.nV, L.N, L.k
        if nm == 'a': u, ix = np.unique(L.ck//3**(K-n), return_inverse=True); P = sp.csr_matrix((np.ones(nC), (ix, np.arange(nC))), (len(u), N))
        else: u, ix = np.unique(L.vk//3**(K-n), return_inverse=True); P = sp.csr_matrix((np.ones(nV), (ix, nC+np.arange(nV))), (len(u), N))
        m = len(u); share = np.bincount(L.head, L.C, nC)[L.head]/np.bincount(L.head, minlength=nC)[L.head]; w = .25*L.C+.25*share+.5/k
        M = np.zeros((L.nS, L.nS)); B = np.zeros((L.nS, m)); st = 2000
        for i in range(0, k, st): s = L.S(i, min(k, i+st)); sw = s*w[i:i+st]; M += sw@s.T; B += sw@(P@L.R[:, i:i+st]).T
        M[np.arange(L.nS), np.arange(L.nS)] += 1e-11*np.trace(M)/L.nS; H = sla.solve(M, B, assume_a='pos', overwrite_a=True, overwrite_b=True).T; del M, B
        d = np.empty(k); hs = np.abs(H).sum(0); rnd = 0.
        for i in range(0, k, st): s = L.S(i, min(k, i+st)); d[i:i+st] = np.abs(P@L.R[:, i:i+st]-H@s).sum(0); rnd = max(rnd, float((hs@np.abs(s)).max()))
        Hc = H[:, nC:2*nC]; nH = one(Hc); Z = P@L.G+Hc@L.G[:nC]; Zl = 1+nH; Z = np.hstack([L.flat(Z[:, :nC], L.ck, K), L.flat(Z[:, nC:], L.vk, K)]); zz = np.abs(Z).sum(0)
        add = Zl*L.eps+2*1.1*(L.nS+8)*U*rnd+4*1.1*(nC+8)*U*L.nG*Zl + 1e-10*zz.max()
        L.prep(know or K-2); r = dict(dmax=up(d.max()), mean=float(L.C@d), zc=up(zz[:nC].max()), zv=up(zz[nC:].max()), add=up(add), H=nH)
        r['lin'] = L.sup(d); near = [L.cw//3**(2-p) % 3**(K-1) for p in range(3)]; near = [np.unique(t, return_inverse=True)[1] for t in near]
        r['lin1'] = up(L.group(d, near).max()); r['zcs'], r['zvs'] = [up(L.balance(Z[:, a:b], W, K)) for a, b, W in ((0, nC, L.ck), (nC, N, L.vk))]
        say(K, nm, n, {x: ('%.7f at error 0, %d columns' % (max(low(c, 0) for c in y), len(y)) if isinstance(y, list) else round(y, 7)) for x, y in r.items()})
        if cross: L.cross(Z, m, r); say(K, nm, n, {x: r[x] for x in ('nn', 'kn', 'nk', 'kk', 'gn', 'gk', 'gnv', 'gkv')})
        return r

    def flat(L, Z, W, n):
        """Z acts only on signed laws that are stationary with total 0: functions that vanish on all of them may be subtracted"""
        h, t = W//3, W % 3**(n-1); nd = np.unique(np.r_[h, t]); q = len(W); r = np.arange(q)
        B = sp.csr_matrix((np.r_[np.ones(q), -np.ones(q), np.ones(q)], (np.r_[np.searchsorted(nd, h), np.searchsorted(nd, t), np.full(q, len(nd))], np.r_[r, r, r])), (len(nd)+1, q))
        M = (B@B.T).toarray(); M[np.arange(len(M)), np.arange(len(M))] += 1e-12*np.trace(M)/len(M); cf = sla.cho_factor(M, overwrite_a=True); out = np.empty_like(Z)
        for i in range(0, len(Z), 800): z = Z[i:i+800]; out[i:i+800] = z-(B.T@sla.cho_solve(cf, B@z.T)).T
        return out

    def balance(L, Z, W, n):
        """column norm of Z on signed laws that are stationary with total 0"""
        h, t = W//3, W % 3**(n-1); nd = np.unique(np.r_[h, t]); q = len(W); r = np.arange(q)
        B = sp.csr_matrix((np.r_[np.ones(q), -np.ones(q), np.ones(q)], (np.r_[np.searchsorted(nd, h), np.searchsorted(nd, t), np.full(q, len(nd))], np.r_[r, r, r])), (len(nd)+1, q)); w = np.ones(q); best = float(np.abs(Z).sum(0).max())
        for _ in range(30):
            Bw = B.multiply(w).tocsr(); M = (Bw@B.T).toarray(); M[np.arange(len(M)), np.arange(len(M))] += 1e-9*np.trace(M)/len(M); cf = sla.cho_factor(M, overwrite_a=True); c = np.zeros(q)
            for i in range(0, len(Z), 800): z = Z[i:i+800]; c += np.abs(z-(B.T@sla.cho_solve(cf, Bw@z.T)).T).sum(0)
            best = min(best, float(c.max())); w = w*(c/c.max()+1e-6); w /= w.mean()
        return best

    # ---------------------------------------------------------- the quadratic term
    def pair_table(L):
        """for every pair (count word, digit word): output rows of the start at an old digit and of the inserted start, for counts and digits (-1: none)"""
        if hasattr(L, 'tab'): return
        K = L.K; L.tab = []
        tabs = []
        for off, words, d in L.ev:
            t = np.full((2, L.k, L.nV), -1, np.int32)
            for (j, m), (c, v, o) in d.items():
                lo = np.searchsorted(L.cw, c*3**(K+1-j)); hi = np.searchsorted(L.cw, (c+1)*3**(K+1-j)) if j else np.full(len(c), L.k)
                a = np.searchsorted(L.vk, v*3**(K-m)); b = a+2**(K-m); r = off+np.searchsorted(words, o).clip(max=len(words)-1)
                first = v//3**(m-1)
                for q in np.nonzero(hi > lo)[0]:
                    s = t[0, lo[q]:hi[q], a[q]:b[q]]
                    if s.flat[0] == -1: s[...] = r[q]
                    else: t[1, lo[q]:hi[q], a[q]:b[q]] = r[q]
            assert (t[0] >= 0).all(); tabs.append(t)
        # the two tables list the starts in any order; the sums below do not depend on it
        L.tab = tabs; L.nst = (tabs[1][0] >= 0).astype(np.int8)+(tabs[1][1] >= 0); assert ((tabs[0][0] >= 0).astype(int)+(tabs[0][1] >= 0) == L.nst).all()

    def full(L, W, n, ix, q, w):
        """prepare fits by all combinations of the conditions "stationary" (vanish on real differences) and "shares of the known window" """
        h, t = W//3, W % 3**(n-1); nd = np.unique(np.r_[h, t]); r = np.arange(len(W)); one_ = np.ones(len(W)); e = len(nd)
        S = sp.csr_matrix((np.r_[one_, -one_, one_], (np.r_[np.searchsorted(nd, h), np.searchsorted(nd, t), e+ix], np.r_[r, r, r])), (e+q, len(W))); Sw = S.multiply(w).tocsr()
        M = (Sw@S.T).toarray(); M[np.arange(e+q), np.arange(e+q)] += 1e-10*np.trace(M)/(e+q); return S, Sw, sla.cho_factor(M, overwrite_a=True), e

    def fit_full(L, T, F):
        """T = rest + S^T c; whatever c is, the identity is exact because the rest is computed from it"""
        S, Sw, cf, e = F; c = sla.cho_solve(cf, Sw@T, overwrite_b=True, check_finite=False); return T-S.T@c, c[e:]

    def cross(L, Z, m, r):
        L.pair_table(); k, nV, nC, qC, qV = L.k, L.nV, L.nC, L.qC, L.qV; wc = .7*L.C+.3*np.bincount(L.head, L.C, nC)[L.head]/np.bincount(L.head, minlength=nC)[L.head]; zx = Z@L.X
        nn = np.zeros((k, nV)); nk = np.zeros((k, qV)); kn = np.zeros((qC, nV)); kk = np.zeros((qC, qV)); g = max(1, int(float(os.environ.get("BLOCK", "8e7"))//(k*nV))); tm = time.time()
        FC = L.full(L.cw, L.K+1, L.win[0], qC, wc); FV = L.full(L.vk, L.K, L.winV[0], qV, L.V); fc = lambda T: L.fit_full(T, FC); fv = lambda T: L.fit_full(T, FV)
        for i in range(0, m, g):
            z = np.concatenate([Z[i:i+g], np.zeros((len(Z[i:i+g]), 1))], 1).T; e = z.shape[1]; T = -np.multiply.outer(L.nst, zx[i:i+g])       # index -1 picks the zero row
            for t in L.tab:
                for s in t: T += z[s]
            T = T.reshape(k, nV*e)/L.lam; T, c = fc(T)
            turn = lambda M, q: M.reshape(q, nV, e).transpose(1, 0, 2).reshape(nV, q*e)
            T, tv = fv(turn(T, k)); c, cv = fv(turn(c, qC))
            for tot, M, q in ((nn, T, k), (nk, tv, k), (kn, c, qC), (kk, cv, qC)): tot += np.abs(M.reshape(-1, q, e)).sum(2).T
            if (i//g) % 40 == 0: print('   ', i, 'of', m, '%ds' % (time.time()-tm), flush=True)
        f = 1e-10
        r['nn'] = L.sup(nn+f); r['nk'] = L.sup(nk+f); r['kn'] = up(kn.max()+f); r['kk'] = up(kk.max()+f)
        Y, q = fc(Z[:, :nC][:, L.head].T); y, qv = fv(Z[:, nC:].T)
        r['gn'] = L.sup(np.abs(Y).sum(1)+f); r['gk'] = up(np.abs(q).sum(1).max()+f); r['gnv'] = up(np.abs(y).sum(1).max()+f); r['gkv'] = up(np.abs(qv).sum(1).max()+f)


PLAN = {4: dict(cross=['b4', 'b3', 'b2', 'b1', 'a3', 'a2', 'a1']), 5: dict(cross=['b5', 'b4', 'b3', 'a4', 'a3', 'a2']), 6: dict(cross=['b6', 'b5', 'b4', 'a5', 'a4', 'a3']),
        7: dict(cross=['b7', 'b6', 'a6', 'a5']), 8: dict(cross=['b8', 'b7', 'a7', 'a6'], light=['a8']), 9: dict(cross=['b9', 'b8'], light=['a8', 'a9'])}

def compare(Ks):
    """The bounds are compared as functions, at the errors TANGENTS, where the linear programs make them unique. (Between them, multipliers can
    differ from computer to computer; all are valid.) The search for H is iterative, so tiny entries agree only to about 1e-7. The real
    test is that the closing step also works with the rebuilt tables: one_state.py F DIR."""
    worst = 0.
    for K in Ks:
        new, old = [json.load(open(os.path.join(d, 'table_%d.json' % K))) for d in (HERE, DATA)]
        for t in old:
            if not isinstance(old[t], dict): continue
            assert set(old[t]) == set(new[t]), (K, t)
            for q in old[t]:
                if q in ('add', 'H'): continue
                if isinstance(old[t][q], list):
                    for e in TANGENTS: x, y = [max(low(c, e) for c in z[t][q]) for z in (new, old)]; worst = max(worst, abs(x-y)/(y+1e-4))
                else: worst = max(worst, abs(new[t][q]-old[t][q])/(abs(old[t][q])+1e-4))
    print('tables agree with the stored ones' if worst < 2e-3 else 'TABLES DIFFER', '(largest difference %.1e, relative, or in units of 1e-4 for smaller entries)' % worst); sys.exit(worst >= 2e-3)


def support_test():
    ok = allowed7(); print('words left out, for 1 to 10 counts:', *[support(n, ok) for n in range(1, 11)]); tried = 0
    for n in range(1, 11):                                                                # a possible word whose share is set to 0 must be noticed
        w = language(n, ok); w = w[odd_ones(w, n)]
        for x in w[::max(1, len(w)//20)]:
            s = C_law(n).copy(); s[x] = 0
            try: support(n, ok, s)
            except SystemExit: tried += 1
            else: raise SystemExit('SUPPORT TEST FAILED')
    print('SUPPORT CONFIRMED: every word left out is impossible; %d planted gaps were noticed' % tried); sys.exit()


if __name__ == '__main__':
    if sys.argv[1] == 'compare': compare(map(int, sys.argv[2:]))
    if sys.argv[1] == 'support': support_test()
    for K in map(int, sys.argv[1:]):
        L = Level(K); out = dict(eps=L.eps, events=L.nev)
        for cross, ts in ((False, PLAN[K].get('light', [])), (True, PLAN[K]['cross'])):
            for t in ts:
                out[t] = L.target(t[0], int(t[1:]), cross); json.dump(out, open(os.path.join(HERE, 'table_%d.json' % K), 'w'), indent=1)
        say('level', K, 'finished')
