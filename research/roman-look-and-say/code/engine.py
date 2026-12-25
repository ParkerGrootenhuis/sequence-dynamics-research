"""Exact machinery for Roman look-and-say. Standard library only. The idea is explained in ../REPORT.md.

The usual rule is count first, 4 = IV. With the argument letter-first, the programs treat the rule of ../OTHER_RULES.md
instead: letter first, then the count, 4 = IIII. All words of that rule are written backwards here, so that signals travel
to the left in both rules.

A word is a row of blocks I^a V^b. The only thing a block needs to know about the rest of the word is, at each step,
whether the block on its right has a = 5. Written as a string of 0s and 1s, for ever, this is the block's SIGNAL.

  state    (a, b, s)              block I^a V^b whose signal is s = (pre, per), meaning pre per per per ...
  family   (a, b, u, (pre, per))  the states (a, b, u (01)^m pre per per ...) for EVERY whole number m >= K
  word     [str or (p, q), ..., (pre, per)]   signal with several runs (01)^(p k + q), used at the left end

For each state and family we GUESS the signal that its first line of descent sends to the left (with finite strings), and
then check_all() PROVES every guess by exact comparisons.
"""
import re
import sys
from collections import deque
from functools import lru_cache

sys.setrecursionlimit(100000)
LETTER_FIRST = 'letter-first' in sys.argv[1:]
K = 8          # smallest m in a family
H = 420        # length of the finite strings used for guessing
P17 = [-1, -1, -1, 0, 1, 0, -1, -1, -1, 0, 1, 1, 0, -1, -1, 0, 1, 1]      # lowest degree first
P26 = [-2, 2, -2, 2, -2, 1, -3, 3, -3, 1, -1, 1, -1, 0, 0, 0, 0, 0, 0, -1, 1, -1, 1, -1, 1, -1, 1]
POLY = P26 if LETTER_FIRST else P17
CYCLOTOMIC = [[1, 1], [-1, 1], [-1, 1], [1, 0, 1], [1, 1, 1], [1] * 5]


