"""Proof for start I on a line: the lengths, the recurrence and the growth. Standard library only, a few seconds.

python3 prove_line.py                 count first, 4 = IV
python3 prove_line.py letter-first    letter first, 4 = IIII (see engine.py)
"""
import csv
import itertools
import os
from fractions import Fraction

import engine as e
from engine import (CYCLOTOMIC, H, K, LETTER_FIRST, POLY, SENT, EQ, FSENT, M, add, add_schema, check_all, close, cut, errors, fill, first, fit,
                    guess, has_b, last_failure, moves, multiply, norm, out, plain, prepare, say, schema, shift, solve, term,
                    unknown)

# ---- the right end -----------------------------------------------------------------------------------------------------
if LETTER_FIRST:                               # the tail runs I, II, III, IIII, IIIII, I, ... and gives a V each time
    TAIL = norm('', '00001')
    START, FIRST = (0, 1, TAIL), 6             # term 6 is a single V and the tail I
else:                                          # a tail I^1, I^2, I^3, I^4, and then a block IV and a new tail I
    x = '0' * H
    for _ in range(120):
        x = ('0000' + out(1, 1, x))[:H]
    TAIL = guess(x)                                # what the tail sends
    START, FIRST = (1, 1, TAIL), 5             # term 5 is this block (IV) followed by the tail I
    add(START)
    close()
    assert TAIL[0][:4] == '0000' and SENT[START] == norm(TAIL[0][4:], TAIL[1])       # SENT itself is proved by check_all()

# ---- signals with several runs (01)^(p k + q), for every k >= K0 ----------------------------------------------------------
K0 = K - 1


def nz(w):
    """normal form"""
    w = list(w)
    while True:
        rest, parts, again = w[-1], [], False
        for v in w[:-1]:
            if v in ('', (0, 0)):
                continue
            if parts and isinstance(v, str) and isinstance(parts[-1], str):
                parts[-1] += v
            elif parts and isinstance(v, tuple) and isinstance(parts[-1], tuple):
                parts[-1] = (parts[-1][0] + v[0], parts[-1][1] + v[1])
            else:
                parts.append(v)
        for n, v in enumerate(parts):
            if isinstance(v, tuple):
                if n and parts[n - 1].endswith('01'):
                    parts[n - 1] = parts[n - 1][:-2]
                    again = True
                elif n + 1 < len(parts) and parts[n + 1].startswith('01'):
                    parts[n + 1] = parts[n + 1][2:]
                    again = True
                elif n + 1 == len(parts) and first(rest, 2) == '01':
                    rest = shift(shift(rest))
                    again = True
                if again:
                    parts[n] = (v[0], v[1] + 1)
                    break
        w = parts + [rest]
        if not again:
            break
    if len(w) == 2 and isinstance(w[0], str):
        w = [norm(w[0] + w[1][0], w[1][1])]
    return w


def runs(w):
    return sum(isinstance(v, tuple) for v in w[:-1])


def at_least(r, low):
    assert r[0] >= 0 and r[0] * K0 + r[1] >= low, ('run too short', r)


def head(w):
    return w[0][0] if isinstance(w[0], str) else '0' if len(w) > 1 else first(w[0], 1)


def tail_of(w):
    if len(w) == 1:
        return [shift(w[0])]
    if isinstance(w[0], str):
        return nz([w[0][1:]] + w[1:])
    at_least(w[0], 1)
    return nz(['1', (w[0][0], w[0][1] - 1)] + w[1:])


def as_family(a, b, w):
    u = w[0] if isinstance(w[0], str) else ''
    r = w[1] if u else w[0]
    at_least(r, K)
    return (a, b, u, w[-1]), r


def sent(a, b, w):
    """what block (a, b) sends when w arrives. The entries looked up here are all proved by check_all()"""
    if runs(w) <= 1:
        if len(w) == 1:
            r = add((a, b, w[0]))
            if r[0] == 'P':
                return [SENT[r[1]]]
            s, m = r[1], (0, r[2])
        else:
            s, m = as_family(a, b, w)
            add_schema(s)
        if s not in FSENT:
            FSENT[s] = fit(s)
        o = FSENT[s]
        return [o[1]] if o[0] == 'P' else nz([o[1], (m[0], m[1] + o[2]), o[3]])
    if isinstance(w[0], tuple):                # frozen while a run lasts
        if (a, b) == (5, 2):                   # 5,2 -> 3,1 -> 5,2 sends 10 each time
            at_least(w[0], 1)
            return nz(['1', (w[0][0], w[0][1] - 1), '0'] + sent(5, 2, nz(w[1:])))
        if (a, b) == (2, 2):                   # 2,2 -> 5,1 -> 2,2 sends 01 each time
            return nz([w[0]] + sent(2, 2, nz(w[1:])))
    new, last = moves(a, b, head(w))
    s = sent(*last, tail_of(w))
    return nz(['1' if a == 5 else '0'] + (sent(*new, s) if new else s))


