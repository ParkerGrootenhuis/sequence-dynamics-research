# The wall lemma, and a second certificate for the period-4 cases that does not use walls.py.
# Position 0 repeats 0111. Cells 1-8 are the wall W at moment f. Cells 9-13 are SAFE if, whatever cell 14 does,
# one step gives the wall at moment f+1 and again a safe choice. The safe sets are found as the largest such sets,
# by removing choices until nothing changes. So a wall with a safe choice stays for ever.
# Left of position 0 every column is forced (left = new XOR (cell OR right)); this gives the strip.
# A case is certified when cells 1..j+13 are: strip, wall, safe choice, and the strip continues to the centre column.
# Usage: wall_lemma.py BITS NRANDOM
import random, sys
from multiprocessing import Pool
W = ['00100101','01111101','01000001','01100011','01010110','11010101','00010101','10110101']  # cells 1..8
Z = '01110111'                                                                              # position 0
def step(left, cells, beyond):
    row = [left] + cells + [beyond]
    return [row[i] ^ (row[i+1] | row[i+2]) for i in range(len(cells))]
bits = lambda s: [int(ch) for ch in s]
def safe_sets():
    S = [{format(e, '05b') for e in range(32)} for _ in range(8)]
    while True:
        new = []
        for f in range(8):
            keep = set()
            for e in S[f]:
                nx = [''.join(map(str, step(int(Z[f]), bits(W[f] + e), b))) for b in (0, 1)]
                if all(n[:8] == W[(f+1) % 8] and n[8:] in S[(f+1) % 8] for n in nx): keep.add(e)
            new.append(keep)
        if new == S: return S
        S = new
SAFE = safe_sets()
def strip(J):   # columns at positions 0, -1, -2, ... as words over the 8 moments
    u, v, out = bits(Z), [int(w[0]) for w in W], []
    for _ in range(J + 1):
        out.append(u); u, v = [u[(f+1) % 8] ^ (u[f] | v[f]) for f in range(8)], u
    return out
J = 40; L = strip(J)
def tables(c):   # for each phase of the centre: possible (j, moment) with the expected cells 1..j+8 as an integer
    out = []
    for ph in range(4):
        E = []
        for j in range(J + 1):
            for f in range(8):
                if all(L[j][(f+s) % 8] == int(c[(ph+s) % 4]) for s in range(8)):
                    cells = [L[j-i][f] for i in range(1, j+1)] + bits(W[f])
                    E.append((j, f, sum(b << i for i, b in enumerate(cells))))
        out.append(E)
    return out
TAB = {c: tables(c) for c in ('0001', '0011', '0111')}
SI = [{sum(int(b) << i for i, b in enumerate(e)) for e in S} for S in SAFE]
def job(a):
    c, r, f = a; x = r
    for t in range(6000):
        if t % 20 == 0:
            for j, m, e in TAB[c][(f+t) % 4]:
                if x & ((1 << (j+8)) - 1) == e and (x >> (j+8)) & 31 in SI[m]: return j, t
        x = ((x << 1) | (c[(f+t) % 4] == '1')) ^ (x | (x >> 1))
    return None
if __name__ == '__main__':
    B, NR = int(sys.argv[1]), int(sys.argv[2]); random.seed(30)
    print('safe choices of cells 9-13 at the 8 moments, out of 32:', [len(s) for s in SAFE])
    assert all(SAFE)
    print('strip, leftwards from the wall:', ' '.join(''.join(map(str, u[:4])) for u in L[:9]), '...')
    assert all(u[:4] == u[4:] for u in L) and all(L[i] == L[i+7] for i in range(1, J-6))
    with Pool() as P:
        for c in TAB:
            A = [(c, r, f) for r in range(1 << B) for f in range(4)] + [(c, random.getrandbits(200), f) for _ in range(NR) for f in range(4)]
            R = P.map(job, A, chunksize=16); ok = [r for r in R if r]
            print(c, 'cases', len(A), 'certified', len(ok), 'widest strip', max(j for j, _ in ok), 'last step', max(t for _, t in ok), flush=True)
