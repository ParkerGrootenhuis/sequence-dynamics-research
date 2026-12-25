#!/usr/bin/env python3
"""The test planned in ../../LARGE_SLIPS_TEST_2026-12-25.md: the growth at slips 80, 96 and 128.  [Empirical]
With PLAN=2 in front, the one planned in ../../LARGE_SLIPS_TEST_2.md: slips 72, 88 and 112.

  python3 large_slips.py run PROGRAM FOLDER WORKERS     PROGRAM is slip_fast. Every result is saved in FOLDER/raw.txt as it
                                                       finishes. Start it again to go on: finished seeds are skipped
  python3 large_slips.py status FOLDER                  how many runs are done; shows no growth
  python3 large_slips.py report FOLDER [OUT]            only when all runs are done: the comparison, and one line per run in OUT

With SMALL=1 in front it makes 8 runs per slip on small circles with other seeds, to test the program. Standard library only; Linux.
"""
import concurrent.futures
import fcntl
import math
import os
import subprocess
import sys
import time

LAMBDA = 1.26541030380713
PREDICTED = {80: 0.28, 96: 0.20, 128: 0.12}                  # all_generations.py, total after 7 steps minus total after 1
SMALL = os.environ.get("SMALL") == "1"
RUNS, CIRCLE = (8, "2e7") if SMALL else (2000, "2.5e8")
FIRST = {80: 100001, 96: 200001, 128: 300001, -1: 400001}
LEAST, SHOWN = 0.01, "+.2f"                                  # an explanation fits if its chance is at least LEAST
if os.environ.get("PLAN", "1") == "2":
    PREDICTED = {72: 0.336, 88: 0.221, 112: 0.112}           # longer_memory.py with memory 4, total after 7 steps
    RUNS = RUNS if SMALL else 3000
    FIRST = {72: 500001, 88: 600001, 112: 700001, -1: 800001}
    LEAST, SHOWN = 0.05, "+.3f"
if SMALL:
    FIRST = {s: seed + 800000 for s, seed in FIRST.items()}
SLIPS = [*PREDICTED, -1]


def order():
    """Blocks of one run of each slip, starting with another slip each time, so that stopping early leaves balanced data."""
    for i in range(RUNS):
        for j in range(4):
            s = SLIPS[(i + j) % 4]
            yield s, FIRST[s] + i


def finished(folder):
    """{(slip, seed): the 25 stored logarithms}. A line cut off by an interruption is not complete, so its run is repeated."""
    out, wanted = {}, set(order())
    path = os.path.join(folder, "raw.txt")
    if os.path.exists(path):
        for line in open(path):
            f = line.split()
            if len(f) == 29 and line.endswith("\n"):
                key = int(f[0]), int(f[1])
                assert key in wanted and key not in out, f"unexpected or repeated run {key}"
                out[key] = [float(x) for x in f[2:27]]
    return out


def one(program, s, seed):
    for _ in range(2):                                       # a run that crashes is tried once more, with the same seed
        r = subprocess.run([program, "growth", str(s), str(seed), CIRCLE, "20000"], capture_output=True, text=True)
        f = r.stdout.split()
        if r.returncode == 0 and len(f) == 29 and f[:2] == [str(s), str(seed)]:
            return " ".join(f)
    raise RuntimeError(f"slip {s} seed {seed} failed twice: exit {r.returncode} {r.stderr[-200:]}")


