"""The coin flip at alpha = -1/2 by simulation: 14 windows of 6 million symbols, about 70 seconds on 14 processes.
The number of steps depends on the speed of the machine, so the last digits change from run to run."""
import time
from multiprocessing import Pool
import numpy as np


def job(seed):
    rng = np.random.default_rng([seed, 99])
    w = rng.integers(1, 4, 4000).astype(np.int8)
    N, g, t0 = 6000000, [], None
    while True:
        b = np.flatnonzero(w[1:] != w[:-1]) + 1
        c, d = np.diff(b).astype(np.int8), w[b[:-1]]     # inner runs only
        R = len(c)
        if len(w) >= N * .99:
            if t0 is None:
                t0, k = time.time(), 0
            k += 1
            if k > 40:
                g.append(2 * R / int(c.sum()))
            if time.time() - t0 > 50:
                return float(np.mean(g)), len(g)
        o = rng.integers(0, 2, R, dtype=np.int8).astype(bool)
        n = np.empty(2 * R, np.int8)
        n[0::2], n[1::2] = np.where(o, c, d), np.where(o, d, c)
        i = int(rng.integers(0, max(1, len(n) - N + 1)))
        w = n[i:i + N]


if __name__ == "__main__":
    with Pool(14) as p:
        r = p.map(job, range(14))
    x = np.array([a for a, _ in r])
    print("simulation %.7f +- %.7f, %d steps" % (x.mean(), x.std(ddof=1) / 14 ** .5, sum(b for _, b in r)))