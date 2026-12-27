#!/usr/bin/env python3
"""SIX_WINDOWS.md, section 5: the whole statement at once, with a solver. Needs: python3 -m pip install python-sat  [Finite]

X and Y are the two chains. X[t, i], Y[t, i] is the symbol at the place i from the centre of the window at stage t, and
e[t, i] the kind of the group there (0: it starts at a count, 1: at a digit). Y[t, i] = X[t, i + d_t]. A length is
2 + e[t, i + 1] - e[t, i], and it is the symbol of the stage before at i - e[t - 1, i]. Can the two lengths in the middle of
stage 0 differ, if R places on each side are quiet at all stages?
A drop at t is one from stage t to t + 1. A pattern lists all drops, one of size two twice.
"""
from itertools import combinations_with_replacement
from multiprocessing import Pool

from pysat.solvers import Cadical153


def possible(drops, R, first, last, differ=True):
    count, clauses = 0, []

    def new(k=1):
        nonlocal count
        count += k
        return count - k + 1

    def one_of_three():
        v = new(3)
        clauses.extend([[v, v + 1, v + 2], [-v, -v - 1], [-v, -v - 2], [-v - 1, -v - 2]])
        return v

    def symbols():
        W = {(t, i): one_of_three() for t in range(first, last + 1) for i in range(-R, R + 1)}
        clauses.extend([-W[t, i] - c, -W[t, i - 1] - c] for t, i in W if i > -R for c in range(3))
        return W

    X, Y = symbols(), symbols()
    for t in range(first, last):                         # nothing is assumed about d at the last stage
        d = sum(x >= t for x in drops if x < 0) - sum(x < t for x in drops if x >= 0)
        for i in range(-R, R + 1):
            if -R <= i + d <= R:
                for c in range(3):
                    clauses.extend([[-Y[t, i] - c, X[t, i + d] + c], [Y[t, i] + c, -X[t, i + d] - c]])
    middle = []
    for W in (X, Y):
        e = {(t, i): new() for t in range(first, last + 1) for i in range(-R, R + 2)}
        for t in range(first + 1, last + 1):
            for i in range(-R + 1, R + 1):
                a, b = e[t, i], e[t, i + 1]
                for kind in (0, 1):
                    v, other = W[t - 1, i - kind], -e[t - 1, i] if kind else e[t - 1, i]
                    clauses.extend([other, *c] for c in ([-v, a], [-v, -b], [-v - 2, -a], [-v - 2, b], [-v - 1, -a, b], [-v - 1, a, -b]))
        L, a, b = one_of_three(), e[0, 0], e[0, 1]
        clauses.extend([[-L, a], [-L, -b], [L, -a, b], [-L - 2, -a], [-L - 2, b], [L + 2, a, -b]])
        middle.append(L)
    if differ:
        clauses.extend([-middle[0] - c, -middle[1] - c] for c in range(3))
    with Cadical153(bootstrap_with=clauses) as solver:
        return solver.solve()


def job(task):
    return possible(*task)


if __name__ == "__main__":
    two = [p for k in range(3) for p in combinations_with_replacement(range(-8, 5), k)]
    three = list(combinations_with_replacement(range(-8, 5), 3))
    with Pool() as pool:
        def left(patterns, *how):
            return [p for p, s in zip(patterns, pool.map(job, [(p, *how) for p in patterns], chunksize=1)) if s]

        print("Up to two drops, stages -8 to 6:", len(two), "patterns")
        print("   strips exist for", len(left(two, 20, -8, 6, False)))
        for R in (6, 7, 8, 20):
            print(f"   {R} places on each side: the lengths can differ for", len(left(two, R, -8, 6)))
        print("Three drops, stages -8 to 6:", len(three), "patterns")
        for R in (20, 60):
            some = left(three, R, -8, 6)
            print(f"   {R} places on each side: the lengths can differ for {len(some)}:", *some)
        print("   of these, with stages -14 to 12 and no more drops:", *left(some, 60, -14, 12))
