#!/usr/bin/env python3
"""slip_verify must refuse bad certificates.  Usage: slip_reject.py PATH_TO_COMPILED_slip_verify

1. The older encoding (every count one larger) is refused: nothing falls back to it unnoticed.
2. A frozen cut that recognises too short a stretch is refused when all starts are used.
3. Random damage to the list for S = 1 is either refused or harmless: whatever still passes gives the right lengths.
4. Losing a leading zero of a start changes the sequence, and is noticed.
"""
import pathlib
import random
import subprocess
import sys
import tempfile

from slip_rule import overhang, padded

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "slips"
TRIALS = 10
verifier = str(pathlib.Path(sys.argv[1]).resolve())


def lines(name):
    return (DATA / name).read_text().split("\n")[:-1]


def shift(line, by):
    head, _, word = line.rpartition(" ")
    return (head + " " if head else "") + "".join(str(int(c) + by) for c in word)


def lengths(rule, word, s, limit):
    out = [len(word)]
    while out[-1] < limit:
        word = rule(word, s)
        out.append(len(word))
    return out


def graph_lengths(path, steps):
    data = iter(path.read_text().split())
    n, m = int(next(data)), int(next(data))
    edges = [[] for _ in range(n)]
    for _ in range(m):
        i, j, k = int(next(data)), int(next(data)), int(next(data))
        edges[i].append((j, k))
    size = [int(next(data)) for _ in range(n)]
    now, out = {0: 1}, []
    for _ in range(steps):
        out.append(sum(c * size[i] for i, c in now.items()))
        then = {}
        for i, c in now.items():
            for j, k in edges[i]:
                then[j] = then.get(j, 0) + c * k
        now = then
    return out


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def run(s, cuts, starts, graph=False):
        (tmp / "cuts").write_text("\n".join(cuts) + "\n")
        (tmp / "starts").write_text("\n".join(starts) + "\n")
        r = subprocess.run([verifier, str(s), tmp / "cuts", tmp / "starts"] + ([tmp / "graph"] if graph else []),
                           capture_output=True, text=True)
        assert (r.returncode == 0) == ("\nVERIFIED" in r.stdout)
        return r.returncode == 0, r.stdout

    for s in (0, 1, 2):
        ok, text = run(s, [shift(x, 1) for x in lines(f"cuts_{s}.txt")], ["line 1"])
        assert not ok and "CUT NOT PROVED" in text
    print("older encoding refused for S = 0, 1, 2")

    words = (DATA / "words.txt").read_text().split()
    short = [x for x in lines("cuts_1.txt") if "frozen" not in x] + ["frozen 1 1331222113312221", "frozen 1 21332221122133222"]
    ok, text = run(1, short, ["line 1"] + ["line " + w for w in words])
    assert not ok and " 0 violations" not in text and "violations" in text
    print("frozen cuts that are too short refused")

    rng, passed = random.Random(2), 0
    good, expected = lines("cuts_1.txt"), lengths(overhang, [1], 1, 30000)
    for trial in range(TRIALS):
        bad = list(good)
        k = rng.choice([len(bad) - 1, len(bad) - 2]) if trial % 2 else rng.randrange(len(bad))
        head, _, word = bad[k].rpartition(" ")
        i = rng.randrange(1, len(word))
        word = word[:i] + rng.choice([c for c in "123" if c != word[i]]) + word[i + 1:]
        bad[k] = (head + " " if head else "") + word
        ok, _ = run(1, bad, ["line 1"], graph=True)
        if ok:
            passed += 1
            assert graph_lengths(tmp / "graph", len(expected)) == expected
    print(f"{TRIALS} damaged lists: {TRIALS - passed} refused, {passed} harmless (right lengths)")

    a, b = lengths(padded, [0, 1, 0, 0, 2, 0, 1], 1, 30000), lengths(padded, [1, 0, 0, 2, 0, 1], 1, 30000)
    ok, _ = run(1, good, ["padded 0100201"], graph=True)
    assert ok and a != b and graph_lengths(tmp / "graph", len(a)) == a
print("PASSED")