# ---- the literal rule, used only for comparison -------------------------------------------------------------------
def roman(n):
    s = ''
    for v, r in ((100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            s += r
            n -= v
    return s


RUN = re.compile(r'(.)\1*')


def say(word, circle=False):
    """one step; for the letter-first rule the word and the result are both written backwards"""
    if circle and len(set(word)) > 1:
        i = next(i for i in range(len(word)) if word[i] != word[i - 1])
        word = word[i:] + word[:i]
    if LETTER_FIRST:
        return RUN.sub(lambda m: roman(len(m[0])).replace('IV', 'IIII').replace('IX', 'VIIII')[::-1] + m[1], word)
    return RUN.sub(lambda m: roman(len(m[0])) + m[1], word)


# ---- one step of a block --------------------------------------------------------------------------------------------
def moves(a, b, bit):
    """new block split off on the left (or None), and the block that carries on; bit is the first bit of the signal"""
    nb = 1 + (bit == '1')
    if LETTER_FIRST:
        assert 1 <= a <= 7, 'a run of eight would appear'
        return (None, (a + 1 + b, nb)) if a <= 4 else (None if a == 5 else (a - 5, 1), (1 + b, nb))
    if a <= 3:
        assert a + 1 + b <= 5, 'a run of six would appear'
        return None, (a + 1 + b, nb)
    return (None if a == 5 else (1, 1)), (1 + b, nb)


@lru_cache(None)
def out(a, b, s):
    """what block (a, b) sends to the left during len(s) + 1 steps, when the finite string s arrives"""
    e = '1' if a == 5 else '0'
    if not s:
        return e
    new, last = moves(a, b, s[0])
    r = out(*last, s[1:])
    return e + (out(*new, r[:len(s) - 1]) if new else r)


# ---- signals ----------------------------------------------------------------------------------------------------------
def norm(pre, per):
    """shortest form of pre per per ... (exact)"""
    for d in range(1, len(per) + 1):
        if len(per) % d == 0 and per[:d] * (len(per) // d) == per:
            per = per[:d]
            break
    while pre and pre[-1] == per[-1]:
        pre, per = pre[:-1], per[-1] + per[:-1]
    return pre, per


def first(s, n):
    return (s[0] + s[1] * (n // len(s[1]) + 1))[:n]


def shift(s):
    return (s[0][1:], s[1]) if s[0] else norm('', s[1][1:] + s[1][0])


def guess(f, maxp=14):
    """eventually periodic signal that a finite string seems to follow"""
    for p in range(1, maxp + 1):
        k = len(f) - p
        while k and f[k - 1] == f[k - 1 + p]:
            k -= 1
        if len(f) - k >= 2 * p + 60:
            return norm(f[:k], f[k:k + p])
    raise ValueError('no period: ' + f)


def guess_sent(a, b, s):
    return guess(out(a, b, first(s, H - 1)))


def cut(s, least=K):
    """(u, k, rest) for the first run (01)^k with k >= least, or None"""
    t = first(s, len(s[0]) + 2 * len(s[1]) + 40)
    i = t.find('01' * least)
    if i < 0:
        return None
    k = least
    while t[i + 2 * k:i + 2 * k + 2] == '01':
        k += 1
    assert i + 2 * k < len(t) - 2, ('endless 01', s)
    r = s
    for _ in range(i + 2 * k):
        r = shift(r)
    return t[:i], k, r


def fam(u, c, rest):
    """normal form of u (01)^(m + c) rest"""
    while first(rest, 2) == '01':
        rest = shift(shift(rest))
        c += 1
    while u.endswith('01'):
        u = u[:-2]
        c += 1
    return u, c, rest


def fam_shift(f):
    u, c, t = f
    return (u[1:], c, t) if u else fam('1', c - 1, t)


def inst(f, m):
    u, c, t = f
    assert m + c >= 0
    return norm(u + '01' * (m + c) + t[0], t[1])


# ---- the list of states and families ---------------------------------------------------------------------------------
plain, schema = {}, {}      # state or family -> children: ('P', state) or ('F', family, change of m)
SENT, FSENT = {}, {}        # signal sent to the left; for a family ('F', u, c, rest) or, if it does not depend on m, ('P', signal)
todo = deque()


def member(s, m):
    return s[0], s[1], inst((s[2], 0, s[3]), m)


def add_schema(s):
    if s not in schema:
        schema[s] = None
        todo.append(('F', s))


def add(x):
    q = cut(x[2])
    if q:
        s = (x[0], x[1], q[0], q[2])
        add_schema(s)
        return 'F', s, q[1]
    if x not in plain:
        plain[x] = None
        SENT[x] = guess_sent(*x)
        todo.append(('P', x))
    return 'P', x


def fit(s):
    """guess what a family sends, from three values of m"""
    ms = (K + 6, K + 9, K + 13)
    r = [guess_sent(*member(s, m)) for m in ms]
    if r[0] == r[1] == r[2]:
        return 'P', r[0]
    q = [cut(z, K + 3) for z in r]
    assert all(q) and len({(z[0], z[2]) for z in q}) == 1 and len({z[1] - m for z, m in zip(q, ms)}) == 1, (s, r)
    return 'F', q[0][0], q[0][1] - ms[0], q[0][2]


def close():
    """add children until nothing new appears"""
    n = 0
    while todo:
        kind, s = todo.popleft()
        n += 1
        assert n < 5000, 'the list does not close'
        if kind == 'P':
            a, b, sig = s
            new, last = moves(a, b, first(sig, 1))
            x = last + (shift(sig),)
            ch = [add(x)]
            if new:
                ch.insert(0, add(new + (guess_sent(*x),)))
        else:
            a, b, u, t = s
            new, last = moves(a, b, u[0] if u else '0')
            g = fam_shift((u, 0, t))
            x = (last[0], last[1], g[0], g[2])
            add_schema(x)
            ch = [('F', x, g[1])]
            if new:
                o = fit(x)
                if o[0] == 'P':
                    ch.insert(0, add(new + (o[1],)))
                else:
                    z = (new[0], new[1], o[1], o[3])
                    add_schema(z)
                    ch.insert(0, ('F', z, o[2] + g[1]))
            for c in ch:                       # numbers that fall below K are single states
                if c[0] == 'F':
                    for m in range(K, K - c[2]):
                        assert add(member(c[1], m + c[2]))[0] == 'P'
        (plain if kind == 'P' else schema)[s] = ch


def check_all():
    """PROOF of every guess. For a state x with children: SENT[x] must start with the bit of x and go on with what its first
    child sends; the last child must hear the shifted signal; a block split off must hear what the last child sends. By
    induction on the step these conditions have only one solution, so the guesses are the true signals."""
    assert not todo
    for s in schema:
        FSENT[s] = fit(s)
        assert FSENT[s][0] == 'P' or K + FSENT[s][2] >= 0
        assert all(c[0] == 'P' or K + c[2] >= 0 for c in schema[s])
    n = 0

    def at(sig, m):
        return sig[1] if sig[0] == 'P' else inst(sig[1:], m)

    def sent(ch):
        if ch[0] == 'P':
            return 'P', SENT[ch[1]]
        o = FSENT[ch[1]]
        return o if o[0] == 'P' else ('F', o[1], o[2] + ch[2], o[3])

    for s, ch in plain.items():
        a, b, sig = s
        new, last = moves(a, b, first(sig, 1))
        states = [c[1] if c[0] == 'P' else member(c[1], c[2]) for c in ch]
        sends = [SENT[c[1]] if c[0] == 'P' else at(FSENT[c[1]], c[2]) for c in ch]
        assert [x[:2] for x in states] == ([new] if new else []) + [last]
        assert first(SENT[s], 1) == ('1' if a == 5 else '0')
        assert shift(SENT[s]) == sends[0], s
        assert states[-1][2] == shift(sig), s
        assert not new or states[0][2] == sends[1], s
        n += 5
    for s, ch in schema.items():
        a, b, u, t = s
        o = FSENT[s]
        new, last = moves(a, b, u[0] if u else '0')
        assert [c[1][:2] for c in ch] == ([new] if new else []) + [last]
        assert (first(o[1], 1) if o[0] == 'P' else o[1][:1] or '0') == ('1' if a == 5 else '0')
        assert (('P', shift(o[1])) if o[0] == 'P' else ('F',) + fam_shift(o[1:])) == sent(ch[0]), s
        c = ch[-1]
        assert c[0] == 'F' and (c[1][2], c[2], c[1][3]) == fam_shift((u, 0, t)), s
        if new:
            c = ch[0]
            assert sent(ch[1]) == (('P', c[1][2]) if c[0] == 'P' else ('F', c[1][2], c[2], c[1][3])), s
        n += 5
        for c in ch:                           # members with m < K: the single state sends what the formula says
            if c[0] == 'F':
                for m in range(K, K - c[2]):
                    x = member(c[1], m + c[2])
                    assert SENT[x] == at(FSENT[c[1]], m + c[2]), x
                    n += 1
    return n


# ---- total lengths as power series -----------------------------------------------------------------------------------
# F(x) = sum over n of (letters in the descendants of x after n steps) z^n.  For a member m >= M[s] of a family s,
# F = A_s + z^(2 (m - M[s])) B_s .  EQ holds one linear equation per unknown: (constant, {unknown: polynomial}), where a
# polynomial is {power: coefficient}.
EQ, need = {}, []
frozen, M, has_b = {}, {}, set()


def padd(p, q):
    for e, v in q.items():
        assert e >= 0
        p[e] = p.get(e, 0) + v


def term(lin, key, e, c=1):
    padd(lin.setdefault(key, {}), {e: c})


def unknown(kind, x):
    k = (kind, x)
    if k not in EQ:
        EQ[k] = None
        need.append(k)
    return k


def family_children(s):
    return [c for c in schema[s] if c[0] == 'F']


def prepare():
    """frozen pairs p -> q -> p, where p -> q lowers m by one; and M[s], from which the formula holds"""
    frozen.clear(), M.clear(), has_b.clear()
    for p in schema:
        for _, q, c in family_children(p):
            if c == -1 and len(schema[p]) == 1 and schema[q] == [('F', p, 0)]:
                frozen[p], frozen[q] = ('p', q), ('q', p)
    M.update({s: K - 1 if frozen.get(s, ('',))[0] == 'q' else K for s in schema})
    has_b.update(frozen)
    for _ in range(100):
        old = dict(M), len(has_b)
        for s in schema:
            if s not in frozen:
                for _, t, c in family_children(s):
                    M[s] = max(M[s], M[t] - c)
                    if t in has_b:
                        has_b.add(s)
        if old == (dict(M), len(has_b)):
            return
    raise AssertionError('no common starting number')


def children(x):
    a, b, sig = x
    if a == 0:                                 # a single V at the left end
        return [(b, 1 + (first(sig, 1) == '1'), shift(sig))]
    r = add(x)
    ch, m = (plain[x], 0) if r[0] == 'P' else (schema[r[1]], r[2])
    return [c[1] if c[0] == 'P' else member(c[1], m + c[2]) for c in ch]


def equation(kind, x):
    const, lin = {}, {}
    if kind == 'C':
        if x[0]:
            before = len(schema)
            r = add(x)
            close()
            if len(schema) != before:
                prepare()                      # the old list was closed, so older families keep their M
            if r[0] == 'F' and r[2] >= M[r[1]]:
                term(lin, unknown('A', r[1]), 0)
                if r[1] in has_b:
                    term(lin, unknown('B', r[1]), 2 * (r[2] - M[r[1]]))
                return const, lin
        const = {0: x[0] + x[1]}
        for y in children(x):
            term(lin, unknown('C', y), 1)
    elif kind == 'A':
        const = {0: x[0] + x[1]}
        for c in schema[x]:
            term(lin, unknown('C' if c[0] == 'P' else 'A', c[1]), 1)
    elif x in frozen and frozen[x][0] == 'q':  # F at m = K - 1 is the series of a single state
        term(lin, unknown('C', member(x, K - 1)), 0)
        term(lin, unknown('A', x), 0, -1)
    else:
        for _, t, c in family_children(x):
            if t in has_b:
                term(lin, unknown('B', t), 1 + 2 * (M[x] + c - M[t]))
    return const, lin


def fill():
    while need:
        k = need.pop()
        EQ[k] = equation(*k)


def solve():
    """degree bound of the system, and every series up to z^(N-1) as exact whole numbers. The equations can be ordered so that
    each uses only later ones at z = 0, so the determinant is 1 there; by Cramer's rule each unknown is a fraction whose top
    and bottom have degree at most the bound."""
    order, mark = [], {}

    def visit(k):
        if mark.get(k) == 2:
            return
        assert k not in mark, 'singular at z = 0'
        mark[k] = 1
        for j, p in EQ[k][1].items():
            if p.get(0):
                visit(j)
        mark[k] = 2
        order.append(k)
    for k in EQ:
        visit(k)
    bound = sum(max([0] + list(c) + [e for p in lin.values() for e in p]) for c, lin in EQ.values())
    n_terms = 2 * bound + 100
    ser = {k: [] for k in EQ}
    flat = [(ser[k], EQ[k][0], [(ser[j], e, v) for j, p in EQ[k][1].items() for e, v in p.items() if v]) for k in order]
    for n in range(n_terms):
        for dst, c, lin in flat:
            dst.append(c.get(n, 0) + sum(v * s[n - e] for s, e, v in lin if n >= e))
    return bound, n_terms, ser


def multiply(*factors):
    r = [1]
    for f in factors:
        r = [sum(r[i] * f[n - i] for i in range(len(r)) if 0 <= n - i < len(f)) for n in range(len(r) + len(f) - 1)]
    return r


def errors(q, series):
    return [sum(c * series[i + j] for j, c in enumerate(q)) for i in range(len(series) - len(q) + 1)]


def last_failure(q, series, bound):
    """last place where the recurrence q fails, or None if the series is too short to prove that it never fails again.
    (series times q reversed) minus a polynomial of degree last + order is a fraction with top degree <= bound + last + order,
    so it is zero as soon as its first bound + last + order + 1 coefficients are zero."""
    e = errors(q, series)
    last = max([i for i, v in enumerate(e) if v], default=-1)
    return last if len(series) - 1 >= bound + max(last, 0) + len(q) - 1 else None