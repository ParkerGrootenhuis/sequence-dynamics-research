"""NO_ENDLESS_WAIT.md: second program for the search, for small slips.  [Finite]     python3 endless_second.py 7 8 9 10

It tries the counts c_0, c_1, ... as pairs (one for each parity), and for every beginning it writes both texts out again from the
start, groups equal symbols, and tests all conditions. Nothing is carried over from one node to the next.
At a crossing (a run has moved S places or more) the rows need not repeat every two steps. There it looks at each text alone, and
counts the crossing as open if both texts still allow a count.
"""
import sys
from itertools import groupby, product


def rows(first, counts):
    """Both rows, as far as the counts decide them: lists of [digit, length]. Row s is grouped from the text of row 1-s."""
    row = [[[first, 1]], [[first, 1]]]
    text = [[counts[0][1], first], [counts[0][0], first]]      # text[s] makes row s, so it holds the counts of row 1-s
    for i in range(1, len(counts) + 1):
        for s in (0, 1):
            groups = [[d, len(list(g))] for d, g in groupby(text[s])]
            if text[s][0] != first:
                groups = groups[1:]                            # c_0 belongs to a run further left
            row[s] = groups
        if i == len(counts):
            return row
        digits = [row[s][i][0] if i < len(row[s]) else None for s in (0, 1)]
        for s in (0, 1):
            text[s].append(counts[i][1 - s])
        # the digit of place i may only be decided by the count that was just added
        for s in (0, 1):
            if digits[s] is None:
                groups = [d for d, g in groupby(text[s])]
                groups = groups[1:] if text[s][0] != first else groups
                digits[s] = groups[i]
        for s in (0, 1):
            text[s].append(digits[1 - s])


def allowed(slip, row, counts):
    for s in (0, 1):
        for place, (digit, length) in enumerate(row[s]):
            last = place == len(row[s]) - 1
            if length > 3:
                return False
            if place >= slip and place - slip < len(counts):   # this length has been read as a count
                want = counts[place - slip][s]
                if length > want or (length < want and not last):
                    return False
    for place in range(min(slip + 1, len(row[0]) - 1, len(row[1]) - 1)):
        if row[0][place][1] != row[1][place][1]:
            return False
    return row[0][1:2] == [] or (row[0][0][1] == row[1][0][1])


def dead(slip, row, counts):
    """Does one of the two texts, taken alone, allow no value of the next count? None of its values is taken from the other parity."""
    i = len(counts)
    for s in (0, 1):
        if i >= len(row[1 - s]):
            continue                                       # the digit after the count is not known
        after, fits = row[1 - s][i][0], False
        for count in (1, 2, 3):
            groups = [list(g) for g in row[s]]
            for symbol in (count, after):
                if groups[-1][0] == symbol:
                    groups[-1][1] += 1
                else:
                    groups.append([symbol, 1])
            ok = True
            for place, (digit, length) in enumerate(groups):
                want = counts[place - slip][s] if slip <= place < slip + i else None
                closed = place < len(groups) - 1
                ok = ok and length <= 3 and (want is None or length == want or (length < want and not closed))
            fits = fits or ok
        if not fits:
            return True
    return False


def search(slip):
    nodes, deepest, crossing, still_open = 0, 0, 0, 0
    todo = [(v, [(k, k)]) for v in (1, 2, 3) for k in (1, 2, 3)]
    while todo:
        first, counts = todo.pop()
        nodes += 1
        i = len(counts)
        deepest = max(deepest, i)
        here = rows(first, counts)
        if max(len(here[0]), len(here[1])) - 1 > slip + i - 2:
            crossing += 1
            still_open += not dead(slip, here, counts)
        for x, y in product((1, 2, 3), repeat=2):
            if i == 1 and (x >= y or first in (x, y)):         # inserted behind place 0, never the same twice
                continue
            longer = counts + [(x, y)]
            if allowed(slip, rows(first, longer), longer):
                todo.append((first, longer))
    return nodes, deepest, crossing, still_open


if __name__ == "__main__":
    for s in map(int, sys.argv[1:]):
        nodes, deepest, crossing, still_open = search(s)
        verdict = "not decided" if still_open else "no endless wait"
        print(f"S={s}: {verdict}; read up to place {deepest}, {nodes} nodes, {crossing} at the crossing, {still_open} of them open", flush=True)
