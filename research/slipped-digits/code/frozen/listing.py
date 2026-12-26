"""Slip 1, digits and run lengths 1 to 3. Lists every stretch run by run; no state machine. Plain Python, a few seconds.

A run is (digit, length). In one step run i becomes (v, 1 + [c = v] + [d = v]), with v its digit and c, d the lengths of runs i+1 and
i+2; if d is neither v nor the digit of run i+1, a new run (d, 1) follows it. FROZEN are the windows of 3 runs of rows that one step
does not change; a frozen piece is a stretch all of whose windows are FROZEN.
1. rows whose windows are all frozen are the chains of four blocks, and one step does not change them
2. a stretch without a new run in five steps is frozen, but for a few runs at its ends; four steps are not enough
3. a stretch that is frozen after one step was frozen before, but for a few runs at its ends
4. the most a long frozen piece can gain at its left end in T steps"""
import itertools, random, sys
RUNS = [(v, k) for v in (1, 2, 3) for k in (1, 2, 3)]
def step(r, new=None):
    """the next row, as far as the stretch r decides it; new collects the inserted runs"""
    out = []
    for i in range(len(r) - 2):
        v = r[i][0]; c = r[i + 1][1]; d = r[i + 2][1]; out.append((v, 1 + (c == v) + (d == v)))
        if d != v and d != r[i + 1][0]:
            out.append((d, 1))
            if new is not None: new.append(i)
    return out
def say(circle):
    """slip 1 straight from the words: each run's length, then the digit one run further on; the pieces are written after each other"""
    n = len(circle); s = ''
    for i in range(n): s += str(circle[(i + 1) % n][1]) + str(circle[i][0])
    return s
