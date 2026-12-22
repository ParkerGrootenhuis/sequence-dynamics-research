"""The five rules and a plain simulator.

A word is a tuple of positive integers (0 can appear as a count). Split it into maximal runs
v^k. For each run let p and l be the lengths of the previous and next runs. Replace every run,
simultaneously, by the pair (f(p, k, l), v).

Boundary: by default a missing neighbour has length 0, as in NC Min and NC Median.
With pad=False an end run sees only the neighbour it has.
"""

def runs(a):
    r = []
    for x in a:
        if r and r[-1][0] == x:
            r[-1][1] += 1
        else:
            r.append([x, 1])
    return r

def nc_range(p, k, l):
    xs = [x for x in (p, k, l) if x is not None]
    return max(xs) - min(xs)

def blind_sum(p, k, l):
    return (p or 0) + (l or 0)

def blind_max(p, k, l):
    return max(p or 0, l or 0)

def consensus(p, k, l):
    """Adopt the neighbours' length when they agree, otherwise keep your own."""
    return p if (p is not None and p == l) else k

def rebellion(p, k, l):
    """Strictly largest of the three: take the smaller neighbour length.
    Strictly smallest: take the larger neighbour length. Otherwise keep your own."""
    nb = [x for x in (p, l) if x is not None]
    if not nb:
        return k
    if k > max(nb):
        return min(nb)
    if k < min(nb):
        return max(nb)
    return k

RULES = {'range': nc_range, 'blind_sum': blind_sum, 'blind_max': blind_max,
         'consensus': consensus, 'rebellion': rebellion}

def step(f, a, pad=True):
    r = runs(a)
    out = []
    for i, (v, k) in enumerate(r):
        p = r[i - 1][1] if i else (0 if pad else None)
        l = r[i + 1][1] if i + 1 < len(r) else (0 if pad else None)
        out += [f(p, k, l), v]
    return tuple(out)

def lengths(name, gens, pad=True, cap=3_000_000):
    f = RULES[name]
    a = (1,)
    L = [1]
    for _ in range(gens):
        a = step(f, a, pad)
        L.append(len(a))
        if len(a) > cap:
            break
    return L

if __name__ == '__main__':
    import sys
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for pad in (True, False):
        print('missing neighbours = 0' if pad else 'end runs see only their one neighbour')
        for nm in RULES:
            L = lengths(nm, gens, pad)
            n = len(L) - 1
            k = min(20, n // 3)
            print(f'  {nm:10s} generation {n}: length {L[-1]}, growth over the last {k} generations {(L[-1] / L[-1 - k]) ** (1 / k):.5f}')
