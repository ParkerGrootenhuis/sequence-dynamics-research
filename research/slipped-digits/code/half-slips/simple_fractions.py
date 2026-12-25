"""Do the word lengths at simple fractions follow a short recurrence? Works modulo a prime, about 30 seconds.
A recurrence of order n shows itself once more than 2n lengths are known, so "none" only means: none of small order."""
from fractions import Fraction
import numpy as np
from rule import step

P = 2 ** 31 - 1


def order(s):
    """length of the shortest linear recurrence modulo P (Berlekamp-Massey)"""
    C, B, L, m, b = [1], [1], 0, 1, 1
    for n in range(len(s)):
        d = sum(C[i] * s[n - i] for i in range(min(L, len(C) - 1) + 1)) % P
        if d == 0:
            m += 1
            continue
        T, f = C[:], d * pow(b, -1, P) % P
        C += [0] * (len(B) + m - len(C))
        for i, x in enumerate(B):
            C[i + m] = (C[i + m] - f * x) % P
        if 2 * L <= n:
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            m += 1
    return L


for a in ("-1/2", "1/2", "1/3", "2/3", "1/4", "3/4"):
    out = []
    for start in ([1], [1, 2, 3]):
        w, L = np.array(start), []
        while len(w) < 1.5e7:
            L.append(len(w))
            w = step(w, a)
        tail = L[8:]                                 # leave out the beginning
        n = order(tail)
        out.append(f"order {n}" if 2 * n < len(tail) - 4 else f"none of order below {len(tail) // 2 - 2}")
    print(f"alpha {a:>4}: from 1 {out[0]}; from 123 {out[1]}")