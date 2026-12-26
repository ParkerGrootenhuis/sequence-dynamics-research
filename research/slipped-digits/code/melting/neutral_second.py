"""MELTING.md: how many neutral steps can follow each other? Second program, for small slips.  [Finite]

A frozen row is built from right to left, one run at a time. A new run is allowed if the step rule, written out as
counts and digits, gives this run back and nothing else. Places are numbered 0, 1, 2, ... from right to left.

    python3 neutral_second.py 1 2 3 4 5 6 7
"""
import itertools
import sys


def stays(digit, length, next_digit, count_before, count_after):
    """Does the step turn the run into itself? Around its digit the new row reads: count_before digit count_after next_digit."""
    text = [count_before, digit, count_after, next_digit]
    runs = [(d, len(list(group))) for d, group in itertools.groupby(text)]
    # which run holds the digit itself?
    seen = 0
    for i, (d, n) in enumerate(runs):
        if seen <= 1 < seen + n:
            own = i
        seen += n
    if runs[own] != (digit, length):
        return False
    # the count after the digit must belong to this run or to the next one, or a new run would stand between them
    return count_after in (digit, next_digit)


def longest(slip, limit=100):
    """States: (digit of the leftmost run, lengths of the leftmost slip + 1 runs)."""
    states = {(d, ls) for d in (1, 2, 3) for ls in itertools.product((1, 2, 3), repeat=slip + 1)}
    place = rounds = 0
    while rounds < limit:
        new = set()
        for next_digit, lengths in states:
            before, after = lengths[slip - 1], lengths[slip]
            for digit in {1, 2, 3} - {next_digit}:
                if place % slip == 0 and (digit != before or digit == 1):
                    continue                       # digit = the length S runs to the right, and that is 2 or 3
                if place >= 1 and (place - 1) % slip == 0 and digit + next_digit != 5:
                    continue                       # to the left of such a run: the other one of 2 and 3
                for length in (1, 2, 3):
                    if stays(digit, length, next_digit, before, after):
                        new.add((digit, (length,) + lengths[:-1]))
        if not new:
            return rounds + 1                      # the first neutral step has no condition
        if place >= 1 and (place - 1) % slip == 0:
            rounds += 1
        states = new
        place += 1
    return None


if __name__ == "__main__":
    for s in map(int, sys.argv[1:]):
        print(f"S={s}: at most {longest(s)} neutral steps in a row", flush=True)
