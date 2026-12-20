# Kolakoski density and recursive symmetries

The sequence starts 122112122… and lists the lengths of its own runs. One decoder reads a digit, writes that many copies of its current symbol, then switches between 1 and 2. Stacking decoders gives a graph whose states record the next symbol at every level.

**Open.** Does the fraction of ones in the first N digits tend to 1/2? Allowing arbitrary input gives a bound on the imbalance. The missing step is to show that the bound tends to zero or that the actual sequence cancels the remaining imbalance.

**Theorem.** From depth three onward exactly eight state permutations preserve both labeled moves. They form the symmetry group of a square. If flipping the last two phases rotates a simple cycle onto itself, a third transformation sends it to an exactly balanced cycle.

**Finite.** At 13 of the 19 depths from 3 through 21, every simple cycle maximizing the proportion of ones has this property. At depth 21 the transformed output has 615,864 copies of each digit. Changing starting phases can change the path, so this result alone cannot settle the conjecture.

**Finite.** At depths 20 and 21 the best simultaneous fraction of the two individual maximum imbalances is about 74.64%. Across all twelve levels ending at depth 12, the corresponding positive fraction lies between 21.6% and 21.7%. The depths and window sizes differ. See [checkpoint 5](CHECKPOINT_05.md) for the separate common-bias calculation.

## Reading order

| File | Contents |
|---|---|
| [Checkpoint 1](CHECKPOINT_01.md) | When an upper bound stays unchanged, and how run lengths exclude long stretches of a maximizing cycle |
| [Checkpoint 2](CHECKPOINT_02.md) | Twin cycles and certificates for the cost of leaving them |
| [Checkpoint 3](REPORT.md) | Classification of symmetries and the cancellation proof |
| [Checkpoint 4](CHECKPOINT_04.md) | Counterexamples to forced symmetry under finite smoothness and exact symmetry costs |
| [Checkpoint 5](CHECKPOINT_05.md) | Tradeoffs between successive levels and certificates for longer histories |
| [Research handoff](HANDOFF.md) | Definitions, verified results, limitations and the proposed checkpoint 6 |
| [code/](code/) | Graph solver, exact verifiers, Python checks and optional rate search |
| [data/](data/) | Candidate rates, cycle words, certificate results, twin counts and symmetry tables |

## Reproduce the checks

Use GNU C++17 with g++, Python 3.9 or later, a POSIX shell, mktemp and diff. Run from this directory with assertions enabled.

```sh
sh code/check.sh
sh code/check_scales.sh
```

The first script covers checkpoints 1–3 and builds in a temporary directory. It computes cycles through depth 21, checks plateau and substring claims, verifies the proposed rates from [rates.txt](data/rates.txt), enumerates symmetries through depth 11 and checks the transformed maximizing cycles through depth 21. It compares all five regenerated tables with their saved versions. The general proofs are in the reports. The optional paired.cpp search is separate from verification.

For a quick inspection without compiling, run `(cd data && python3 ../code/analyze.py && python3 ../code/summary.py)` and `python3 code/auto.py`. These commands rely on the saved graph results.


The second script covers checkpoints 4–5. It regenerates seven tables and verifies the fourteen records in [windows.jsonl](data/windows.jsonl) using integer arithmetic. NumPy and SciPy are needed only for the optional discovery program. For a quick independent check of those records using the saved depth bounds, run `(cd data && python3 -B ../code/certify.py)`. Both scripts use a writable temporary directory. Set `TMPDIR` if your system has no default one.