assert moves(5, 2, '0') == (None, (3, 1)) and moves(3, 1, '1') == (None, (5, 2))
assert moves(2, 2, '0') == (None, (5, 1)) and moves(5, 1, '1') == (None, (2, 2))


def kids(a, b, w):
    if a == 0:
        return [(b, 1 + (head(w) == '1'), tail_of(w))]
    new, last = moves(a, b, head(w))
    d = tail_of(w)
    return ([(*new, sent(*last, d))] if new else []) + [(*last, d)]


def concrete(w):
    return norm(''.join(v if isinstance(v, str) else '01' * v[1] for v in w[:-1]) + w[-1][0], w[-1][1])


# ---- the left end: each time the first block has a = 5 it sends out a V, which becomes a new first block (0, 1) ------------
def next_first(a, b, w):
    """steps until the next first block appears, and the signal that reaches it"""
    n = 1
    while a != 5:
        a, b, w = kids(a, b, w)[0]
        n += 1
    r = sent(*kids(a, b, w)[0])
    close()
    return n, r


def S(p, q):
    if LETTER_FIRST:                           # 0000 (01)^k 0000 (01)^(2k+1) 0000 01010000 01010000 ...
        return nz(['0000', (p, q), '0000', (2 * p, 2 * q + 1), norm('0000', '01010000')])
    """signal of first block number k = p*k + q:  00001 (01)^k 00001 (01)^(2k+2) 000 0101000 0101000 ..."""
    return nz(['00001', (p, q), '00001', (2 * p, 2 * q + 2), norm('000', '0101000')])


n, w = next_first(*START[:2], [TAIL])
gaps, signals = [n], [w]
while len(signals) <= K0:
    n, w = next_first(0, 1, signals[-1])
    gaps.append(n)
    signals.append(w)
assert concrete(signals[K0]) == concrete(S(0, K0))
n, w = next_first(0, 1, S(1, 0))
assert n == 4 and w == S(1, 1)
print('left end: for every k >= %d, signal S(k) leads to S(k+1) after 4 steps' % K0)

# ---- lengths of everything below first block number k >= K0, as a sum of terms coefficient z^(al k + be) unknown -----------
terms = []


def expand(a, b, w, al, be, co, depth=0):
    assert depth < 200
    if runs(w) == 0:
        terms.append((al, be, co, unknown('C', (a, b, w[0]))))
        return
    if runs(w) == 1 and a:
        s, (p, q) = as_family(a, b, w)
        add_schema(s)
        close()
        prepare()
        at_least((p, q), M[s])
        terms.append((al, be, co, unknown('A', s)))
        if s in has_b:
            terms.append((al + 2 * p, be + 2 * (q - M[s]), co, unknown('B', s)))
        return
    pair = {(5, 2): (3, 1), (2, 2): (5, 1)}.get((a, b))
    if pair and isinstance(w[0], tuple):       # E = 1 / (1 - z^2)
        p, q = w[0]
        at_least((p, q), 0)
        for i, v in enumerate((a + b, sum(pair))):
            terms.append((al, be + i, co * v, 'E'))
            terms.append((al + 2 * p, be + 2 * q + i, -co * v, 'E'))
        expand(a, b, nz(w[1:]), al + 2 * p, be + 2 * q, co, depth + 1)
        return
    terms.append((al, be, co * (a + b), 1))
    for y in kids(a, b, w):
        expand(*y, al, be + 1, co, depth + 1)


prepare()
expand(0, 1, S(1, 0), 0, 0, 1)
prepare()
births = list(itertools.accumulate(gaps))
heads = [(t, unknown('C', (0, 1, concrete(w)))) for t, w in zip(births[:K0], signals)]
start = unknown('C', START)
fill()
EQ['E'] = {0: 1}, {'E': {2: 1}}
if LETTER_FIRST:                               # the tail alone, and one first V
    EQ['N'] = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5}, {'N': {5: 1}}
    total = {'N': {0: 1}, start: {0: 1}}
else:                                          # the tail, and a new block IV every 4 steps
    EQ['N'] = {0: 1, 1: 2, 2: 3, 3: 4}, {start: {0: 1}, 'N': {4: 1}}
    total = {'N': {0: 1}}
for t, k in heads:
    term(total, k, t)
for al in sorted({t[0] for t in terms}):       # sum over k >= K0, one first block every 4 steps
    const, lin = {}, {('U', al): {4 + al: 1}}
    for a, be, co, key in terms:
        if a == al:
            power = births[K0] + al * K0 + be
            if key == 1:
                e.padd(const, {power: co})
            else:
                term(lin, key, power, co)
    EQ['U', al] = const, lin
    total['U', al] = {0: 1}
EQ['L'] = {}, total

checks = check_all()
print('closed list: %d states and %d families; all %d exact checks passed' % (len(plain), len(schema), checks))

