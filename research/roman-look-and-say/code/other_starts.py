"""Numerical only: other starts, the two rules without fast growth, and ordinary cuts. About a minute on 16 processors.
Finds the shortest recurrence of the lengths modulo the prime 2^61 - 1 and looks for the polynomial of degree 17 in it."""
import itertools
import re
from multiprocessing import Pool

from engine import P17, roman, say

P = 2 ** 61 - 1


def shortest(s):
    """Berlekamp-Massey; coefficients, highest degree first"""
    c, b, size, m, d0 = [1], [1], 0, 1, 1
    for n in range(len(s)):
        d = sum(c[i] * s[n - i] for i in range(min(size, len(c) - 1) + 1)) % P
        if d == 0:
            m += 1
            continue
        old, f = c[:], d * pow(d0, -1, P) % P
        c += [0] * (len(b) + m - len(c))
        for i, v in enumerate(b):
            c[i + m] = (c[i + m] - f * v) % P
        if 2 * size <= n:
            size, b, d0, m = n + 1 - size, old, d, 1
        else:
            m += 1
    return (c + [0] * (size + 1))[:size + 1]


def divide(c, q):
    c, r = c[:], []
    while len(c) >= len(q):
        r.append(c[0])
        c = [(c[i] - r[-1] * (q[i] if i < len(q) else 0)) % P for i in range(1, len(c))]
    return r, not any(c)


def job(a):
    w, circle = a
    s, lengths = w, []
    while len(lengths) < 260 and len(s) < 1500000:
        lengths.append(len(s))
        s = say(s, circle)
    x = lengths[30:]                           # skip the first 30 terms
    c = shortest(x)
    q, ok = divide(c, P17[::-1])
    ones = q if ok else c                      # what is left should only have roots of unity: divide by x - 1, x + 1, ...
    for f in ([1, -1], [1, 1], [1, 0, 1], [1, 1, 1], [1] * 5):
        while len(ones) >= len(f) and divide(ones, f)[1]:
            ones = divide(ones, f)[0]
    return w, circle, len(c) - 1, len(x) - 2 * (len(c) - 1), ok, len(ones) == 1


def linear(w, letter_first=False):
    """count first with 4 = IIII, or letter first with 4 = IV: is the growth per 60 steps constant at the end of 900 steps?"""
    lengths = []
    for _ in range(901):
        lengths.append(len(w))
        if letter_first:
            w = re.sub(r'(.)\1*', lambda m: m[1] + roman(len(m[0])), w)
        else:
            w = re.sub(r'(.)\1*', lambda m: roman(len(m[0])).replace('IV', 'IIII').replace('IX', 'VIIII') + m[1], w)
    d = {lengths[i + 60] - lengths[i] for i in range(780, 841)}
    return lengths[-1], sorted(d)


def ordinary_cuts(term):
    """cut term number `term` between two runs; let both parts evolve alone; when do the touching letters become equal?"""
    s = 'I'
    for _ in range(term - 1):
        s = say(s)
    clash = []
    for m in re.finditer(r'(?<=I)V|(?<=V)I', s):
        right, last = s[m.start():], s[m.start() - 1]     # the last letter of the left part never changes
        n = 0
        while right[0] != last and n < 60:
            right, n = say(right[:200]), n + 1            # the first letter depends only on the beginning
        clash.append(n)
    return clash


if __name__ == '__main__':
    lines = [(''.join(t), False) for n in range(1, 7) for t in itertools.product('IV', repeat=n)]
    lines += [(w, False) for w in ('X', 'VX', 'IIX', 'XVI', 'MI', 'LXC')]
    circles = [(w, True) for n in range(1, 11) for w in map(''.join, itertools.product('IV', repeat=n))
               if w == min(w[i:] + w[:i] for i in range(n))]
    with Pool() as pool:
        results = pool.map(job, lines + circles, chunksize=1)
    assert all(r[3] >= 8 and r[5] for r in results)
    for circle, name in ((False, 'line'), (True, 'circle')):
        r = [x for x in results if x[1] == circle]
        yes = [x for x in r if x[4]]
        print('%s: %d starts, %d with the polynomial of degree 17, orders %s, spare terms at least %d'
              % (name, len(r), len(yes), sorted({x[2] for x in yes}), min(x[3] for x in yes)))
        if circle:
            print('  the other %d have orders %s' % (len(r) - len(yes), sorted({x[2] for x in r if not x[4]})))
    for w in ('IIIIIIIII', 'VVVVVVVVV', 'IIIIIIIIII', 'IIIIIIIIIV', 'IVVVVVVVVV', 'VVVVVVVVVV'):
        assert next(x for x in results if x[:2] == (w, True))[4], w
    print('  the six circles not covered by prove_circles.py all have it')
    for w in ('I', 'II', 'V', 'X', 'IIX'):
        print('spelling 4 = IIII, start %s: length %d after 900 steps, growth per 60 steps at the end %s' % ((w,) + linear(w)))
    for w in ('I', 'II', 'V', 'X', 'IIX'):
        print('letter first, 4 = IV, start %s: length %d after 900 steps, growth per 60 steps at the end %s' % ((w,) + linear(w, True)))
    c = ordinary_cuts(61)
    print('ordinary cuts in term 61 from I: %d places, all clash after at most %d steps' % (len(c), max(c)))
    assert max(c) < 60