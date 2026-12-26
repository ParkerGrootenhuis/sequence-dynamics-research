"""Checks a certificate of ends.cpp, using only the rule as it is written in words.   python3 check_ends.py FILE
With 'windows S' it writes the frozen windows and cores that ends.cpp reads.

Each line has a core, the runs outside it (nearest first) and a whole number h <= 0; h = 1 says that the state cannot occur.
Checked: the cores are all frozen words of their length; for every core the lines cover every possible outside exactly once; and for
every line x and every line y that can follow it, runs(x) + h(y) >= h(x), where runs(x) is q * lost - p, or S - gained."""
import sys, itertools, time
from collections import defaultdict, Counter
from fractions import Fraction
if not __debug__: sys.exit('the checks are assertions, which python -O leaves out: run without -O')
t0 = time.time(); write = sys.argv[1] == 'windows'; lines = None if write else open(sys.argv[1])
S, side, p, q = (sys.argv[2], 'right', 0, 0) if write else lines.readline().split(); S, p, q = int(S), int(p), int(q); K = S + 1
RUN = [(v, k) for v in (1, 2, 3) for k in (1, 2, 3)]
def image(r):
    """write the digits late: before digit i comes the length of run i+S. Returns the runs that r decides, from the one with digit 0 on"""
    t = ''.join(str(r[i + S][1]) + str(r[i][0]) for i in range(len(r) - S)); y = [(int(d), len(list(g))) for d, g in itertools.groupby(t)]
    if t[0] != t[1]: y = y[1:]                                            # that length belongs to the run before
    return y[:-1]                                                         # the last run can still get longer
# frozen windows of S+2 runs: the first run stays and nothing new follows it, and they can be continued for ever both ways
words = [w for w in itertools.product(RUN, repeat=K) if all(w[i][0] != w[i + 1][0] for i in range(K - 1))]
F = {w + (x,) for w in words for x in RUN if x[0] != w[-1][0] and image(w + (x,)) == [w[0]]}
while True:
    a = {w[:-1] for w in F}; b = {w[1:] for w in F}; G = {w for w in F if w[1:] in a and w[:-1] in b}
    if G == F: break
    F = G
cores = {w[:-1] for w in F}
if side == 'right':
    for _ in range(K): cores = {w + (x,) for w in cores for x in RUN if w[-K:] + (x,) in F}
if write:
    num = lambda w: ' '.join(str(RUN.index(r)) for r in w); print(S, K + 1, 2 * K, len(F), len(cores)); print('\n'.join(map(num, sorted(F) + sorted(cores)))); sys.exit()
ends = defaultdict(list)                                                  # cores with a given ending
for w in cores:
    for i in range(len(w)): ends[w[i:]].append(w)
turn = {(a, r): str((r[0] - a - 1) % 3 * 3 + r[1] - 1) for a in (1, 2, 3) for r in RUN if r[0] != a}; back = {(a, c): r for (a, r), c in turn.items()}
state = defaultdict(dict); low = 0
for l in lines:
    f = l.split(' '); w = tuple(RUN[int(x)] for x in f[0]); assert f[1] and f[1] not in state[w]; state[w][f[1]] = int(f[2]); low = min(low, int(f[2]))
assert set(state) == cores
least = {}                                                                # least h of the lines that begin like this
for w, s in state.items():
    m = {}
    assert sum(Fraction(n, 6 ** d) for d, n in Counter(map(len, s)).items()) == 1
    for c, h in s.items():
        for i in range(len(c)):
            if h < m.get(c[:i], 2): m[c[:i]] = h
        assert c not in m                                                 # no line continues another one
    for c, h in s.items(): assert c not in m; m[c] = h
    least[w] = m
n = can = 0
for w, s in state.items():
    m0 = least[w]
    for c, h in s.items():
        n += 1; r = list(w)
        if side == 'right':
            for x in c: r.append(back[r[-1][0], x])
            impossible = tuple(r[len(w) - K:len(w) + 1]) in F
        else:
            for x in c: r.insert(0, back[r[0][0], x])
            impossible = tuple(r[len(c) - 1:len(c) + K]) in F
        assert (h == 1) == impossible
        if impossible: continue
        assert h <= 0; can += 1; y = image(r)
        if side == 'right':
            assert y[:K] == list(w[:K]); e = K                            # e runs of the piece are left
            while tuple(y[e - K:e + 1]) in F: e += 1; assert e < len(y)
            out = y[e:]; near = y[e - 1][0]; nxt = ends[tuple(y[:e])]; value = q * (len(w) - e) - p
        else:
            b = len(y); y += w
            old = b
            while b > 0 and tuple(y[b - 1:b + K]) in F: b -= 1
            assert b > 0; out = y[:b][::-1]; near = y[b][0]; nxt = [tuple(y[b:b + K])]; value = S - (old - b)
        code = ''
        for x in out: code += turn[near, x]; near = x[0]
        assert nxt
        for z in nxt:
            m = least[z]; g = m.get(code)
            if g is None: g = next(m[code[:i]] for i in range(len(code) - 1, 0, -1) if code[:i] in m)       # the line that decides less
            assert g == 1 or value + g >= h
print('S=%d %s: %d lines checked, %d can occur. In T steps the %s' % (S, side, n, can, 'right end loses at least (%d T - %d)/%d runs' % (p, -low, q) if side == 'right' else 'left end gains at most %d T + %d runs' % (S, -low)))
print('   %.0f s' % (time.time() - t0), file=sys.stderr)