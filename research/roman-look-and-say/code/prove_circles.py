"""The same proof for circles: every circular start of up to 10 letters I and V. Standard library only, a few seconds.
The argument letter-first selects the other rule, as in prove_line.py."""
import itertools

from engine import (H, POLY, SENT, FSENT, add, check_all, close, fill, guess, inst, last_failure, multiply, out,
                    plain, prepare, say, schema, solve, unknown)


def turned(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def blocks(w):
    k = next(k for k in range(len(w)) if w[k] == 'I' and w[k - 1] == 'V')
    r = [len(list(g)) for _, g in itertools.groupby(w[k:] + w[:k])]
    return list(zip(r[::2], r[1::2]))


def guess_signals(row):
    s = '0' * H
    for _ in range(3 * H):
        old, heard = s, []
        for a, b in reversed(row):
            heard.append(s)
            s = out(a, b, s[:H - 1])
        if s == old:
            return [guess(v) for v in reversed(heard)]
    raise AssertionError('signals do not settle')


starts = [w for n in range(1, 11) for w in map(''.join, itertools.product('IV', repeat=n)) if w == turned(w)]
loops, other, growing = [], [], {}
for w in starts:
    s, seen = w, set()
    for _ in range(20):
        s = say(s, circle=True)
        if turned(s) in seen:
            loops.append(w)
            break
        seen.add(turned(s))
    else:
        if set(s) != set('IV'):
            other.append(w)                    # another letter appears, and the blocks I^a V^b do not describe it
            continue
        row = blocks(s)
        growing[w] = s, [(a, b, sig) for (a, b), sig in zip(row, guess_signals(row))]
where = {w: [add(x) for x in xs] for w, (_, xs) in growing.items()}
close()
prepare()
for _, xs in growing.values():
    for x in xs:
        unknown('C', x)
fill()
checks = check_all()
for w, (_, xs) in growing.items():             # what each block sends is what its left neighbour was assumed to hear
    for i, r in enumerate(where[w]):
        o = ('P', SENT[r[1]]) if r[0] == 'P' else FSENT[r[1]]
        assert (o[1] if o[0] == 'P' else inst(o[1:], r[2])) == xs[i - 1][2], w
print('closed list: %d states and %d families; all %d exact checks passed' % (len(plain), len(schema), checks))
bound, n_terms, series = solve()
orders = {}
for w, (s, xs) in growing.items():
    L = [sum(v) for v in zip(*(series['C', x] for x in xs))]
    for n in range(40):
        assert L[n] == len(s)
        s = say(s, circle=True)
    for q in (POLY, multiply(POLY, [-1, 1]), multiply(POLY, [-1, 0, 1])):
        last = last_failure(q, L, bound)
        if last is not None and last < 200:
            orders[len(q) - 1] = orders.get(len(q) - 1, 0) + 1
            break
    else:
        raise AssertionError(w)
print('degree bound %d' % bound)
print('circular starts of 1 to 10 letters I and V, turned copies counted once:', len(starts))
assert sum(orders.values()) == len(growing)
print('PROVED: %d grow by the root of the polynomial of degree %d (%s)' % (len(growing), len(POLY) - 1, ', '.join(
    'recurrence of order %d: %d' % v for v in sorted(orders.items()))))
print('PROVED: %d fall into a loop and never grow' % len(loops))
print('not covered, because another letter is present after 20 steps: %d (%s)' % (len(other), ', '.join(other)))
assert len(growing) + len(loops) + len(other) == len(starts)