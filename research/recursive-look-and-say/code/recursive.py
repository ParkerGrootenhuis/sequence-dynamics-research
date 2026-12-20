"""Recursive look-and-say: describe the run lengths and the run values separately.

Split the word into maximal runs v1^k1 v2^k2 ... vm^km. Let K = (k1, ..., km) and V = (v1, ..., vm).
Apply ordinary look-and-say to each list, giving LS(K) and LS(V) (each a flat list of
count, symbol, count, symbol, ...). Recombine the two descriptions in one of three ways:

  concat     the next word is LS(K) followed by LS(V)
  alternate  take the next pair from LS(K), then the next pair from LS(V), and so on
  expand     read LS(K) as run lengths and LS(V) as run values, and write the word out

Usage: python3 recursive.py [concat|alternate|expand] [max length]
"""
import sys

def runs(a):
    r = []
    for x in a:
        if r and r[-1][0] == x:
            r[-1][1] += 1
        else:
            r.append([x, 1])
    return r

def ls(seq):
    out = []
    for v, k in runs(seq):
        out += [k, v]
    return out

def step(a, mode):
    r = runs(a)
    K = ls([k for v, k in r])
    V = ls([v for v, k in r])
    if mode == 'concat':
        return tuple(K + V)
    if mode == 'alternate':
        out = []
        for i in range(0, max(len(K), len(V)), 2):
            out += K[i:i + 2] + V[i:i + 2]
        return tuple(out)
    if mode == 'expand':
        out = []
        for k, v in zip(K, V):
            out += [v] * k
        return tuple(out)
    raise ValueError(mode)

def lengths(mode, cap=3_000_000, gens=200):
    a = (1,); L = [1]; seen = {a: 0}
    for n in range(1, gens + 1):
        a = step(a, mode); L.append(len(a))
        if a in seen:
            return L, a, f'step {n} repeats step {seen[a]}'
        seen[a] = n
        if len(a) > cap:
            break
    return L, a, None

if __name__ == '__main__':
    modes = [sys.argv[1]] if len(sys.argv) > 1 else ['concat', 'alternate', 'expand']
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 3_000_000
    for m in modes:
        L, a, cyc = lengths(m, cap)
        n = len(L) - 1
        print(f'{m}: generation {n}, length {L[-1]}; L(n+1)/L(n) at the end: {L[-1] / L[-2]:.5f}; '
              f'L(n)/2^n = {L[-1] / 2 ** n:.6f}' + (f'; {cyc}' if cyc else ''))
        print('   lengths:', L[:16], '...')
