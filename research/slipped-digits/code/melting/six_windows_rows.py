#!/usr/bin/env python3
"""Two tests for SIX_WINDOWS.md.        python3 six_windows_rows.py

1. Section 3 on real rows that make each other: 3^1 1^1 2^1 3^1 (1^1 2^3 1^2 3^2)... for S = 5, 9, ..., 61.
   They lack only the equal lengths at the places 1 to S, which section 3 does not use.
2. Section 5: cutting the short period out of all three rounds of two candidates. replay() is by ChatGPT (issue 151).
"""
from math import lcm


def step(v, k, S):
    """Write the text out and cut it.  Digit, length, lone count? of the runs 1, 2, ... of the next row (0 is the waiting run)."""
    text = [t for j in range(1, len(v) - S - 3) for t in ((k[S + j], 0), (v[j], 1))]
    out, i = [(v[0], 1 + (k[S] == v[0]), False)], 0
    while i < len(text):
        j = i
        while j < len(text) and text[j][0] == text[i][0]:
            j += 1
        out.append((text[i][0], j - i, not any(t[1] for t in text[i:j])))
        i = j
    return [list(z) for z in zip(*out[:-2])]


def rows(S):
    n = 15 * S + 100
    v, k = [3, 1, 2, 3] + [1, 2, 1, 3] * n, [1, 1, 1, 1] + [1, 3, 2, 2] * n
    b = step(v, k, S)
    a = step(b[0], b[1], S)
    M = len(a[0])
    assert a[0] == v[:M] and a[1][1:] == k[1:M]
    text = b, a                                         # text 0 is written by row A and makes B, text 1 the other way round
    lone = [[0] * M, [0] * M]
    for x in (0, 1):
        for i in range(1, M):
            lone[x][i] = lone[x][i - 1] + text[x][2][i]

    def quiet(x, c):
        return c >= 5 and c + 8 < M and lone[x][c + 8] == lone[x][c - 5]

    decided = active = 0
    for x in (0, 1):
        for n in range(1, M // 2):                      # run n of row x is group n of text 1 - x
            m = next(i for i in range(n, M) if i - lone[x][i] == n and not text[x][2][i])      # the group with its digit
            frozen = text[1 - x][1][n] == text[x][1][m] and not text[x][2][m + 1]
            active += not frozen
            (p, i), (q, j) = (1 - x, n), (x, m)
            for w in range(6):
                if not (quiet(p, i) and quiet(q, j)):
                    break
                assert text[p][0][i - 4:i + 9] == text[q][0][j - 4:j + 9]
                i, j, p, q = i + S - lone[p][i], j + S - lone[q][j], 1 - p, 1 - q
            else:
                decided += 1
                assert frozen
    return decided, active


def replay(v, cap, word):
    s = len(word)
    d, c, slot, paid, hist = [[v, 2], [v, 4 - v]], [[0], [0]], [0, 0], [0, 0], [None]
    for n in range(1, 3 * s + 1):
        lengths = [int(word[n - 1])] * 2 if n <= s else [c[1][n - s], c[0][n - s]]
        for a in (0, 1):
            ix = range(slot[a], slot[a] + lengths[a])
            u = [t // 2 + 1 for t in ix if t % 2]
            if len(u) > 1:
                return hist, "a 3 at a digit"
            if u:
                symbol = d[a][u[0]]
            else:
                j = slot[a] // 2 + 1
                symbol = 6 - d[a][j - 1] - d[a][j]
                paid[a] += 1
            if n > 1:
                d[1 - a].append(symbol)
            assert d[1 - a][n] == symbol != d[1 - a][n - 1]
            c[a] += [symbol for t in ix if t % 2 == 0]
            slot[a] += lengths[a]
        if sum(paid) > cap:
            return hist, "cap"
        hist.append((tuple(lengths), (slot[0] % 2, slot[1] % 2), tuple(paid), (d[0][n], d[1][n])))
    return hist, "end"


def cuts(S, cap=10):
    word = "121313131121221" + "2" * (S - 15)
    h, why = replay(3, cap, word)
    a, b = h[S + S // 2][2]
    p, R, done = lcm(a + b, 6), max(a, b) + 2, 0
    for m in range(R + 1, S - p):
        if 2 * S + m + p >= len(h):
            break
        if any(h[t + i][:3 if t == 2 * S else 4] != h[t + i + p][:3 if t == 2 * S else 4]
               for t in (0, S, 2 * S) for i in range(m - R + 1, m + 1)):
            continue
        short, same = replay(3, cap, word[:m] + word[m + p:])
        want = h[:m + 1] + h[m + p + 1:S + m + 1] + h[S + m + p + 1:2 * S + m + 1] + h[2 * S + m + p + 1:]
        assert same == why and [z and z[:3] for z in short] == [z and z[:3] for z in want]
        done += 1
    return len(h) - 1 - 3 * S, p, done


print("1. Rows that make each other: S, runs whose twelve windows are all quiet (all of them are frozen), runs that are not frozen")
for S in range(5, 62, 4):
    print("  ", S, *rows(S))
print("2. Cutting through three rounds: S, furthest place minus 3S, period, places where it was cut out (the rest is always the same)")
for S in (72, 96):
    print("  ", S, *cuts(S))
