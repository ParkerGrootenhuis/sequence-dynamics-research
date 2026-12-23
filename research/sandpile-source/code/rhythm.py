#!/usr/bin/env python3
"""The beat in the times at which rings are reached, and where in the pile it comes from.  [Empirical]

Usage: python3 rhythm.py REGIONS.txt GATEWAY.txt > ../data/rhythm.txt       (needs numpy)
REGIONS.txt is the output of ./regions 560 and GATEWAY.txt of ./gateway 700. Uses data/b328506.txt.
Written for this repository."""
import os, sys
import numpy as np
a = np.array([int(l.split()[1]) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "b328506.txt"))], float)
n = np.arange(1, 800); gap = np.diff(a); k = n >= 100; m = n[k]
r = gap[k] / (np.polyval(np.polyfit(m, gap[k] / np.log(m), 4), m) * np.log(m)) - 1        # gap after ring n, relative to a smooth fit
print(f"gaps between rings 100-800: irregular by {100 * r.std():.1f}% around a smooth curve")

def waves(fs, x):
    return np.stack([g(2 * np.pi * f * x) for f in fs for g in (np.cos, np.sin)], 1)
def explained(fs):
    A = waves(fs, m); c = np.linalg.lstsq(A, r, rcond=None)[0]; return 1 - (r - A @ c).var() / r.var()
def beats(x, y, count):
    F = np.linspace(0, .5, 10001); w = np.hanning(len(x)); E = np.exp(-2j * np.pi * np.outer(F, x)); fs, rest = [], y
    for _ in range(count):
        fs.append(F[np.abs(E @ (w * rest)).argmax()]); A = waves(fs, x); rest = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    return fs
fs = beats(m, r, 10)
print("strongest beats, as fractions 1 - f of a square per ring:", ", ".join(f"{1 - f:.4f}" for f in fs[:5]))
print(f"variance explained by the first 2: {100 * explained(fs[:2]):.0f}%, by 10: {100 * explained(fs):.0f}%")
R = np.random.default_rng(1); print(f"two random frequencies explain more than {100 * np.quantile([explained(R.uniform(0, .5, 2)) for _ in range(3000)], .999):.0f}% once in 1,000 tries")
tr = m <= 450; f6 = beats(m[tr], r[tr], 6); c = np.linalg.lstsq(waves(f6, m[tr]), r[tr], rcond=None)[0]
print(f"six beats fitted on rings 100-450: correlation with rings 451-799 is {np.corrcoef(waves(f6, m[~tr]) @ c, r[~tr])[0, 1]:.2f}")

D = np.loadtxt(sys.argv[1]); D = D[D[:, 0] >= 100]; N, S = D[:, 0], D[:, 2:]
X = np.stack([N ** 2 * np.log(N), N ** 2, N * np.log(N), N, np.log(N), np.ones_like(N)], 1); X /= np.abs(X).max(0)
flat = lambda y: (y - X @ np.linalg.lstsq(X / N[:, None], y / N, rcond=None)[0]) / N
total = flat(4 * D[:, 1]); part = np.stack([flat(S[:, i]) for i in range(S.shape[1])], 1); w = np.hanning(len(N))
print("\nshare of each beat by region (distance/n, angle from the axis), from the exact identity")
for f in sorted(fs[:2]):
    grid = np.linspace(f - .003, f + .003, 61); f = grid[np.argmax([abs((total * w * np.exp(-2j * np.pi * q * N)).sum()) for q in grid])]
    e = w * np.exp(-2j * np.pi * f * N); T = (total * e).sum(); share = ((part * e[:, None]).sum(0) * np.conj(T)).real / abs(T) ** 2; G = share.reshape(-1, 7)
    top = np.argsort(-share)[:4]
    print(f"  {1 - f:.4f}: distance 0.70: {100 * G[28].sum():.0f}%; direction 45 degrees: {100 * G[:, 6].sum():.0f}%; largest: " + ", ".join(f"({i // 7 * .025:.3f}, {i % 7 * 7.5:.1f}): {100 * share[i]:.0f}%" for i in top))

G = np.loadtxt(sys.argv[2]); g = G[:, 2]; ring = G[1:, 0]; hop = np.diff(g); d = np.diff(G[:, 1]); q = (ring >= 120) & (g[1:] > 0) & (g[:-1] > 0)
z = d / (np.polyval(np.polyfit(ring[q], d[q] / np.log(ring[q]), 4), ring) * np.log(ring)) - 1; i = np.where(G[:, 0] == 120)[0][0]
print(f"\ngateway on the axis: moves {(g[-1] - g[i]) / (G[-1, 0] - 120):.4f} squares per ring over rings 120-{int(G[-1, 0])}")
for h, name in ((0, "stays"), (1, "moves one square")):
    s = z[q][hop[q] == h]; print(f"  rings during which it {name}: {len(s)}, taking {100 * s.mean():+.2f}% (+- {100 * s.std() / len(s) ** .5:.2f}) against the smooth curve")
L = np.stack([np.roll(hop, l) for l in range(1, 7)] + [np.ones_like(hop)], 1); t, v = q & (ring < 400), q & (ring >= 400) & (ring < 695)
p = L @ np.linalg.lstsq(L[t], z[t], rcond=None)[0]; print(f"  forecast from earlier moves only, fitted on rings 120-399: correlation with rings 400-694 is {np.corrcoef(p[v], z[v])[0, 1]:.2f}")
