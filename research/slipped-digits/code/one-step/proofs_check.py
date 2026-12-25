"""Computer checks used by the proofs in ONE_STEP.md (standard library only)."""
import itertools, math
from collections import deque

# ---------------------------------------------------------------- the circle rule, from its definition
def runs_circle(w):
    out = []
    for x in w:
        if out and out[-1][1] == x: out[-1][0] += 1
        else: out.append([1, x])
    if len(out) > 1 and out[0][1] == out[-1][1]: out[0][0] += out.pop()[0]
    return out
def circle(w, S):
    r = runs_circle(w); n = len(r)
    return [x for i in range(n) for x in (r[(i + S) % n][0], r[i][1])]
def same_circle(a, b):
    if len(a) != len(b): return False
    s = ''.join(map(str, a)); return ''.join(map(str, b)) in s + s

# ---------------------------------------------------------------- 1. every slip S >= 1 has a loop
A, B = [1,1,3,3,1,2,2,2], [1,1,2,2,1,3,3,2,2,2]            # 4 and 5 runs; fixed by slip 1 in any arrangement
ok = True
for n in range(1, 9):
    for word in itertools.product('AB', repeat=n):
        w = [x for c in word for x in (A if c == 'A' else B)]
        ok &= same_circle(circle(w, 1), w)
print('slip 1 fixes every circle of up to 8 blocks A, B:', ok)
small = {1: '11331222', 2: '11222133', 3: '1133113312221222', 4: '122112223322', 5: '11331222', 6: '1122133222',
         7: '1122212233', 8: '1221122233', 12: '1122212233'}
bad = []
for S in range(1, 3001):
    if S in small: w = [int(c) for c in small[S]]
    else:                                                        # S - 1 = 4a + 5b runs, on which slip S acts as slip 1
        b = next(b for b in range(5) if S - 1 - 5 * b >= 0 and (S - 1 - 5 * b) % 4 == 0); a = (S - 1 - 5 * b) // 4
        w = A * a + B * b; assert len(runs_circle(w)) == S - 1
    if not same_circle(circle(w, S), w): bad.append(S)
print('loops checked directly for S = 1..3000:', 'all good' if not bad else bad[:10])

# ---------------------------------------------------------------- 2. the count and digit of one run are never both 3
seen33 = False
for c in itertools.product((1, 2, 3), repeat=3):                # c0 v0 c1 v1 c2: two neighbouring old digits
    for v in itertools.permutations((1, 2, 3), 2):
        l0 = 1 + (c[0] == v[0]) + (c[1] == v[0]); l1 = 1 + (c[1] == v[1]) + (c[2] == v[1])
        if c[1] in v and l0 == 3 and l1 == 3: seen33 = True
print('two neighbouring new counts both 3 is possible:', seen33)

# ---------------------------------------------------------------- 3. chains for the first three steps
def period(succ, start):
    """gcd of closed-walk lengths, edges (node, length); also whether everything is reached"""
    lev = {start: 0}; q = deque([start])
    while q:
        u = q.popleft()
        for v, l in succ(u):
            if v not in lev: lev[v] = lev[u] + l; q.append(v)
    g = 0
    for u in lev:
        for v, l in succ(u): g = math.gcd(g, lev[u] + l - lev[v])
    return g, lev
pairs = [(c, v) for c in (1, 2, 3) for v in (1, 2, 3)]
Z = [(a, b) for a in pairs for b in pairs if a[1] != b[1]]
blen = lambda z: 2 if z[1][0] not in (z[0][1], z[1][1]) else 1
nxt = {z: [y for y in Z if y[0] == z[1]] for z in Z}
W = [(z, i) for z in Z for i in range(blen(z))]
def succW(w):
    z, i = w
    return [(z, 1)] if i + 1 < blen(z) else [(y, 0) for y in nxt[z]]
def emit(w):
    ((c0, v0), (c1, v1)), i = w
    return (1, c1) if i else (1 + (c0 == v0) + (c1 == v0), v0)   # (count, digit) of the run
g, lev = period(lambda u: [(v, 1) for v in succW(u)], W[0])
back = {w: [] for w in W}
for w in W:
    for u in succW(w): back[u].append(w)
g2, lev2 = period(lambda u: [(v, 1) for v in back[u]], W[0])
print('chain W: %d states, reached forwards %d, backwards %d, period %d' % (len(W), len(lev), len(lev2), g))
S_ = {w: succW(w) for w in W}; E = {w: emit(w) for w in W}
def succWW(p):
    w, x = p
    for u in S_[w]:
        for y in S_[x]:                                          # digits from the first copy, counts from the second
            yield (u, y), 2 if E[y][0] not in (E[w][1], E[u][1]) else 1
g3, lev3 = period(succWW, (W[0], W[0]))
print('two independent copies of W, new runs as length: %d states reached of %d, period %d' % (len(lev3), len(W) ** 2, g3))
