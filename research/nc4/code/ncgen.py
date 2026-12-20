"""
Generic neighbour-count rule family, generalising NC1 / NC2 from the repository's
neighbour_count_poly pipeline (explore.py, cuts.py, census.py, grammar.py).

Rule (a,b,c,d,order): every maximal run of value v and length k, with left/right neighbour
run lengths p and l (0 at the exterior), emits two symbols: f = a*p + b*k + c*l + d and v,
in the order "fv" (count first, as in NC1/NC2) or "vf".
NC1 = (0,1,1,0,'fv'), NC2 = (1,1,1,0,'fv').

Pipeline (same logic as the original, with the formula as a parameter):
  1. simulate from seed (1);
  2. census: find "cut certificates" (l, r): a left word and right word whose guarded evolution
     never merges across the boundary and returns periodically; record the boundary run lengths;
  3. grammar: states = (word, left driving sequence, right driving sequence); evolve and split at
     certified cuts until closure;
  4. dominant SCC and modular Berlekamp-Massey degree of its scalar length sequence (an upper
     bound for the algebraic degree of the growth constant; NC2 gives 1536 vs the true 1533).
"""
import json, random, subprocess, sys, time
from itertools import groupby
from collections import Counter

def runs(a):
    return [(v, len(list(g))) for v, g in groupby(a)]

class Rule:
    def __init__(self, a, b, c, d=0, order='fv'):
        self.a, self.b, self.c, self.d, self.order = a, b, c, d, order
    def name(self):
        return f"f={self.a}p+{self.b}k+{self.c}l+{self.d} ({self.order})"
    def f(self, p, k, l):
        return self.a * p + self.b * k + self.c * l + self.d
    def emit(self, f, v):
        return (f, v) if self.order == 'fv' else (v, f)
    def step(self, a, left=0, right=0):
        r = runs(a); out = []
        for i, (v, k) in enumerate(r):
            p = r[i - 1][1] if i else left
            l = r[i + 1][1] if i + 1 < len(r) else right
            out += self.emit(self.f(p, k, l), v)
        return tuple(out)
    def evolve(self, l, r):
        """guarded evolution of a (left word | right word) pair: drop the 2 outer runs whose
        outer neighbours are unknown (as in cuts.evolve for NC2)."""
        L, R = runs(l), runs(r)
        if len(L) < 3 or len(R) < 3:
            return (), ()
        Lout = []
        for i, (v, k) in enumerate(L):
            if i < 2: continue
            right = L[i + 1][1] if i + 1 < len(L) else R[0][1]
            Lout += self.emit(self.f(L[i - 1][1], k, right), v)
        Rout = []
        for i, (v, k) in enumerate(R[:-2]):
            left = R[i - 1][1] if i else L[-1][1]
            Rout += self.emit(self.f(left, k, R[i + 1][1]), v)
        return tuple(Lout), tuple(Rout)
    def cert(self, l, r, h=30, cap=160):
        L0, R0 = l, r; phases = []
        for t in range(1, h + 1):
            if not l or not r or l[-1] == r[0]:
                return None
            phases.append((runs(l)[-1][1], runs(r)[0][1], l[-1], r[0]))
            l, r = self.evolve(l, r)
            if l and r and l[-1] != r[0] and l[-len(L0):] == L0 and r[:len(R0)] == R0:
                return phases
            l = l[-cap:]; r = r[:cap]
        return None

def expand(rr):
    return tuple(v for v, k in rr for _ in range(k))

def mintwo(rule, l, r, h):
    changed = True
    while changed:
        changed = False
        for i in (0, 1):
            ll, rr = (l[1:], r) if i == 0 else (l, r[:-1])
            if len(ll) >= 2 and len(rr) >= 2 and rule.cert(ll, rr, h):
                l, r = ll, rr; changed = True
    return l, r

def simulate(rule, maxlen=300000, maxgen=80):
    a = (1,); t = 0; lens = [1]
    while t < maxgen:
        b = rule.step(a)
        if len(b) > maxlen or max(b) > 250:
            break
        a = b; t += 1; lens.append(len(a))
    return a, t, lens

def census(rule, a, samples=12000, seed=1, h=24, cap=100):
    rr = runs(a); lib = {}
    random.seed(seed)
    if len(rr) < 40:
        return lib
    idx = random.sample(range(12, len(rr) - 12), min(samples, len(rr) - 24))
    for i in idx:
        l, r = expand(rr[i - 12:i]), expand(rr[i:i + 12])
        p = rule.cert(l, r, h, cap)
        if p:
            l, r = mintwo(rule, l, r, len(p)); lib[(l, r)] = rule.cert(l, r, h, cap)
    # phase rotations (as in census.py)
    for (l, r), p in list(lib.items()):
        for _ in range(len(p) - 1):
            l, r = rule.evolve(l, r); l = l[-150:]; r = r[:150]
            q = rule.cert(l, r, len(p)) if l and r else None
            if q:
                ll, rrr = mintwo(rule, l, r, len(p)); lib[(ll, rrr)] = rule.cert(ll, rrr, len(p))
    return {k: v for k, v in lib.items() if v}

