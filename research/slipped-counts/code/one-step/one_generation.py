"""The dependence that one generation creates at slip S, computed from the limit rule's steady state alone.
See ONE_STEP.md, part 5. No simulation and no fitted number; ordinary floating point.  [Numerical]

Start from the limit state X* (independent rows, here Markov chains of order M). One step gives a law of runs Q* in
which the count and the digit of one run, and of runs a few places apart, are dependent. Slip S then lines up counts
and digits of Q* that are S runs apart, and the next step brings two runs S apart from places e = S - I and 0, where
I is the number of insertions between them. The digits near place e and the counts near place 0 belong to runs of Q*
that are only I apart, so they are linked. The program sums over all such paths and gives, for each S,
  D_S     = law of (digits of runs 0.., counts of runs S..) minus the product of its marginals,
  direct  = change of the growth through D_S itself,
  shift   = change of the growth because D_S moves the word shares (linear response of the limit rule),
  E1, E3  = the one-step defect on words of 1 and 3 letters (part 2 of ONE_STEP.md).

  python3 one_generation.py M SMAX           M = 2 to 5; M = 5 takes a minute on two cores
  python3 one_generation.py M SMAX direct    only the direct effect; possible for M = 6 (7 minutes)
  python3 one_generation.py M S apart        the direct effect at slip S, split by the distance I between the two old runs
"""
import itertools
import os
import subprocess
import sys
import tempfile

import numpy as np

import lawtools as L

HERE = os.path.dirname(os.path.abspath(__file__))


def setup(m):
    """The limit state as two Markov chains of order m, and the events that make new runs."""
    C, V, g = L.steady(m + 1, 300)

    def chain(law):
        short = law.reshape(-1, 3).sum(1)
        ws = [w for w in itertools.product(range(3), repeat=m) if short[L.widx(w)] > 1e-13]
        p = np.array([short[L.widx(w)] for w in ws])
        ix = {w: i for i, w in enumerate(ws)}
        T = np.zeros((len(ws), len(ws)))
        for w, i in ix.items():
            for a in range(3):
                if w[1:] + (a,) in ix:
                    T[i, ix[w[1:] + (a,)]] = law[L.widx(w + (a,))] / p[i]
        return ws, p, ix, T
    cs, pc, ic, TC = chain(C)
    vs, pv, iv, TV = chain(V)
    ins = np.array([[c[1] != v[0] and c[1] != v[1] for v in vs] for c in cs])       # c1 is inserted after v0
    kD = np.array([[(c[0] == v[0]) + (c[1] == v[0]) for v in vs] for c in cs])      # run of v0: its length minus 1
    return dict(m=m, g=g, cs=cs, vs=vs, pc=pc, pv=pv, ic=ic, iv=iv, TC=TC, TV=TV, ins=ins, kD=kD)


def move(X, st):
    """One place to the right, on the last two axes (count word, digit word)."""
    return np.einsum('...ab,bd->...ad', np.einsum('...ab,ac->...cb', X, st['TC'], optimize=True), st['TV'], optimize=True)


def tails(st, n):
    """Laws of the counts of the next n new runs, given the words at a place: from the run of v0, from an inserted run."""
    nc, nv, ins, kD = len(st['cs']), len(st['vs']), st['ins'], st['kD']
    G, MG = {}, {0: np.ones((nc, nv, 1))}
    for t in range(1, n + 1):
        rest = np.ones((nc, nv, 1))
        if t > 1:
            two = np.zeros((nc, nv, 3 ** (t - 1)))
            two[:, :, :3 ** (t - 2)] = MG[t - 2]                                     # an inserted run has count 1
            rest = np.where(ins[:, :, None], two, MG[t - 1])
        G[t] = np.concatenate([(kD == k)[:, :, None] * rest for k in range(3)], 2)
        MG[t] = np.einsum('ac,bd,cdw->abw', st['TC'], st['TV'], G[t], optimize=True)
    HI = np.zeros((nc, nv, 3 ** n))
    HI[:, :, :3 ** (n - 1)] = ins[:, :, None] * MG[n - 1]
    return G[n], HI


