# Independent check of freedom.cpp and periods.cpp for small cases. Rows are strings, the growth is found by counting
# sequences exactly with whole numbers, and the counts are compared with a direct run of every right side.
import re, sys
from itertools import product
def step(c, row, beyond):
    r = c + row + beyond
    return ''.join('1' if (r[i] == '1') != (r[i+1] == '1' or r[i+2] == '1') else '0' for i in range(len(row)))
def table(C, m):
    return {(r, f): {step(C[f], r, b) for b in '01'} for r in map(''.join, product('01', repeat=m)) for f in range(4)}
def subsets(C, m):
    T = table(C, m); start = (0, frozenset(map(''.join, product('01', repeat=m)))); todo, E = [start], {}
    while todo:
        s = todo.pop()
        if s in E: continue
        E[s] = []
        for b in '01':
            n = frozenset(y for r in s[1] if r[0] == b for y in T[r, s[0]])
            if n: t = ((s[0]+1) % 4, n); E[s].append(t); todo.append(t)
    return start, E
def counts(start, E, n):     # number of sequences of each length
    now, out = {start: 1}, []
    for _ in range(n):
        nx = {}
        for s, k in now.items():
            for t in E[s]: nx[t] = nx.get(t, 0) + k
        now = nx; out.append(sum(now.values()))
    return out
def direct(C, n):
    W = set()
    for r in map(''.join, product('01', repeat=n)):
        w = ''
        for t in range(n): w += r[0]; r = step(C[t % 4], r[:-1], r[-1]) if len(r) > 1 else r
        W.add(w)
    return len(W)
def possible(C, v, m):       # can column 1 be v repeated for ever, with cell m+1 arbitrary?
    T = table(C, m); S = set(map(''.join, product('01', repeat=m)))
    while True:
        A = S
        for t, b in enumerate(v): A = {y for r in A if r[0] == b for y in T[r, t % 4]}
        if A == S or not A: return bool(A)
        S = A
saved = {(a, int(m)): (int(s), g) for a, m, s, g in re.findall(r'(\d+) m=(\d+) subsets (\d+) growth per step ([\d.]+)', open(sys.argv[1]).read())}
for C in ('0001', '0011', '0111'):
    for m in (4, 6, 8):
        start, E = subsets(C, m); c = counts(start, E, 4000)
        g = '%.4f' % ((c[-1] / c[1999]) ** (1/2000)) if c[-1] < 10**300 else '%.4f' % (2 ** ((len(bin(c[-1])) - len(bin(c[1999]))) / 2000))
        assert len(E) == saved[C, m][0], (C, m, len(E)); assert abs(float(g) - float(saved[C, m][1])) < 2e-3, (C, m, g)
        assert all(direct(C, n) <= c[n-1] for n in range(1, 12))
print('freedom: subsets, growth and direct counts agree for m = 4, 6, 8')
text = open(sys.argv[2]).read()
for C in ('0001', '0011', '0111'):
    for P in (4, 8, 12):
        words = [v for v in map(''.join, product('01', repeat=P)) if all(v[k:] + v[:k] > v for k in range(4, P, 4))]
        left = {v for v in words if possible(C, v, 4)}; left = {v for v in left if possible(C, v, 8)}
        part = re.search(r'P=%d %s:.*\n((?:    .*\n)*)' % (P, C), text)[1]; alive = set(re.findall(r'^    ([01]+)', part, re.M))
        canon = lambda v: min(v[k:] + v[:k] for k in range(0, P, 4))
        assert {canon(v) for v in alive} <= {canon(v) for v in left}, (C, P, alive, left)
        print('periods: centre', C, 'period', P, 'words not excluded with 8 cells:', len(left), 'saved survivors:', len(alive))