# ---- the recurrence -------------------------------------------------------------------------------------------------------
bound, n_terms, series = solve()
L = series['L']
print('linear system: %d unknown series, degree bound %d' % (len(EQ), bound))
word, lengths = 'I', []
for i in range(110):
    lengths.append(len(word))
    assert i < FIRST - 1 or L[i - FIRST + 1] == len(word)
    word = say(word)
print('the series gives the length of the literal word for terms %d to 110' % FIRST)
Q = multiply(POLY, *CYCLOTOMIC)
last = last_failure(Q, L, bound)
assert last is not None and errors(Q, L)[last] != 0
print('THEOREM: the recurrence of order %d holds from term %d on (it fails at term %d)' % (len(Q) - 1, last + FIRST + 1, last + FIRST))
for i in range(len(CYCLOTOMIC) + 1):           # no factor can be left out
    f = [POLY] + CYCLOTOMIC
    assert any(errors(multiply(*f[:i], *f[i + 1:]), L)[last + 1:])
print('no factor can be left out, so the recurrence is the shortest one')


# ---- the polynomial ----------------------------------------------------------------------------------------------------------
def divide(u, f, p):
    """quotient and remainder modulo p"""
    u, quotient, inverse = [v % p for v in u], [], pow(f[-1], -1, p)
    while len(u) >= len(f):
        c = u[-1] * inverse % p
        quotient.append(c)
        for i, t in enumerate(f):
            u[len(u) - len(f) + i] = (u[len(u) - len(f) + i] - c * t) % p
        u.pop()
    while u and not u[-1]:
        u.pop()
    return quotient[::-1], u


def common(u, v, p):
    while v:
        u, v = v, divide(u, v, p)[1]
    return u


def factor_degrees(f, p):
    """degrees of the irreducible factors modulo p, or None if a factor is repeated"""
    if len(common(f, divide([i * c for i, c in enumerate(f)][1:], f, p)[1], p)) != 1:
        return None
    found, h, d = [], [0, 1], 0
    while len(f) > 1:
        d += 1
        r, b, n = [1], h, p                    # h = x^(p^d) modulo f
        while n:
            if n & 1:
                r = divide(multiply(r, b), f, p)[1]
            b = divide(multiply(b, b), f, p)[1]
            n >>= 1
        h = r
        t = h + [0] * (2 - len(h))
        t[1] -= 1
        g = common(f, divide(t, f, p)[1], p)
        if len(g) > 1:
            found += [d] * ((len(g) - 1) // d)
            f = divide(f, g, p)[0]
            h = divide(h, f, p)[1] if len(f) > 1 else h
    return found


# A factor over the whole numbers has a degree that is a sum of factor degrees modulo every prime.
degree, possible = len(POLY) - 1, set(range(len(POLY)))
for prime in (3, 5, 7, 11, 13, 17, 19, 23):
    found = factor_degrees(POLY, prime)
    if found:
        sums = {0}
        for d in found:
            sums |= {s + d for s in sums}
        possible &= sums
assert POLY[-1] == 1 and possible == {0, degree}
print('the polynomial of degree %d is irreducible, by its factors modulo small primes' % degree)


def value(v):
    return sum(c * v ** i for i, c in enumerate(POLY))


low = Fraction(11353635195 if LETTER_FIRST else 10980785015, 10 ** 10)
high = low + Fraction(1, 10 ** 10)
assert value(low) < 0 < value(high)
# Every other root is smaller. Graeffe's step replaces the roots by their squares; after 9 steps they are 512th powers.
g = POLY
for _ in range(9):
    h = [c * (-1) ** i for i, c in enumerate(g)]
    g = [c * (-1) ** degree for c in multiply(g, h)[::2]]
assert g[degree] == 1
# Pellet's test at r: |g_d-1| r^(d-1) larger than all other terms together means that d - 1 roots are below r and one is above it.
size = Fraction(113 if LETTER_FIRST else 109, 100)
r = size ** 512
assert abs(g[degree - 1]) * r ** (degree - 1) > sum(abs(c) * r ** i for i, c in enumerate(g) if i != degree - 1)
print('its largest root lies between %.10f and %.10f; the other %d have size below %s' % (low, high, degree - 1, float(size)))
print('PROVED: growth of Roman look-and-say from I = that root')

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
with open(os.path.join(path, 'Roman_letter_first.csv' if LETTER_FIRST else 'Roman_look_and_say.csv'), newline='') as f:
    assert [tuple(map(int, row)) for row in csv.reader(f)] == [(i, POLY[i]) for i in range(degree, -1, -1)]
if not LETTER_FIRST:
    with open(os.path.join(path, 'lengths_from_I.csv'), newline='') as f:
        rows = list(csv.reader(f))[1:]
    assert [int(row[1]) for row in rows] == lengths[:len(rows)] and len(rows) == 100
print('data files agree')