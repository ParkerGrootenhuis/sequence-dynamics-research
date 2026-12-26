"""WAIT_STRUCTURE.md: second program for digit 1, and every step of the proof for digit 3, on real cases.  [Finite]

    python3 two_insertions_second.py

By Claude. All ways to cut the groups 1 to S are followed, with at most two lone counts. For digit 1 the texts are written out and
grouped, and the first eight counts that pass the test are counted. For digit 3 each claim of the proof is an assertion.
"""
import sys
from itertools import groupby

if not __debug__:
    sys.exit("run without -O: the checks are assertions")


def legal(lengths, parity):
    """No 3 starts at a digit; parity 0 = the first group starts at a count."""
    for size in lengths:
        if size == 3 and parity:
            return False
        parity ^= size & 1
    return True


def prefixes(slip, first):
    """Phase A: (digits v_0.., counts c_1.., places of the lone counts, slot where group slip + 1 starts)."""
    low, high = [d for d in (1, 2, 3) if d != first]
    mirror = {first: first, low: high, high: low}
    found = []

    def go(digits, counts, groups, slot, lone):
        starts = [p for p in (0, 1) if legal(counts, p) and legal([mirror[x] for x in counts], p)]
        if groups == slip:
            if slot % 2 in starts:
                found.append((digits, counts, lone, slot))
            return
        if not starts:
            return
        i = slot // 2
        for size in (1, 2, 3) if slot % 2 == 0 else (1, 2):
            alone = slot % 2 == 0 and size == 1
            if alone and len(lone) == 2:
                continue
            symbol = 6 - digits[i] - digits[i + 1] if alone else digits[i + 1]
            new = (size + 1) // 2 if slot % 2 == 0 else size // 2
            go(digits + [mirror[symbol]], counts + [symbol] * new, groups + 1, slot + size, lone + [i + 1] * alone)

    go([first, high], [low], 1, 1, [1])
    return found, mirror


def read(digits, counts, slot, mirror, most):
    """Read up to `most` groups after group S in both texts. Returns the number of the group that fails (or None), and the new counts."""
    rows = [list(digits), [mirror[x] for x in digits]]
    lengths = [list(counts), [mirror[x] for x in counts]]
    slots, texts, known = [slot, slot], [[], []], len(counts)
    for g in range(most):
        sizes = (lengths[1][g], lengths[0][g])
        made = []
        for x in (0, 1):
            size, s = sizes[x], slots[x]
            if size == 3 and s % 2:
                return g + 1, None
            i = s // 2
            alone = s % 2 == 0 and size == 1
            symbol = 6 - rows[x][i] - rows[x][i + 1] if alone else rows[x][i + 1]
            for k in range(s, s + size):
                texts[x].append(symbol if k % 2 == 0 else rows[x][k // 2 + 1])
                if k % 2 == 0:
                    lengths[x].append(symbol)
            made.append(symbol)
            slots[x] += size
        rows[1].append(made[0])
        rows[0].append(made[1])
    for x in (0, 1):
        assert [len(list(q)) for _, q in groupby(texts[x])] == lengths[1 - x][:most]
    return None, [lengths[x][known:] for x in (0, 1)]


def digit_one(slip):
    alive = {2: set(), 3: set()}
    found, mirror = prefixes(slip, 1)
    for digits, counts, lone, slot in found:
        assert len(lone) == 2 and lone[1] in (2, 3) and slot == 2 * len(counts) and len(counts) == slip - 2
        fails, new = read(digits, counts, slot, mirror, 8)
        if fails is None and all(legal(n, 0) or legal(n, 1) for n in new):
            alive[lone[1]].add(tuple(counts[:8]))
    return len(alive[2]), len(alive[3])


def digit_three(slip):
    cases = [0, 0]
    found, mirror = prefixes(slip, 3)
    for v, counts, lone, slot in found:
        if len(lone) != 2 or slot % 2 == 0:
            continue
        m, a, c = len(counts), lone[1], [None] + counts
        assert m == slip - 1 and a % 2 == 1 and c[a] == 3 and v[a] == 2 and set(c[1:a]) <= {1, 2}                 # step 1
        for j in range(a + 1, slip + 1):                                                                           # step 2
            assert v[j] == (3 if (j - a) % 2 else 2 if (j - a) % 4 == 0 else 1)
        parity, later = 1, 0
        for i in range(1, m + 1):
            assert not (c[i] == 3 and parity)
            if i > a and c[i] == 3:                                                                                # step 3
                later += 1
                assert (i - a) % 4 == 3 and later == 1
            parity = (parity + c[i]) % 2
        assert parity == 1                                                                                         # step 4
        if (m - a) % 2:
            assert v[m] == 3
            expected = m + 1
        else:
            assert m == a and v[m] == 2 and v[m + 1] == 3
            expected = m + 1 if c[2] == 2 else m + 2
        assert read(v, counts, slot, mirror, m + 2)[0] == expected
        cases[expected - m - 1] += 1
    return cases


if __name__ == "__main__":
    print("digit 1: S, first eight counts that pass, for a second insertion at c_2 and at c_3")
    for s in range(10, 22):
        print(s, *digit_one(s))
    print("digit 3: S, cases that fail at c_(m+1) and at c_(m+2); all steps of the proof hold")
    for s in range(4, 17):
        print(s, *digit_three(s))