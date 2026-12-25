"""Checks of the window tools: the limit rule against published digits, and an exact identity on a circle (the
aligned words of one generation give the word shares of the next, up to rounding). Compiles slip_sim if needed."""
import os
import subprocess
import sys
import tempfile

import numpy as np

import lawtools as L

HERE = os.path.dirname(os.path.abspath(__file__))
sim = os.path.join(HERE, 'slip_sim_c')
if not os.path.exists(sim):
    subprocess.run(['g++', '-O3', '-march=native', '-DSYM8', '-o', sim, os.path.join(HERE, 'slip_sim.cpp')], check=True)
bad = 0
for K, ref in ((3, 1.2653973711), (4, 1.2654096010), (5, 1.2654103014), (6, 1.26541030371)):
    g = L.steady(K, 120)[2]
    ok = abs(g - ref) < 1e-10
    bad += not ok
    print('PASS' if ok else 'FAIL', 'limit rule, words of %d: growth %.11f (published %.11f)' % (K, g, ref))
with tempfile.TemporaryDirectory() as d:
    out = os.path.join(d, 'c')
    subprocess.run([sim, 'circle', '6', '1', '3e6', out], check=True, stdout=subprocess.DEVNULL)
    a, b = [np.fromfile(out + e, dtype=np.uint64).astype(float) for e in ('.joint1', '.joint0')]
for j in (1, 2, 3, 4):
    ja, jb = a.copy(), b.copy()
    for J in range(5, j + 1, -1):
        ja = L.shrink(ja, J)
    for J in range(5, j, -1):
        jb = L.shrink(jb, J)
    C1, V1, _ = L.step_marginals(ja / ja.sum(), j)
    C2, V2 = L.marginals(jb / jb.sum(), j)
    e = abs(C1 - C2).sum() + abs(V1 - V2).sum()
    bad += e > 1e-12
    print('PASS' if e <= 1e-12 else 'FAIL', 'one step predicts the next generation, words of %d: difference %.1e' % (j, e))
sys.exit(bool(bad))
