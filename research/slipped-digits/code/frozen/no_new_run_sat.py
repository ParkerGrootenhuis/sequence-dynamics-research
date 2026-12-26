"""EVERY_SLIP_FACTS.md, part 2, with a solver. Needs: python3 -m pip install python-sat  [Finite]

Suppose a row makes no new run in steps 0 to 6, and no place to the left of place 0 changes its length in step 0, but place 0 does.
rows(S): impossible for slip S, on a finite part of the row.     grid(): impossible for every slip S >= 12 at once.
periods(): no part of the proof. Tests part 1 in another way, for grids that repeat along x with period 2 to 14.
"""
from itertools import product
from pysat.solvers import Cadical153
D = (1, 2, 3)


class Row:
    """Cells with a digit and a length at each time, joined by the step rule without new runs."""

    def __init__(self, cells, times):
        self.n, self.clauses, self.times = 0, [], times
        self.digit = {c: self.one() for c in cells}
        self.length = {(c, t): self.one() for c in cells for t in range(times + 1)}

    def one(self):
        a = [self.n + j for j in D]
        self.n += 3
        self.clauses.append(a)
        self.clauses += [[-a[i], -a[j]] for i in range(3) for j in range(i)]
        return dict(zip(D, a))

    def neighbours(self, c, right):
        self.clauses += [[-self.digit[c][d], -self.digit[right][d]] for d in D]

    def sees(self, c, right, near, far):
        v, w = self.digit[c], self.digit[right]
        for t in range(self.times):
            a, b, new = self.length[near, t], self.length[far, t], self.length[c, t + 1]
            for p, q, d in product(D, repeat=3):
                self.clauses.append([-a[p], -b[q], -v[d], new[1 + (p == d) + (q == d)]])
                if len({p, q, d}) == 3 or p == q != d:          # q is not d; e is the third digit or not
                    for e in D:
                        if e not in (d, q):
                            self.clauses.append([-b[q], -v[d], -w[e]])

    def same(self, c, t):
        self.clauses += [[-self.length[c, t][d], self.length[c, t + 1][d]] for d in D]

    def changes(self, c, t):
        self.clauses += [[-self.length[c, t][d], -self.length[c, t + 1][d]] for d in D]

    def possible(self):
        return Cadical153(bootstrap_with=self.clauses).solve()


def rows(S, T, before=0):
    """Steps 0 to T - 1; the leftmost change is between times "before" and "before" + 1."""
    left, right = (T + 3) * (S + 1) + 6, 6 * (S + 1) + 6
    r = Row(range(-left, right + 1), T)
    for i in range(-left, right):
        r.neighbours(i, i + 1)
        if i + S + 1 <= right:
            r.sees(i, i + 1, i + S, i + S + 1)
    for t in range(T - before):
        for i in range(-left, -t * (S + 1)):    # t steps later nothing changes strictly left of place -t(S + 1)
            r.same(i, before + t)
    r.changes(0, before)
    return r.possible()


def grid(T, m=6):
    r = Row(list(product(range(-m, m + 1), repeat=2)), T)      # cell (y, x) is place x - yS
    for y, x in product(range(-m, m + 1), repeat=2):
        if x < m:
            r.neighbours((y, x), (y, x + 1))
            if y > -m:
                r.sees((y, x), (y, x + 1), (y - 1, x), (y - 1, x + 1))
        for t in range(T):
            # x - yS < -t(S + 1): for t = y this is x < -y; for t < y it holds for x <= m if S >= 2m
            if t < y or (t == y and x < -y):
                r.same((y, x), t)
    r.changes((0, 0), 0)
    return r.possible()


def periods(p, T, w, up=2, down=2):
    r = Row([(y, x) for y in range(-up, down + 1) for x in range(p)], T)
    for y, x in product(range(-up, down + 1), range(p)):
        r.neighbours((y, x), (y, (x + 1) % p))
        if y > -up:
            r.sees((y, x), (y, (x + 1) % p), (y - 1, x), (y - 1, (x + 1) % p))
    r.changes((0, 0), w)
    return r.possible()


if __name__ == "__main__":
    word = {True: "possible", False: "IMPOSSIBLE"}
    for S in range(1, 21):
        print(f"S={S}: a leftmost change, no new run in 4 steps: {word[rows(S, 4)]}, in 5: {word[rows(S, 5)]}, in 7: {word[rows(S, 7)]}; between times 2 and 3, in 5 steps: {word[rows(S, 5, 2)]}", flush=True)
    print(f"every S >= 12: a leftmost change, no new run in 6 steps: not decided ({word[grid(6)]} in the grid), in 7: {word[grid(7)]}")
    print("periods with a change at time 1:", [p for p in range(2, 15) if periods(p, 5, 1)], " at time 2:", [p for p in range(2, 15) if periods(p, 5, 2)])