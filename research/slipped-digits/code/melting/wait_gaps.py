"""WAIT_STRUCTURE.md: the two gap rules, tested on all ways to cut the groups 1 to S.  [Finite]     python3 wait_gaps.py

A gap is a stretch of counts between two lone counts of the groups 1 to S; its delay d is the number of lone counts before it.
Digit 1 (ChatGPT): 3 does not divide d -> any 4d + 3 counts in a row meet a lone count in the groups S + i, in each of the two texts.
Digit 3 (Claude):  3 does not divide d -> any 2d + 5 counts in a row meet one in at least one of the two texts.
"""
import sys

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
    """Phase A: (digits, counts, places of the lone counts, parity of the start of group slip + 1)."""
    low, high = [d for d in (1, 2, 3) if d != first]
    mirror = {first: first, low: high, high: low}

    def go(digits, counts, groups, slot, lone):
        starts = [p for p in (0, 1) if legal(counts, p) and legal([mirror[x] for x in counts], p)]
        if groups == slip:
            if slot % 2 in starts:
                yield digits, counts, lone, slot % 2, mirror
            return
        if not starts:
            return
        i = slot // 2
        for size in (1, 2, 3) if slot % 2 == 0 else (1, 2):
            alone = slot % 2 == 0 and size == 1
            symbol = 6 - digits[i] - digits[i + 1] if alone else digits[i + 1]
            new = (size + 1) // 2 if slot % 2 == 0 else size // 2
            yield from go(digits + [mirror[symbol]], counts + [symbol] * new, groups + 1, slot + size, lone + [i + 1] * alone)

    yield from go([first, high], [low], 1, 1, [1])


def lone_in_suffix(lengths, parity):
    """For each count, read as a length: does its group consist of a lone count?"""
    out = []
    for size in lengths:
        out.append(size == 1 and parity == 0)
        parity ^= size & 1
    return out


def test(first, slips):
    blocks, longest = 0, {}
    for slip in slips:
        for v, c, lone, parity, mirror in prefixes(slip, first):
            texts = [lone_in_suffix(c, parity), lone_in_suffix([mirror[x] for x in c], parity)]
            if first == 3:
                texts = [[p or q for p, q in zip(*texts)]]
            for d, (left, right) in enumerate(zip(lone, lone[1:] + [len(c) + 1]), 1):
                for j in range(left, right):               # the facts on which both proofs rest
                    assert j + d > slip or v[j + d] == mirror[v[j]]
                    assert j == left or c[j - 1] in (v[j - 1], v[j])
                for text in texts:
                    run = 0
                    for i in range(left + 1, right):
                        run = 0 if text[i - 1] else run + 1
                        longest[d] = max(longest.get(d, 0), run)
                    size = 4 * d + 3 if first == 1 else 2 * d + 5
                    if d % 3:
                        for i in range(left + 1, right - size + 1):
                            blocks += 1
                            assert any(text[i - 1:i - 1 + size]), (slip, c, d, i)
    return blocks, longest


if __name__ == "__main__":
    for first, slips in ((1, range(4, 21)), (3, range(4, 17))):
        blocks, longest = test(first, slips)
        print(f"digit {first}, S = {slips[0]} to {slips[-1]}: {blocks} blocks, no exception; longest stretch without a lone count, by delay:",
              " ".join(f"{d}:{n}" for d, n in sorted(longest.items())))