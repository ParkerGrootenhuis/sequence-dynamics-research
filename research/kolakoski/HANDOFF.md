# Kolakoski research handoff after checkpoint 5

**Goal.** Determine whether the fraction of ones in the classical Kolakoski sequence tends to one half. The conjecture is open in this project. The current approach studies how much excess of ones over twos can persist across a growing number of successive run-length decodings.

**Where to start.** Read [checkpoint 5](CHECKPOINT_05.md), then [checkpoint 4](CHECKPOINT_04.md) for the obstruction to using symmetry alone. The [project README](README.md) links the earlier proofs. This folder is self-contained. Its repository location is [research/kolakoski](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/tree/main/research/kolakoski).

## Suggested prompt for the next chat

> Continue the Kolakoski project at checkpoint 6. Read HANDOFF.md and CHECKPOINT_05.md first. Investigate whether the maximum common positive bias shrinks relative to the final-level bound when the consistency window grows with depth. Reproduce the depth-12 baseline and check smaller depths before extending it. Separate fixed-sign persistence from sign changes. Give exact certificates for any claimed numerical bounds, explain the implications in accessible language, and flag what remains unproved. Check primary literature for overlap before making novelty claims. Keep the work local unless I ask for a GitHub upload.

## Model and scope

The word starts 122112122… and lists its own run lengths. Each decoder emits x copies of its current symbol on reading x, then switches symbol. Depth n has 2^n states and two outgoing choices per state. The least significant bit is the input-side phase. Zero means emit ones. Let L_i be the length and D_i the number of ones minus twos after the first i decoders. Set r_i = D_i/L_i and b_i = maximum r_i over depth-i closed walks. The fraction of ones is (1+r_i)/2.

* **Theorem.** L_(i+1) = (3L_i−D_i)/2. Dropping the first level preserves final output and proves b_i is nonincreasing. Dropping the last level exposes the preceding output of the same input history. Use the latter operation to measure cross-scale consistency.
* **Theorem.** The actual word follows one path starting in state zero. Graph walks allow arbitrary inputs and phases. For fixed depth, cycles bound long-path averages up to bounded endpoint errors. A graph witness need not occur in the actual word.
* **Theorem.** Mixtures of cycles describe suprema. Repeated laps joined by bounded connecting paths approximate a rational mixture. Joining costs depend on depth. A supremum need not be achieved by a single simple cycle.

## Findings worth carrying forward

| Checkpoint | Established result | Limitation |
|---|---|---|
| [1](CHECKPOINT_01.md) | **Finite.** Exact maxima and maximizing loops through depth 21. **Theorem.** Circular differentiation tests plateaus when the maximizing components are simple loops. | No uniform decay rate follows from strict decreases. |
| [2](CHECKPOINT_02.md) | **Finite.** The paired departure argument gives b_(d+3) ≤ b_d − b_d²/125 for d=3,…,21. | An unbounded set of such depths would suffice. The finite calculation does not supply it. |
| [3](REPORT.md) | **Theorem.** Exactly eight phase permutations commute with both labeled moves from depth three. A self-twin simple cycle has an exactly balanced F image. | The actual path is not known to sample all phases evenly. |
| [4](CHECKPOINT_04.md) | **Theorem.** For every fixed finite smoothness requirement, asymmetric closed walks can approach optimal bias. A walk and its F image can jointly approach at least b_n/5. | Walks may change with the number of tests. This says nothing conclusive about infinite smoothness. |
| [5](CHECKPOINT_05.md) | **Theorem.** For each fixed width w a positive fraction c_w of all selected bounds can coexist uniformly in depth. **Finite.** Adjacent tradeoffs are certified through depth 21. Longer windows have been certified at depth 12. | c_w deteriorates with w. The growing-width case is the next target. |

For checkpoint 3, write the final three bits as a,b,c. The twin T flips b and c. F maps them to (1−a,b,c XOR b). In checkpoint 4, j_n concerns W and FW at the same depth. Checkpoint 5 compares different levels of W itself. The two experiments have different denominators.

## Checkpoint 6 experiment

For a window I ending at n, compute both scores over closed walks W.

1. Common bias relative to the final maximum, C = sup_W min_(i in I) r_i(W)/b_n.
2. Relative retention, R = sup_W min_(i in I) r_i(W)/b_i.

The first score compares all levels with one threshold. The second can fall just because earlier maxima are higher. Keep the unscaled value C b_n as well. Both scores here require an excess of ones throughout. The adjacent-level reflection argument does not automatically extend to longer windows.

**Finite baseline.** With n=12, b_12=7/765. For all 12 levels, 0.582 < C < 0.583 and 0.216 < R < 0.217. For the last two, 0.771 < C < 0.772 and 0.709 < R < 0.710. For n=21 and the final two levels, C ≈ 0.8155117109 and R ≈ 0.7463616626. See [windows.csv](data/windows.csv) and [profiles.csv](data/profiles.csv).

* Start with n=6,8,10,12, then try 13 and 14 as resources permit. Compare the last two, the last ceil(n/2), and all n levels. Use the same depth for all three comparisons. At fixed n, widening a window cannot improve either score.
* The optional [windows.py](code/windows.py) currently calls run(12) and uses a fixed width list. Change both the depth schedule and width list in a working copy. Keep widths sorted in increasing order because the preceding upper bound is reused. The graph has 2^(n+1) edges. Avoid a direct jump to 21 with the full linear program.
* The standalone [certify.py](code/certify.py) validates a record with test(record). Its command-line completeness assertion expects exactly the original fourteen rows. Add a separate manifest for new rows. Preserve the original checks. [profiles.py](code/profiles.py) loads bounds through depth 21, inserting b_1=b_2=1/3.
* Each JSON line contains [depth, mode, width, lower_per_mille, cycle_witness, dual_weights]. Mode 0 uses b_n, mode 1 uses b_i. A feasible mixture proves a strict lower bound. A nonnegative weighted sum of edge gains bounded strictly by potential increases proves the upper endpoint one per mille higher. The floating-point search only proposes witnesses. If a threshold is exactly attainable, handle equality explicitly or widen the bracket.
* To investigate sign changes, first test a specified alternating sign schedule by applying the same signs to D_i in both the search and checker. For small widths enumerate sign schedules before making claims about arbitrary absolute bias. One alternating schedule alone does not cover all possibilities.
* If optimization slows, reuse witnesses or compute a coarser certified bracket. Preserve failed and unresolved thresholds separately. A shrinking fixed-sign bound alone would still leave oscillating prefix biases to address.

## Reproduce and extend

From this folder, run the following with Python 3.9+, GNU C++17, a POSIX shell, mktemp and diff. Keep assertions enabled.

```sh
(cd data && python3 -B ../code/certify.py)
sh code/check.sh
sh code/check_scales.sh
```

The first command quickly verifies the window certificates conditional on saved bounds. The two scripts rebuild all five checkpoints' numerical checks. The optional discovery run requires NumPy and SciPy and can take several minutes.

```sh
(cd data && python3 -B ../code/windows.py) > trial.jsonl
```

**Research context.** Consult [Chvátal](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1993/93-84.html), [Rao](https://www.arthy.org/kola/kola.php), and the references in the reports. Rao's deeper single-level results are important comparison points. No project result here is claimed to be a record or the first appearance in the literature.
