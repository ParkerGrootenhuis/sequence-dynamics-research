"""NO_ENDLESS_WAIT.md: second program for the search by cuts, for small slips.  [Finite]     python3 cuts_second.py 7 8 9

It tries every way to cut the text into the groups 1 to S, with digits 1, 2, 3 written out for both phases, and follows each to the
end. Then it writes both texts out, groups equal symbols, and compares with the lengths and digits that were found on the way.
"""
import sys
from itertools import groupby


if not __debug__:
    sys.exit("run without -O: the checks are assertions")


def cuts(slip, start=0, done=()):
    """All lengths of the groups 1 to slip: the first is 1, and a 3 starts at an even slot (a count)."""
    if len(done) == slip:
        yield done
        return
    for length in (1, 2, 3) if done else (1,):
        if length < 3 or start % 2 == 0:
            yield from cuts(slip, start + length, done + (length,))


def follow(slip, first, lengths):
    """Returns the place i of the count c_i at which this case fails, or None at a crossing."""
    a, b = [d for d in (1, 2, 3) if d != first]
    digit = [{0: first, 1: b}, {0: first, 1: a}]           # digit[x][p]: place p in phase x
    count = [{1: a}, {1: b}]                               # count[x][i] = length at place slip + i in phase x
    group, slot = [2, 2], [1, 1]                           # next group of each text, and the slot where it starts
    seen = [[1], [1]]                                      # lengths of the groups read so far
    while True:
        moved = False
        for x in (0, 1):
            g = group[x]
            size = lengths[g - 1] if g <= slip else count[1 - x].get(g - slip)
            if size is None:
                continue
            begin, end = slot[x], slot[x] + size - 1
            if size == 3 and begin % 2:
                literal(slip, first, digit, count, seen)
                return g - slip
            i = begin // 2 + 1                             # slot 2i - 2 holds c_i, slot 2i - 1 holds v_i
            if i not in digit[x]:
                continue
            if begin % 2 == 0 and size == 1:
                symbol = ({1, 2, 3} - {digit[x][i - 1], digit[x][i]}).pop()
            else:
                symbol = digit[x][i]
            for s in range(begin, end + 1):
                if s % 2 == 0:
                    count[x][s // 2 + 1] = symbol
            digit[1 - x][g] = symbol
            seen[x].append(size)
            group[x], slot[x], moved = g + 1, end + 1, True
        if not moved:
            return None


def literal(slip, first, digit, count, seen):
    for x in (0, 1):
        text, i = [], 1
        while i in count[x] and i in digit[x]:
            text += [count[x][i], digit[x][i]]
            i += 1
        assert text[0] != first
        groups = [(d, len(list(g))) for d, g in groupby(text)]
        for p, (d, size) in enumerate(groups[:-1], 1):     # the last group may go on
            if p <= len(seen[x]):
                assert size == seen[x][p - 1] and d == digit[1 - x][p], (slip, first, x, p)


if __name__ == "__main__":
    for s in map(int, sys.argv[1:]):
        for v in (1, 2, 3):
            ends = [follow(s, v, c) for c in cuts(s)]
            word = "not decided" if None in ends else "no endless wait"
            print(f"S={s} v_0={v}: {word}; {len(ends)} ways to cut, {ends.count(None)} crossings", flush=True)