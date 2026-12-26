"""EVERY_SLIP_FACTS.md: four steps are not enough, for any slip.  [Finite]     python3 four_steps.py

Four circles of four runs, one for each remainder of S by 4. Each makes no new run in four steps and one in the fifth.
As long as no run is made, only S mod 4 matters, so the first lines are a proof for every S. As a test, the digits are also
written out and grouped again, for S = 1 to 400.
"""
from itertools import groupby

CIRCLES = {0: ("1232", "2133"), 1: ("2123", "2221"), 2: ("3212", "1222"), 3: ("3212", "3123")}


def step(circle, slip):
    """One step, with the text written out: the length of run i + slip, then the digit of run i; equal neighbours join, also round the end."""
    n = len(circle)
    text = [x for i in range(n) for x in (circle[(i + slip) % n][1], circle[i][0])]
    cut = next(i for i in range(len(text)) if text[i] != text[i - 1])
    return [(d, len(list(g))) for d, g in groupby(text[cut:] + text[:cut])]


def same(a, b):
    """Equal as circles."""
    return len(a) == len(b) and any(a[i:] + a[:i] == b for i in range(len(a)))


def show(circle):
    return " ".join(f"{d}^{k}" for d, k in circle)


def lengths_after(digits, lengths, slip):
    """The rule for runs, if no run is made; None if one is made."""
    n, new = len(digits), []
    for i in range(n):
        near, far = lengths[(i + slip) % n], lengths[(i + slip + 1) % n]
        if far not in (digits[i], digits[(i + 1) % n]):
            return None
        new.append(1 + (near == digits[i]) + (far == digits[i]))
    return new


for r, (digits, lengths) in CIRCLES.items():
    v, k = [int(x) for x in digits], [int(x) for x in lengths]
    line = [k]
    while (nxt := lengths_after(v, line[-1], r)) is not None:
        line.append(nxt)
        assert len(line) < 9
    assert len(line) == 5 and line[0] != line[1]
    print(f"S = {r} mod 4: digits {digits}, lengths", " -> ".join("".join(map(str, x)) for x in line), "-> a new run")

for slip in range(1, 401):
    circle = [(int(a), int(b)) for a, b in zip(*CIRCLES[slip % 4])]
    sizes, start = [], circle
    for _ in range(5):
        after = step(circle, slip)
        assert not same(circle, after)
        circle = after
        sizes.append(len(circle))
    assert sizes[:4] == [4] * 4 and sizes[4] > 4, (slip, sizes)
print("written out for S = 1 to 400: 4 runs for four steps, more after the fifth")