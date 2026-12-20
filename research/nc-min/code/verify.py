"""Universal NC-Min settling bounds. Python 3.10+, no external packages."""
from collections import defaultdict
from itertools import groupby, product

ALPHABET = range(7)  # 0..3 and three placeholders for other symbols
ZERO, OMIT = 0, 3    # 3 is neutral only AFTER the first step


def step(word, omit=False):
    runs = [(v, len(list(g))) for v, g in groupby(word)]
    edge = len(word)+1 if omit else 0
    lengths = [edge] + [k for v, k in runs] + [edge]
    return tuple(x for i, (v, k) in enumerate(runs)
                 for x in (min(lengths[i:i+3]), v))


def reduce_dfa(rows, final):
    """Merge states with identical futures. Missing transitions reject."""
    cls = [int(i in final) for i in range(len(rows))]
    while True:
        ids = {}
        nxt = []
        for i, row in enumerate(rows):
            key = cls[i], tuple(sorted((a, cls[j]) for a, j in row.items()))
            nxt.append(ids.setdefault(key, len(ids)))
        if cls == nxt:
            break
        cls = nxt
    out = [{} for _ in ids]
    for i, row in enumerate(rows):
        out[cls[i]] = {a: cls[j] for a, j in row.items()}
    assert cls[0] == 0
    return out, {cls[i] for i in final}


def first(edge, positive):
    """Overapproximation of first outputs. Read count and value alternately."""
    start = (None, 'start')
    states, ids = [start], {start: 0}
    rows, final = [], set()

    def index(s):
        if s not in ids:
            ids[s] = len(states)
            states.append(s)
        return ids[s]

    for state in states:
        row = {}
        if len(state) == 2:
            last, mode = state
            if last is not None and (edge == OMIT or mode in ('first', 'end')):
                final.add(len(rows))
            if mode != 'end':
                for c in ALPHABET:
                    if edge == ZERO:
                        if last is None and c != 0:
                            continue
                        move = 'first' if last is None else ('end' if c == 0 else 'more')
                    else:
                        if c == 0 or (mode == 'first_one' and c != 1):
                            continue
                        move = 'first_one' if last is None and c == 1 else 'more'
                    row[c] = index((last, move, 'pending'))
        else:
            last, move, _ = state
            for v in ALPHABET:
                if v != last and (not positive or v != 0):
                    row[v] = index((v, move))
        rows.append(row)
    return reduce_dfa(rows, final)


def image(dfa, edge):
    """Read a maximal run ahead, emitting one (count, value) per run."""
    rows, final = dfa

    def runs(q, previous):
        for v in rows[q]:
            if v == previous:
                continue
            j = q
            for length in (1, 2, 3):
                if v not in rows[j]:
                    break
                j = rows[j][v]
                yield j, v, length
            else:
                assert v not in rows[j], "four equal symbols on a path"

    start = frozenset((q, edge, v, k) for q, v, k in runs(0, None))
    # Read all possible input paths for a common output prefix together.
    states, ids = [start], {start: 0}
    out, accept = [], set()
    for subset in states:
        destinations = defaultdict(set)
        if None in subset:
            accept.add(len(out))
        for item in subset:
            if item is None:
                continue
            q, p, v, k = item
            if q in final:
                destinations[min(p, k, edge), v].add(None)
            for j, w, length in runs(q, v):
                destinations[min(p, k, length), v].add((j, k, w, length))
        row = {}
        for pair, dest in destinations.items():
            group = frozenset(dest)
            if group not in ids:
                ids[group] = len(states)
                states.append(group)
            row[pair] = ids[group]
        out.append(row)
    out, accept = reduce_dfa(out, accept)
    # Split pair-labelled edges, sharing their first symbol when possible.
    split = [{} for _ in out]
    for i, row in enumerate(out):
        for (a, b), j in row.items():
            if a not in split[i]:
                split[i][a] = len(split)
                split.append({})
            split[split[i][a]][b] = j
    return reduce_dfa(split, accept)


def check_fixed(dfa, edge):
    """Prove equality of input and output along every accepting path."""
    rows, final = dfa
    reverse = defaultdict(set)
    for i, row in enumerate(rows):
        for j in row.values():
            reverse[j].add(i)
    live = set(final)
    todo = list(live)
    for i in todo:
        for j in reverse[i] - live:
            live.add(j)
            todo.append(j)
    assert 0 in live

    def cancel(left, right):
        n = min(len(left), len(right))
        assert left[:n] == right[:n]
        return left[n:], right[n:]

    # The previous run is pending until the current run is complete.
    start = (0, edge, None, 0, None, 0)
    todo, delays = [start], {start: ((), ())}
    for state in todo:
        q, b, h, p, v, k = state
        x, y = delays[state]
        if q in final:
            assert v is not None
            tail = (min(b, p, k), h) if h is not None else ()
            tail += (min(p if h is not None else edge, k, edge), v)
            assert x == y + tail
        for a, j in rows[q].items():
            if j not in live:
                continue
            emitted = ()
            if v is None:
                z = (j, edge, None, 0, a, 1)
            elif a == v:
                assert k < 3
                z = (j, b, h, p, v, k+1)
            else:
                if h is not None:
                    emitted = (min(b, p, k), h)
                z = (j, p if h is not None else edge, v, k, a, 1)
            delay = cancel(x+(a,), y+emitted)
            if z in delays:
                assert delays[z] == delay
            else:
                delays[z] = delay
                todo.append(z)
    return len(delays)


def settling_time(seed, omit):
    w = seed
    for t in range(7):
        z = step(w, omit)
        if z == w:
            return t
        w = z
    raise AssertionError(seed)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions to run the proof")
    for edge, positive, bound, witness in [
        (ZERO, False, 6, '2211001'), (ZERO, True, 5, '12'), (OMIT, False, 4, '1')
    ]:
        dfa = first(edge, positive)
        sizes = [len(dfa[0])]
        for t in range(1, bound):
            dfa = image(dfa, edge)
            sizes.append(len(dfa[0]))
        count = check_fixed(dfa, edge)
        assert settling_time(tuple(map(int, witness)), edge == OMIT) == bound
        print('omit' if edge else 'zero', 'positive' if positive else 'all',
              'DFA sizes', sizes, 'comparison states', count, 'sharp bound', bound, 'seed', witness)
    # Independent direct checks, including symbols greater than 3.
    for n in range(1, 7):
        for w in product([0, 1, 2, 3, 8], repeat=n):
            assert settling_time(w, False) <= (6 if 0 in w else 5)
            assert settling_time(w, True) <= 4
    print('Direct cross-check passed on 19,530 seeds per convention.')
