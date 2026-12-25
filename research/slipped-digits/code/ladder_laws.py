"""Accurate shares of long words at the computed steady state, for the ladder programs. See ../LADDER.md.

  LADDER_DIR=DIR python3 ladder_laws.py K        compiles steady_long.cpp and writes DIR/state (patterns up to K tracked; K = 14 for the
                                                 proof, 5 minutes; K = 11 for tests, seconds), DIR/possible and DIR/laws for ladder_links.cpp
Written for this repository.
"""
import os
import subprocess
import sys

import numpy as np

import slip_limit as sl

DIR = os.environ.get('LADDER_DIR', '.')
GROWTH = 1.265410303807134
_state = None


def state():
    global _state
    if _state is None:
        b = open(os.path.join(DIR, 'state'), 'rb').read()
        k = int(np.frombuffer(b, np.int32, 1)[0])
        c, v = np.frombuffer(b, float, 3**k, 4), np.frombuffer(b, float, 3*2**(k-1), 4 + 8*3**k)
        i, h = np.arange(len(v)), 1 << (k-1)          # digits are stored as first digit and turns
        d = [i//h]
        for j in range(k-1):
            d.append((d[-1] + ((i >> (k-2-j)) & 1) + 1) % 3)
        x = np.zeros(3**k)
        x[sum(d[j]*3**(k-1-j) for j in range(k))] = v
        _state = k, c, x
    return _state


def counts(m):
    """Shares of all words of m counts, indexed in base 3."""
    return state()[1].reshape(3**m, -1).sum(1)


def digits(m):
    return state()[2].reshape(3**m, -1).sum(1)


def possible(n):
    """A set of words of n counts that contains every such word at any steady state (exact, combinatorial)."""
    if n == 1:
        return np.arange(3)
    ok = np.ones(9, bool)
    for m in range(2, n+1):
        w = np.arange(3**m)
        S = ok if m == 2 else ok[w//3] & ok[w % 3**(m-1)]
        if m <= 7:
            e = np.arange(3**(m+1))
            cand = np.nonzero(S[e//3] & S[e % 3**m])[0]
            T = np.zeros(3**m, bool)
            T[np.unique(sl.transitions(cand[:, None]//sl.code(m+1) % 3, m)[2])] = True
            S = S & T
        ok = S
    return np.nonzero(ok)[0]


def main(K):
    here = os.path.dirname(os.path.abspath(__file__))
    exe = os.path.join(DIR, 'steady_long')
    subprocess.check_call(['g++', '-O3', '-march=native', '-fopenmp', '-o', exe, os.path.join(here, 'steady_long.cpp')])
    last = '-'
    for k in range(6, K+1):
        out = os.path.join(DIR, 'state%d' % k)
        text = subprocess.check_output([exe, str(k), '60' if last == '-' else '30', last, out], text=True)
        last = out
        print(k, text.strip().split('\n')[-1], flush=True)
    os.replace(last, os.path.join(DIR, 'state'))
    with open(os.path.join(DIR, 'possible'), 'w') as f:
        for m in range(1, 9):
            w = possible(m)
            f.write('%d %d\n%s\n' % (m, len(w), ' '.join(map(str, w))))
    with open(os.path.join(DIR, 'laws'), 'w') as f:
        od, oc = K-1, K-2
        f.write('%d %d %.17g\n' % (od, oc, GROWTH))
        for x in (digits(od+1), counts(oc+1)):
            y = x.reshape(-1, 3)
            t = y.sum(1)
            keep = np.nonzero(t > 1e-17)[0]
            f.write('%d\n' % len(keep))
            f.write('\n'.join('%d %.17g %.17g %.17g %.17g' % (i, t[i], *(y[i]/t[i])) for i in keep) + '\n')


if __name__ == '__main__':
    main(int(sys.argv[1]))
