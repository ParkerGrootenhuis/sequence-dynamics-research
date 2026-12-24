"""Which rungs of the ladder follow from the ones below? Estimates in floating point; see ../LADDER.md.

  python3 ladder_close.py laws                   writes laws_table for ladder_links.cpp
  ./ladder_links 0 16 > links_C ; ./ladder_links 1 17 > links_V
  python3 ladder_close.py close                  reads both files
Rungs 3 to 9 are the proved ones. Rungs 10 to 13 are ASSUMED to go on as 0.45, 0.40, 0.36, 0.32. Written for this repository.
"""
import sys

import numpy as np

import slip_limit as sl

PROVED = {3: .85, 4: .86, 5: .79, 6: .69, 7: .60, 8: .58, 9: .51}
ASSUMED = {10: .45, 11: .40, 12: .36, 13: .32}


def laws(K=8):
    C, V, L = sl.steady(K)
    d = np.zeros(3**K)
    d[(sl.digit_words(K)*sl.code(K)).sum(1)] = V
    with open('laws_table', 'w') as f:
        f.write('%d %.17g\n' % (K - 1, L))
        for x in (C, d):
            y = x.reshape(-1, 3)
            s = y.sum(1)
            keep = np.nonzero(s > 1e-300)[0]
            f.write('%d\n' % len(keep))
            for i in keep:
                f.write('%d %.17g %.17g %.17g %.17g\n' % (i, s[i], *(y[i]/s[i])))


def rung(top, c, CC, VC, H, growth=1.265410303807133):
    """Bounds for the differences of n counts (a) and n digits (b), n <= top, when that of top+1 counts is 1."""
    a = {n: 1. for n in range(3, top + 2)}
    b = {n: 5. for n in range(3, top + 1)}
    for _ in range(4000):
        for n in range(top, 2, -1):
            if n in c:
                x = y = c[n]*a[n+1]
            else:
                both = sum(v*b[max(m, 3)] for m, v in H.get(n, {}).items()) + (a[3] + b[3])/growth
                x = both + sum(v*a[max(j, 3)] for j, v in CC.get(n, {}).items())
                y = both + sum(v*a[max(j, 3)] for j, v in VC.get(n, {}).items())
            a[n] = min(a[n], x, a[n+1])
            b[n] = min(b[n], y, b.get(n+1, 9))
    return max(a[top], b[top])


def close():
    CC, VC, H = {}, {}, {}
    for line in open('links_C'):
        _, n, j, x, y = line.split()
        for table, v in ((CC, x), (VC, y)):
            if float(v):
                table.setdefault(int(n), {})[int(j)] = float(v)
    for line in open('links_V'):
        _, n, m, x = line.split()
        H.setdefault(int(n), {})[int(m)] = float(x)
    for last in range(9, 14):
        c = {**PROVED, **{k: v for k, v in ASSUMED.items() if k <= last}}
        out = []
        for n in range(last + 1, 16):
            r = rung(n, c, CC, VC, H)
            out.append('%d: %s' % (n, '%.2f' % r if r < 1 else 'fails'))
            if r >= 1:
                break
            c[n] = r
        print('rungs up to %d given -> %s' % (last, ', '.join(out)))


if __name__ == '__main__':
    laws() if sys.argv[1:] == ['laws'] else close()