def core():
    exe = os.path.join(HERE, 'one_generation_core')
    if not os.path.exists(exe):
        subprocess.run(['g++', '-O3', '-march=native', '-pthread', '-o', exe, exe + '.cpp'], check=True)
    return exe


def successors(T, n):
    ix, p = np.zeros((len(T), n), np.int32), np.zeros((len(T), n))
    for i, row in enumerate(T):
        j = np.nonzero(row)[0]
        ix[i, :len(j)], p[i, :len(j)] = j, row[j]
    return ix, p


def link(st, Imax):
    """J[I][b, a] = share in Q* of: digits of runs 0..m-1 are word b and counts of runs I..I+m-1 are word a."""
    m, cs, vs, ins, g = st['m'], st['cs'], st['vs'], st['ins'], st['g']
    nc, nv = len(cs), len(vs)
    c1, v0 = np.array([c[1] for c in cs]), np.array([v[0] for v in vs])
    d = tempfile.mkdtemp()                                                          # overlapping words: a plain list
    fi, fo = os.path.join(d, 'in'), os.path.join(d, 'out')
    with open(fi, 'wb') as f:
        for x in (np.array([m, nc, nv], np.int32), np.array([g]), np.array(cs, np.int32), np.array(vs, np.int32), st['pc'], st['pv'],
                  *successors(st['TC'], 3), *successors(st['TV'], 2)):
            x.tofile(f)
    subprocess.run([core(), 'link', fi, fo], check=True)
    out = list(np.fromfile(fo).reshape(m, nv, nc)[:Imax + 1])
    os.remove(fi), os.remove(fo), os.rmdir(d)
    lab = {(): (np.outer(st['pc'], st['pv']) / g, np.outer(st['pc'], st['pv']) * ins / g)}
    for _ in range(m):                                                              # first the digits
        new = {}
        for w, (A, B) in lab.items():
            for d in range(3):
                a, b = A * (v0[None, :] == d), B * (c1[:, None] == d)
                if a.any() or b.any():
                    new[w + (d,)] = (move(a * ~ins + b, st), a * ins)
        lab = new
    X = np.zeros((nv, 2, nc, nv))
    for w, (A, B) in lab.items():
        X[st['iv'][w], 0], X[st['iv'][w], 1] = A, B
    GD, GI = tails(st, m)
    ci = np.array([L.widx(c) for c in cs])
    for I in range(m, Imax + 1):                                                    # then the gap, then the counts
        out.append((np.tensordot(X[:, 0], GD, 2) + np.tensordot(X[:, 1], GI, 2))[:, ci])
        X = np.stack([move(X[:, 0] * ~ins + X[:, 1], st), X[:, 0] * ins], 1)
    return out


def dependence(st, Smax, Lv, Lc, Imax, links=None):
    """D[S][digit word of Lv letters, count word of Lc letters], for Lv <= S <= Smax."""
    nc, nv = len(st['cs']), len(st['vs'])
    R = np.array([(J / st['pv'][:, None]).T for J in links or link(st, Imax + 1)])

    d = tempfile.mkdtemp()
    fi, fo = os.path.join(d, 'in'), os.path.join(d, 'out')
    with open(fi, 'wb') as f:
        for x in (np.array([nc, nv, Smax, Imax, Lv], np.int32), st['pv'], *successors(st['TC'], 3), *successors(st['TV'], 2),
                  st['ins'].astype(float), np.array([c[1] for c in st['cs']], np.int32), np.array([v[0] for v in st['vs']], np.int32), R):
            x.tofile(f)
    subprocess.run([core(), fi, fo], check=True)
    T = np.fromfile(fo).reshape(2, Smax + 1, 3 ** Lv, nc, nv)
    os.remove(fi), os.remove(fo), os.rmdir(d)
    HD, HI = tails(st, Lc)
    joint = (np.tensordot(T[0], HD, 2) + np.tensordot(T[1], HI, 2)) / st['g']
    D = np.zeros_like(joint)
    for S in range(Lv, Smax + 1):
        D[S] = joint[S] - np.outer(joint[S].sum(1), joint[S].sum(0)) / joint[S].sum()
    return D, joint.sum((1, 2))


