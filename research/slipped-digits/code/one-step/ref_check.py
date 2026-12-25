# Reference: the line rule on symbol strings, straight from the definition (slip S >= 0), and run counts.
import os, subprocess, sys, tempfile
TMP = tempfile.mkdtemp(); SIM = os.path.join(TMP, 'slip_sim'); OUT = os.path.join(TMP, 'rc')
subprocess.run(['g++', '-O3', '-march=native', '-o', SIM, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slip_sim.cpp')], check=True)
def runs(w):
    out = []
    for x in w:
        if out and out[-1][1] == x: out[-1][0] += 1
        else: out.append([1, x])
    return out
def step(w, s):
    r, out = runs(w), []
    for j in range(len(r) + s):
        if j < len(r): out.append(r[j][0])
        if 0 <= j - s < len(r): out.append(r[j - s][1])
    return out
bad = 0
for S in range(0, 12):
    w, counts = [1], []
    for t in range(40):
        counts.append(len(runs(w)))
        if len(w) > 200000: break
        w = step(w, S)
    subprocess.run([SIM, 'line', str(S), '1', '1e5', OUT], capture_output=True, check=True)
    sim = [int(l.split()[1]) for l in open(OUT+'.hist')]
    m = min(len(sim), len(counts))
    ok = sim[:m] == counts[:m]
    bad += not ok
    print('S=%d generations compared %d: %s' % (S, m, 'agree' if ok else 'DIFFER'))
# known starts from the README
for S, seq in ((1, '1 11 21 1121 211121 13211121'), (2, '1 11 21 1121 211121 13121121'), (3, '1 11 21 1121 211121 13112121')):
    w, got = [1], []
    for t in range(6):
        got.append(''.join(map(str, w))); w = step(w, S)
    print('S=%d' % S, ' '.join(got) == seq)
sys.exit(bad)
