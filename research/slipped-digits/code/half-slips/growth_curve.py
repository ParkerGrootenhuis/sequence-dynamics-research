"""Growth against the average slip alpha = k/60, k = -180..120, two starts each.

  python growth_curve.py run FILE     simulate everything (about 11 minutes on 12 processes)
  python growth_curve.py check        repeat 6 of the saved rows (seconds)
  python growth_curve.py summary      the numbers quoted in HALF_SLIPS.md
  python growth_curve.py plot         draw ../../media/growth_curve.png (needs matplotlib)

Windows of 200,000 symbols at random places; 60 steps thrown away, 100 measured, all fixed in advance. (Keeping the
beginning of the word instead gives biased growth.)
"""
import csv
import sys
from collections import defaultdict
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from rule import pattern, runs, write

HERE = Path(__file__).resolve().parent
DATA = HERE / "../../data/half-slips/growth_curve.csv"
N, BURN, KEEP = 200000, 60, 100
KNOWN = {0: 1.3035772690, 1: 1.2124522620, 2: 1.2647670448}


def job(a):
    k, kind, seed = a
    al = Fraction(k, 60)
    rng = np.random.default_rng([k + 1000, seed, kind == "random", 2])
    lo = al.numerator // al.denominator
    p = float(al - lo)
    w = rng.integers(1, 4, 3000)
    g, n = [], 0
    while n < BURN + KEEP:
        c, d = runs(w)
        R = len(c)
        if len(w) >= N * .99:
            n += 1
            if n > BURN:
                g.append(np.log(2 * R / len(w)))
        s = pattern(R, al, int(rng.integers(0, 60))) if kind == "patterned" else lo + (rng.random(R) < p).astype(np.int64)
        w = write(c, d, s)
        i = int(rng.integers(0, max(1, len(w) - N + 1)))
        w = w[i:i + N]
    g = np.array(g)
    err = g.reshape(10, 10).mean(1).std(ddof=1) / 10 ** .5
    return kind, k, seed, "%.7f" % np.exp(g.mean()), "%.7f" % err


def load():
    D = defaultdict(list)
    for r in list(csv.reader(open(DATA)))[1:]:
        D[r[0], int(r[1])].append(float(r[3]))
    return D


def summary():
    D = load()
    K = range(-180, 121)
    y = {(t, k): np.mean(D[t, k]) for t in ("random", "patterned") for k in K}
    known = lambda S: KNOWN[S if S >= 0 else -1 - S]
    for t in ("random", "patterned"):
        print(t)
        print("  largest difference from the known values at whole alpha: %.5f" % max(abs(y[t, 60 * S] - known(S)) for S in range(-3, 3)))
        print("  largest difference between two starts: %.5f" % max(abs(a - b) for a, b in (D[t, k] for k in K)))
        m = [y[t, k] - y[t, -60 - k] for k in range(-29, 121)]
        print("  reflection: root mean square difference %.6f, largest %.5f" % (np.mean(np.square(m)) ** .5, max(map(abs, m))))
        inner = [k for k in range(-30, 120) if k % 60]
        print("  above both neighbouring whole slips: %d of %d" % (sum(y[t, k] > max(known(k // 60), known(k // 60 + 1)) for k in inner), len(inner)))
        print("  at -1/2: %.5f;" % y[t, -30], "highest in (0,1) %.4f at %.2f," % max((y[t, k], k / 60) for k in range(1, 60)),
              "in (1,2) %.4f at %.2f" % max((y[t, k], k / 60) for k in range(61, 120)))
        print("  slopes left and right:", "; ".join("%s %+.3f %+.3f" % (n, (y[t, k] - y[t, k - 2]) * 30, (y[t, k + 2] - y[t, k]) * 30)
                                                   for n, k in (("0", 0), ("1", 60), ("4/3", 80), ("3/2", 90))))
    print("patterned at 1/4 %.4f, 1/3 %.4f, 1/2 %.4f, 2/3 %.4f, 3/4 %.4f" % tuple(y["patterned", k] for k in (15, 20, 30, 40, 45)))


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    D = load()
    K = np.arange(-180, 121)
    y = {t: [np.mean(D[t, k]) for k in K] for t in ("random", "patterned")}
    plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 13})
    f, a = plt.subplots(figsize=(10, 7.2), dpi=150)
    f.patch.set_facecolor("#fff")
    a.axvline(-.5, color="#999", lw=1, ls=(0, (4, 3)))
    a.text(-.5, 1.196, "mirror, −½", ha="center", color="#666", fontsize=12, bbox=dict(fc="#fff", ec="none", pad=3))
    a.axhline(2 ** .5, color="#ccc", lw=1)
    a.text(-2.98, 1.417, "√2", color="#666")
    a.plot(K / 60, y["patterned"], color="#f47230", lw=2, label="Patterned: turns as even as possible")
    a.plot(K / 60, y["random"], color="#257de0", lw=2, label="Random: a coin flip for each run")
    a.plot(range(-3, 3), [KNOWN[s if s >= 0 else -1 - s] for s in range(-3, 3)], "o", ms=9, color="#191919", mec="#fff", mew=2,
           label="Known values, ordinary slips", zorder=5)
    for x, t in ((-2.5, "−5/2"), (-.5, "−½"), (1.5, "3/2")):
        a.annotate(t, (x, 2 ** .5), (0, 9), textcoords="offset points", ha="center", color="#191919", bbox=dict(fc="#fff", ec="none", pad=2))
    a.set_xlim(-3.05, 2.05)
    a.set_ylim(1.19, 1.45)
    a.set_xticks(range(-3, 3))
    a.set_xticklabels([str(v).replace("-", "−") for v in range(-3, 3)])
    a.set_xlabel("Average slip α", color="#666")
    a.set_ylabel("Growth per step", color="#666")
    a.grid(axis="y", color="#eee", lw=1)
    a.set_axisbelow(True)
    for s in ("top", "right", "left"):
        a.spines[s].set_visible(False)
    a.spines["bottom"].set_color("#ccc")
    a.tick_params(colors="#666", length=0)
    f.text(.075, .955, "Mixing two slips usually grows faster than either one", fontsize=18, color="#191919", weight="semibold")
    f.text(.075, .918, "Simulated, 301 values of α, two starts each. Error of the random curve is about 0.0002, thinner than the line.",
           fontsize=11.5, color="#666")
    a.legend(frameon=False, loc="upper center", bbox_to_anchor=(.5, -.11), ncol=3, fontsize=11.5, labelcolor="#191919")
    f.subplots_adjust(left=.075, right=.98, top=.89, bottom=.17)
    f.savefig(HERE / "../../media/growth_curve.png")


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "run":
        J = [(k, t, s) for t in ("random", "patterned") for k in range(-180, 121) for s in (1, 2)]
        with Pool(12) as p, open(sys.argv[2], "w", newline="") as f:
            o = csv.writer(f, lineterminator="\n")
            o.writerow("kind k60 seed growth error".split())
            for r in p.imap(job, J, chunksize=2):
                o.writerow(r)
                f.flush()
    elif what == "check":
        saved = {tuple(r[:3]): r[3] for r in csv.reader(open(DATA))}
        for t in ("random", "patterned"):
            for k in (-30, 17, 90):
                r = job((k, t, 1))
                assert abs(float(saved[t, str(k), "1"]) - float(r[3])) < 2e-7, (r, saved[t, str(k), "1"])
        print("6 saved rows repeated: they agree")
    elif what == "summary":
        summary()
    elif what == "plot":
        plot()