def run(program, folder, workers):
    os.makedirs(folder, exist_ok=True)
    lock = open(os.path.join(folder, "lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("already running in this folder")
    path, done = os.path.join(folder, "raw.txt"), finished(folder)
    todo = iter([k for k in order() if k not in done])
    total, count, start, new = 4 * RUNS, len(done), time.time(), 0
    print(f"{count} of {total} runs were done before", flush=True)
    cut = os.path.exists(path) and os.path.getsize(path) and open(path, "rb").read()[-1:] != b"\n"
    with open(path, "a") as out, concurrent.futures.ThreadPoolExecutor(workers) as pool:
        if cut:
            out.write(" cut\n")
        jobs = {pool.submit(one, program, *k) for _, k in zip(range(workers), todo)}
        while jobs:
            ready, jobs = concurrent.futures.wait(jobs, return_when=concurrent.futures.FIRST_COMPLETED)
            for job in ready:
                out.write(job.result() + "\n")
                out.flush()
                os.fsync(out.fileno())
                count, new = count + 1, new + 1
                if new % 100 == 0 or count == total:
                    left = (time.time() - start) / new * (total - count) / 60
                    print(f"{time.strftime('%H:%M')}  {count} of {total} runs done, about {left:.0f} minutes left", flush=True)
                for k in [next(todo, None)]:
                    if k:
                        jobs.add(pool.submit(one, program, *k))
    print("all runs done" if count == total else "stopped early", flush=True)


def report(folder, target):
    done = finished(folder)
    if len(done) != 4 * RUNS:
        sys.exit(f"only {len(done)} of {4 * RUNS} runs are done; no result is shown before all are")
    x = {s: [(math.exp((v[24] - v[15]) / 9) - LAMBDA) * 1e5 for (t, _), v in sorted(done.items()) if t == s] for s in SLIPS}
    mean = {s: math.fsum(v) / RUNS for s, v in x.items()}
    error = {s: math.sqrt(math.fsum((y - mean[s]) ** 2 for y in v) / (RUNS - 1) / RUNS) for s, v in x.items()}
    print("growth minus 1.26541030380713, units 1e-5\n    S  runs   average  (error)   predicted")
    for s in SLIPS:
        print(f"{s:5d} {RUNS:5d}  {mean[s]:+8.4f} ({error[s]:.4f})  {'control' if s < 0 else format(PREDICTED[s], SHOWN)}")
    z = mean[-1] / error[-1]
    print(f"control: {z:+.2f} standard errors from zero: {'agrees with zero' if abs(z) <= 3 else 'DOES NOT AGREE, NO VERDICT'}\n")
    compare(mean, error, "against 1.26541030380713 (this decides)")
    # the control's error is shared by the three differences; it is ignored here, so this is only a rough second look
    both = {s: math.hypot(error[s], error[-1]) for s in PREDICTED}
    compare({s: mean[s] - mean[-1] for s in PREDICTED}, both, "against the control (second look, does not decide)")
    if target:
        with open(target, "w") as f:
            f.write("# slip, seed, growth over the last 9 steps minus 1.26541030380713 in units of 1e-5\n")
            for s in SLIPS:
                f.writelines(f"{s} {FIRST[s] + i} {y:.5f}\n" for i, y in enumerate(x[s]))


def compare(mean, error, title):
    w = {s: PREDICTED[s] / error[s] ** 2 for s in PREDICTED}
    size = math.fsum(w[s] * PREDICTED[s] for s in w)
    factor, ferr = math.fsum(w[s] * mean[s] for s in w) / size, 1 / math.sqrt(size)
    square = lambda f: math.fsum(((mean[s] - f * PREDICTED[s]) / error[s]) ** 2 for s in PREDICTED)
    p3 = lambda q: math.erfc(math.sqrt(q / 2)) + math.sqrt(2 * q / math.pi) * math.exp(-q / 2)      # chance of more, 3 degrees of freedom
    print(title)
    for name, q, p in (("(a) no excess", square(0), p3(square(0))), ("(b) the prediction", square(1), p3(square(1))),
                       (f"(c) {factor:.3f} times the prediction", square(factor), math.exp(-square(factor) / 2))):
        print(f"  {name:32s} chi-square {q:7.2f}   chance {p:.2g}   {'fits' if p >= LEAST else 'does not fit'}")
    print(f"  common factor {factor:.3f} ({ferr:.3f}); {(factor - 1) / ferr:+.1f} errors from 1, {factor / ferr:+.1f} from 0\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 4 and a[0] == "run":
        run(a[1], a[2], int(a[3]))
    elif len(a) == 2 and a[0] == "status":
        print(f"{len(finished(a[1]))} of {4 * RUNS} runs done")
    elif len(a) in (2, 3) and a[0] == "report":
        report(a[1], a[2] if len(a) == 3 else None)
    else:
        sys.exit(__doc__)