def cyclic(circle):
    n = len(circle); r = list(circle) * (1 + -(-2 // n)); return step(r[:n + 2])
def runs(s): return [(int(d), len(list(g))) for d, g in itertools.groupby(s)]
def turn(s): return min(s[i:] + s[:i] for i in range(len(s)))

# the run form against the words
random.seed(1); tests = 0
for _ in range(20000):
    n = random.randint(2, 9); r = [random.choice(RUNS) for _ in range(n)]
    if any(r[i][0] == r[i - 1][0] for i in range(n)): continue
    assert turn(''.join(str(v) * k for v, k in cyclic(r))) == turn(say(r)); tests += 1
print('run form equals the rule on', tests, 'random circles')

# 1. frozen windows, from the definition, then what can be continued for ever both ways
F = {w for w in itertools.product(RUNS, repeat=3) if w[0][0] != w[1][0] != w[2][0] and step(w) == [w[0]]}
while True:
    G = {w for w in F if any(w[1:] + (x,) in F for x in RUNS) and any((x,) + w[:2] in F for x in RUNS)}
    if G == F: break
    F = G
BLOCKS = ['11331222', '1122133222', '112212233222', '112232233222']; B = {w[i:i + 3] for t in itertools.product(BLOCKS, repeat=2) for w in [tuple(runs(''.join(t) + t[0]))] for i in range(len(w) - 2)}
assert B == F
# and every frozen row is a chain: read on from 1^2 after 2^3, the only way is a block and then 1^2 after 2^3 again
found = set(); todo = [((2, 3), (1, 2))]
while todo:
    p = todo.pop()
    for x in RUNS:
        if p[-2:] + (x,) in F:
            if p[-1] == (2, 3) and x == (1, 2): found.add(''.join(str(v) * k for v, k in p[1:]))
            else: assert len(p) < 12; todo.append(p + (x,))
assert found == set(BLOCKS); print('1. frozen windows of 3 runs:', len(F), '| blocks:', ' '.join(sorted(found, key=lambda s: (len(s), s))))
def still(w, J):
    r = list(w)
    for _ in range(J):
        new = []; r = step(r, new)
        if new: return False
        if len(r) < 3: break
    return True
def margins(ok, m):
    """ok looks at the first m runs of a stretch. Stretches are built from right to left, and only their first m - 1 runs matter for
    what can be put before them. Returns (a, b): in a longer stretch all runs but a on the left and b on the right are frozen."""
    def longer(W): return {((x,) + w)[:m - 1] for w in W for x in RUNS if x[0] != w[0][0] and ok((x,) + w)}
    W = {(x,) for x in RUNS}; best = None; b = -1; size = 1; most = 0
    while size < m - 1: W = longer(W); size += 1
    while True:                                                                       # W: the possible first m - 1 runs of a stretch of m - 1 + e runs
        most = max(most, len(W)); b += 1; X = {w for w in W if w[:3] not in F}; a = 0; seen = set()
        while X and frozenset(X) not in seen: seen.add(frozenset(X)); X = longer(X); a += 1
        if not X: return (a, m - 2 + b), most
        V = longer(W)
        if V == W: return None, most
        W = V
# 2. five steps without a new run
def no_new_run(J):
    m, most = margins(lambda w: still(w[:2 * J + 1], J), 2 * J + 1)
    print('2. no new run in %d steps (at most %d beginnings):' % (J, most), 'need not be frozen' if m is None else 'frozen but for at most %d runs on the left and %d on the right' % m, flush=True)
# 3. frozen after one step
def later(w):
    r = step(w); return all(tuple(r[i:i + 3]) in F for i in range(len(r) - 2))
def before():
    m, most = margins(lambda w: later(w[:6]), 6); print('3. frozen after one step: frozen before, but for at most %d runs on the left and %d on the right' % m, flush=True)
# 4. left end: the first two runs of the piece and the W runs before it; what lies further left may be anything
def left_end(W, T):
    heads = sorted({w[:2] for w in F}); state = {}
    for h in heads:
        for turnings in itertools.product(range(6), repeat=W):                       # nearest run first
            r = list(h)
            for x in turnings: r.insert(0, ((r[0][0] + x // 3) % 3 + 1, x % 3 + 1))
            if tuple(r[W - 1:W + 2]) in F: continue                                  # then the piece would begin earlier
            y = step(r) + list(h); s = len(y) - 2; g = 0                             # y: new runs before the piece, then its first two runs
            while s - g - 1 >= 0 and tuple(y[s - g - 1:s - g + 2]) in F: g += 1
            assert s - g > 0; b = s - g; code = tuple(((y[i][0] - y[i + 1][0] - 1) % 3) * 3 + y[i][1] - 1 for i in range(b - 1, max(-1, b - 1 - W), -1)); state[h, turnings] = (g, (y[b], y[b + 1]), code)
    best = {k: 0 for k in state}; out = []
    for _ in range(T):
        top = {}
        for (h, c), v in best.items():
            for i in range(W + 1): top[h, c[:i]] = max(top.get((h, c[:i]), -1), v)
        best = {k: g + top[h, c] for k, (g, h, c) in state.items()}; out.append(max(best.values()))
    return out
if __name__ == '__main__':
    part = sys.argv[1:] or ['4', '5', 'before', 'left']
    for J in (4, 5):
        if str(J) in part: no_new_run(J)
    if 'before' in part: before()
    if 'words' in part:                                                               # whole stretches, as in ChatGPT's check
        def words(ok, n):
            W = [()]
            for _ in range(n): W = [(x,) + w for w in W for x in RUNS if (not w or x[0] != w[0][0]) and ok((x,) + w)]
            return W
        W = words(later, 9); print('words: 9 runs, frozen after one step: %d, not frozen at runs 3 to 5: %d' % (len(W), sum(w[2:5] not in F for w in W)))
        W = words(lambda w: still(w[:11], 5), 19); print('words: 19 runs, no new run in 5 steps: %d, not frozen at runs 8 to 10: %d' % (len(W), sum(w[7:10] not in F for w in W)))
    if 'left' in part:
        for W in (3, 4):
            g = left_end(W, 70); assert g == [t + 2 for t in range(70)]                # T + 1 in T steps
            print('4. looking at %d runs, the left end gains at most' % W, ', '.join('%d in %d steps' % (g[t - 1], t) for t in (1, 2, 10, 70)), flush=True)