def direct(D):
    """Change of the chance of an insertion, from D on (digits 0, 1; counts S, S+1)."""
    X = D.reshape(3, 3, 3, 3)
    return sum(X[a, b, :, c].sum() for a in range(3) for b in range(3) for c in range(3) if c != a and c != b)


def effects(D, K):
    """From D on (digit words of K letters, count words of K+1): direct, shift, and the defects E1 and EK."""
    C, V, g = L.steady(K, 300)
    dC, dV, dg = np.zeros(3 ** K), np.zeros(3 ** K), 0.0
    for c in itertools.product(range(3), repeat=K + 1):
        for v in itertools.product(range(3), repeat=K):
            x = D[L.widx(v), L.widx(c)]
            if x and all(a != b for a, b in zip(v, v[1:])):
                for inserted in (0, 1):
                    r = L.new_runs(c, v + (3,), inserted, K)
                    if r:
                        dC[L.widx([k - 1 for k in r[0]])] += x
                        dV[L.widx(r[1])] += x
                        dg += x
    eC, eV = (dC - C * dg) / g, (dV - V * dg) / g                                   # the one-step defect, to first order
    C2, V2, _ = L.steady(K, 300, forcing=(eC, eV), start=(C, V))
    one = abs(eC.reshape(3, -1).sum(1)).sum() + abs(eV.reshape(3, -1).sum(1)).sum()
    return dg, L.gprod(C2, V2, K) - L.gprod(C, V, K), one, abs(eC).sum() + abs(eV).sum()


if __name__ == '__main__':
    m, Smax = int(sys.argv[1]), int(sys.argv[2])
    Imax = min(Smax, int(0.21 * Smax + 2.6 * Smax ** 0.5 + 2))                      # mean number of insertions + 5 s.d.
    K = min(m, 3)
    st = setup(m)
    if sys.argv[3:] == ['direct']:
        D, mass = dependence(st, Smax, 2, 2, Imax)
        print('# chains of order %d; growth of the limit state %.10f; direct effect (1e-5)' % (m, st['g']))
        for S in range(8, Smax + 1):
            print('%4d %10.3f' % (S, direct(D[S]) * 1e5))
        sys.exit()
    if sys.argv[3:] == ['apart']:
        S, linked, free = Smax, link(st, Imax + 1), np.outer(st['pv'], st['pc'])
        f = lambda links: direct(dependence(st, S, 2, 2, Imax, links)[0][S]) * 1e5
        none = f([free] * (Imax + 2))
        print('# chains of order %d; slip %d; direct effect (1e-5) made by links between old runs I apart' % (m, S))
        for i in range(min(Imax, 14) + 1):
            print('%4d %10.3f' % (i, f([free] * i + [linked[i]] + [free] * (Imax + 1 - i)) - none), flush=True)
        print('without links %.3f, all together %.3f' % (none, f(linked)))
        sys.exit()
    D, mass = dependence(st, Smax, K, K + 1, Imax)
    print('# chains of order %d; growth of the limit state %.10f; error of the total mass %.1e' % (m, st['g'], abs(mass[8:] - 1).max()))
    print('# changes of the growth in units of 1e-5; values below about 0.03 are not reliable')
    print('#  S     direct      shift      total        E1        E%d' % K)
    for S in range(6, Smax + 1):
        d, sh, e1, ek = effects(D[S], K)
        print('%4d %10.3f %10.3f %10.3f  %.2e  %.2e' % (S, d * 1e5, sh * 1e5, (d + sh) * 1e5, e1, ek), flush=True)