def period(p):
    p = tuple(p)
    for n in range(1, len(p) + 1):
        if len(p) % n == 0 and p[:n] * (len(p) // n) == p:
            return p[:n]

def rotate(p):
    return p[1:] + p[:1]

class Grammar:
    def __init__(self, rule, lib):
        self.rule = rule; self.lib = []
        for (l, r), p in lib.items():
            L = period(z[0] for z in p); R = period(z[1] for z in p)
            self.lib.append((bytes(l) + bytes(r), len(l), L, R))
    def split(self, a, L, R):
        cuts = {}
        for w, k, l, r in self.lib:
            i = a.find(w)
            while i >= 0:
                j = i + k
                if j in cuts and cuts[j] != (l, r):
                    raise ValueError('inconsistent cut certificates')
                cuts[j] = (l, r); i = a.find(w, i + 1)
        start = 0; out = []
        for j, (l, r) in sorted(cuts.items()):
            out.append((a[start:j], L, r)); start = j; L = l
        out.append((a[start:], L, R))
        return out
    def advance(self, z):
        a, L, R = z
        b = bytes(self.rule.step(a, L[0], R[0]))
        return self.split(b, rotate(L), rotate(R))
    def verify(self, n):
        actual = (1,); m = Counter({(b'\x01', (0,), (0,)): 1})
        for t in range(n + 1):
            if len(actual) != sum(len(z[0]) * c for z, c in m.items()):
                return False
            if t == n: break
            actual = self.rule.step(actual); o = Counter()
            for z, c in m.items():
                for x in self.advance(z): o[x] += c
            m = o
        return True
    def graph(self, limit=60000, maxlen=6000, timeout=900):
        root = (b'\x01', (0,), (0,)); ids = {root: 0}; states = [root]; edges = []; i = 0; t0 = time.time()
        while i < len(states):
            if i >= limit or time.time() - t0 > timeout:
                return states, edges, False
            z = states[i]
            if len(z[0]) > maxlen or max(z[0]) > 250:
                return states, edges, False
            ch = Counter(self.advance(z)); row = {}
            for x, c in ch.items():
                if x not in ids:
                    ids[x] = len(states); states.append(x)
                row[ids[x]] = c
            edges.append(row); i += 1
        return states, edges, True

def scc_and_degree(states, edges, bm_exe, prime=1000000007):
    import numpy as np, scipy.sparse as sp
    from scipy.sparse.csgraph import connected_components
    n = len(states); ii = []; jj = []; vv = []
    for a, e in enumerate(edges):
        for b, c in e.items(): ii.append(a); jj.append(b); vv.append(c)
    M = sp.csr_matrix((vv, (ii, jj)), shape=(n, n))
    k, labels = connected_components(M, directed=True, connection='strong')
    best = None
    for lab, size in Counter(labels).items():
        ix = np.where(labels == lab)[0]
        if size < 2 and not M[ix[0], ix[0]]: continue
        block = M[ix][:, ix].astype(float)
        if size < 40: rho = max(abs(np.linalg.eigvals(block.toarray())))
        else: rho = float(abs(sp.linalg.eigs(block, k=1, which='LM', return_eigenvectors=False, maxiter=20000)[0]))
        if best is None or rho > best[0]: best = (rho, size, ix)
    rho, size, ix = best
    ids = {int(i): j for j, i in enumerate(ix)}
    lines = [f"{len(ix)} " + "{}"]
    E = [(ids[int(i)], ids[b], c) for i in ix for b, c in edges[int(i)].items() if b in ids]
    inp = f"{len(ix)} {len(E)}\n" + "\n".join(f"{a} {b} {c}" for a, b, c in E) + "\n" + " ".join(str(len(states[int(i)][0])) for i in ix) + "\n0\n" + f"{prime}\n"
    out = subprocess.run([bm_exe], input=inp, capture_output=True, text=True).stdout.split()
    deg = int(out[1]) if len(out) > 1 else -1
    return rho, size, deg

def run(rule, bm_exe, log=print):
    t0 = time.time()
    a, gen, lens = simulate(rule)
    growth = (lens[-1] / lens[-6]) ** (1 / 5) if len(lens) > 6 and lens[-6] else 0
    log(f"{rule.name()}: simulated {gen} generations, length {len(a)}, recent growth ratio {growth:.4f}")
    if growth < 1.05:
        return dict(rule=rule.name(), growth=growth, status='not exponential')
    lib = census(rule, a)
    log(f"   census: {len(lib)} cut certificates, periods {sorted(Counter(len(p) for p in lib.values()).items())}")
    if not lib:
        return dict(rule=rule.name(), growth=growth, status='no cuts found')
    g = Grammar(rule, lib)
    try:
        if not g.verify(min(gen, 14)):
            return dict(rule=rule.name(), growth=growth, status='grammar fails verification')
        states, edges, closed = g.graph()
    except ValueError as e:
        return dict(rule=rule.name(), growth=growth, status=str(e))
    if not closed:
        log(f"   grammar did not close ({len(states)} states seen, {len(edges)} processed)")
        return dict(rule=rule.name(), growth=growth, status='open grammar', states=len(states))
    rho, size, deg = scc_and_degree(states, edges, bm_exe)
    log(f"   grammar closed: {len(states)} states; dominant SCC {size}, rho {rho:.10f}; BM degree {deg}  ({time.time()-t0:.0f}s)")
    return dict(rule=rule.name(), growth=growth, status='closed', states=len(states), scc=size, rho=rho, bm_degree=deg, cuts=len(lib))

if __name__ == '__main__':
    a, b, c, d = map(int, sys.argv[1:5]); order = sys.argv[5] if len(sys.argv) > 5 else 'fv'
    print(json.dumps(run(Rule(a, b, c, d, order), './bm')))
