"""Deterministic search for permanent cuts and the reachable NC Median grammar."""
from functools import cache
from itertools import groupby

WIDTH = 36


def runs(word):
    return [(a, len(list(g))) for a, g in groupby(word)]


def emit(r, left=0, right=0):
    lengths = [left]+[k for a,k in r]+[right]
    return ''.join(str(sorted(lengths[i:i+3])[1])+a for i,(a,k) in enumerate(r))


@cache
def advance(guard):
    if guard is None:
        return None
    left, right = guard
    if not left or not right or left[-1] == right[0]:
        return None
    a, b = runs(left), runs(right)
    l = emit(a, 0, b[0][1])[4:][-WIDTH:]
    r = emit(b, a[-1][1], 0)[:-4][:WIDTH]
    return (l,r) if l and r else None


certified = {None: False}


def safe(guard):
    seen = set()
    while guard not in seen and guard not in certified:
        seen.add(guard)
        guard = advance(guard)
    answer = guard in seen or certified[guard]
    for x in seen:
        certified[x] = answer
    return answer


def children(state):
    word, left, right = state
    p = runs(left[0])[-1][1] if left else 0
    q = runs(right[1])[0][1] if right else 0
    output = emit(runs(word), p, q)
    left, right = advance(left), advance(right)
    start = 0
    for i in range(WIDTH, len(output)-WIDTH+1):
        if output[i-1] == output[i]:
            continue
        g = output[i-WIDTH:i], output[i:i+WIDTH]
        if safe(g):
            yield output[start:i], left, g
            start, left = i, g
    yield output[start:], left, right


def graph(seed='1'):
    states = [(seed,None,None)]
    ids = {states[0]: 0}
    edges = []
    for s in states:
        row = []
        for t in children(s):
            if t not in ids:
                ids[t] = len(states)
                states.append(t)
            row.append(ids[t])
        edges.append(row)
    return states, edges
