"""Integer certificates for look-and-say with triples shortened to one digit.
Run with Python 3. No dependencies. No long sequence is sampled.

An existing run with digit d, length u and right neighbour length v
becomes length 1 + [u=d] + [v=d]. Its last digit always survives;
it keeps an extra leading digit if u=d, and gains one from the right
if v=d. The missing right neighbour contributes zero. A mismatched
count (u=3-d) on the first run creates a new singleton at the left.
"""
from itertools import product


def check(condition):
    if not condition:
        raise ArithmeticError("Certificate failed")


def length(d, u, v):
    return 1 + (u == d) + (v == d)


def edge_graph():
    # Retain first digit and up to four run lengths. At four, permit
    # either input from the unknown fifth run, covering every case.
    states = [(1, 1)]
    edges = []
    for state in states:
        d, *runs = state
        growth = int(runs[0] == 3-d)
        for bit in range(2 if len(runs) == 4 else 1):
            new = [3-d, 1] if growth else [d]
            for i, u in enumerate(runs):
                digit = d if i % 2 == 0 else 3-d
                v = runs[i+1] if i+1 < len(runs) else bit*digit
                new.append(length(digit, u, v))
            target = tuple(new[:5])
            if target not in states:
                states.append(target)
            edges.append((state, target, growth))
    check(len(states) == 53)
    return states, edges


def edge_bound(a, b):
    states, edges = edge_graph()
    potential = dict.fromkeys(states, 0)
    for _ in states:
        for s, t, g in edges:
            potential[s] = min(potential[s], a*g-b+potential[t])
    for s, t, g in edges:
        check(a*g-b >= potential[s]-potential[t])
    # Sum along any path. The right side telescopes.
    return potential[states[0]] - max(potential.values())


check(edge_bound(5, 2) >= -6)   # 5(R_n-1) - 2n >= -6
check(edge_bound(-2, -1) >= -3) # n - 2(R_n-1) >= -3
print("Verified edge bounds on 53 states.")

# Each row below encodes two 3x3 matrices, one per starting digit.
# The two potentials S,T cancel respectively in space and time.
def bulk_bound(a, b, S, T):
    for d, u, v, w in product((1, 2), range(1, 4), range(1, 4), range(1, 4)):
        p = length(d, u, v)
        q = length(3-d, v, w)
        i = 3*(u-1)+v-1
        j = 3*(v-1)+w-1
        k = 3*(p-1)+q-1
        check(a*u-b >= S[d-1][i]-S[2-d][j]+T[d-1][i]-T[d-1][k])
    # Sum over consecutive triples in all rows up to time N. Each row
    # has only O(1) unmatched endpoints, since at most one run is added.
    # The final row has O(N) terms. Total error is therefore O(N),
    # whereas sum R_n is Theta(N^2) by the edge bounds above.


bulk_bound(5, 9, [[0,-1,-1,-2,0,0,0,2,2],[-3,-3,-3,2,0,2,3,2,3]],
           [[-4,-3,-1,0,0,0,3,3,0],[-4,-2,-3,-1,1,0,0,2,0]])
bulk_bound(-7, -13, [[0,0,0,3,1,1,0,0,0],[4,2,4,-2,0,-1,-2,-4,-2]],
           [[4,6,4,0,2,0,-4,-4,-6],[6,6,6,1,0,0,0,-2,0]])
print("Verified 108 inequalities. Accumulated digits / accumulated runs")
print("has liminf >= 9/5 and limsup <= 13/7.")
