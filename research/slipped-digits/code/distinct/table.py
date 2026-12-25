"""New stretches per extra run (from 90 to 100 runs) and per degree, from data/distinct/distinct.txt."""
import re
from pathlib import Path

DEGREE = {0: 71, 1: 1757, 2: 13697, 3: 618365}
found = {}
for line in (Path(__file__).parents[2] / "data/distinct/distinct.txt").read_text().splitlines():
    S, r, start, total, unclear = re.match(r"S=(\d+) r=(\d+) start (\d+):.*steps: (\d+) \| unclear (\d+)", line).groups()
    assert unclear == "0", line
    found.setdefault((int(S), int(r)), {})[start] = int(total)
print("slip  stretches of 100 runs  new per extra run  degree  ratio")
for S, degree in DEGREE.items():
    a, b = found[S, 90], found[S, 100]
    assert len(set(a.values())) == len(set(b.values())) == 1 and len(b) == 2, "the two starts differ"
    slope = (b["132"] - a["132"]) / 10
    print(f"{S:4}  {b['132']:21,}  {slope:17,.1f}  {degree:7,}  {slope / degree:.2f}")
print("PASSED: no unclear case, and both starts give the same numbers")