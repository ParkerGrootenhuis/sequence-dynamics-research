#!/usr/bin/env python3
"""Compare piles of different sizes at the same scale, and with the classic pile.  [Empirical]

Usage: python3 scales.py DIR > ../data/scales.txt        (needs numpy, scipy)
DIR holds u25.bin, u27.bin, ..., u440.bin from ./scaling 440 25 50 100 200 400, and, for n = 100, 300, 600,
sN.pgm from ./sandpile N sN.pgm and clN.pgm from ./classic N. Written for this repository."""
import sys
import numpy as np
from scipy.ndimage import map_coordinates
D = sys.argv[1]
U = lambda n: np.fromfile(f"{D}/u{n}.bin", dtype=np.int32).reshape(n + 1, n + 1).astype(float)
Z = (.05, .1, .2, .3, .5, .72, .8, .9)
print("topples gained per ring, divided by n, on the axis at fraction z of the radius; last column: at the source")
print("n     " + "".join(f"{z:8}" for z in Z) + "    source")
for n in (25, 50, 100, 200, 400):
    m = n * 11 // 10; A, B = U(n), U(m); mid = (n + m) / 2; at = lambda V, z: map_coordinates(V, [[0], [z * mid]], order=1)[0]
    print(f"{n:<6}" + "".join(f"{(at(B, z) - at(A, z)) / (m - n) / mid:8.3f}" for z in Z) + f"{(B[0, 0] - A[0, 0]) / (m - n) / mid:10.2f}")
g = np.linspace(0, 1, 101); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y); bands = ((.05, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.))
S = lambda n: map_coordinates(U(n), [Y.ravel() * n, X.ravel() * n], order=1, cval=0).reshape(X.shape) / n ** 2
ref = S(440); print("\ntopples/n^2 at the same scaled spot: root mean square difference from n = 440, percent, by distance/n")
print("n     " + "".join(f"{f'{a}-{b}':>9}" for a, b in bands))
for n in (25, 50, 100, 200):
    d = S(n) - ref; print(f"{n:<6}" + "".join(f"{100 * np.sqrt((d[(R >= a) & (R < b)] ** 2).mean()) / ref[(R >= a) & (R < b)].mean():9.2f}" for a, b in bands))
print("\ncorrelation of average grains in 40 x 40 blocks (distance/n from 0.15 to 0.97), endless source against classic")
for n in (100, 300, 600):
    e = np.linspace(0, n + 1, 41).astype(int); c = (np.arange(40) + .5) / 40; r = np.hypot(*np.meshgrid(c, c)); q = (r > .15) & (r < .97); H = []
    for f in (f"{D}/s{n}.pgm", f"{D}/cl{n}.pgm"):
        im = np.frombuffer(open(f, "rb").read().split(b"7\n", 1)[1], dtype=np.uint8).reshape(2 * n + 1, -1)[n:, n:].astype(float)
        H.append(np.array([[im[e[i]:e[i + 1], e[j]:e[j + 1]].mean() for j in range(40)] for i in range(40)]))
    print(f"n = {n}: {np.corrcoef(H[0][q], H[1][q])[0, 1]:.3f}")
