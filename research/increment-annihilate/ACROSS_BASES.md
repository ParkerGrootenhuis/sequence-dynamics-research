# Balance: what the evidence says about boundedness

**Summary.** The base-10 question is still open. Two exact clocks create one register every 90 steps, and collisions must remove one just as often. We can prove the bookkeeping and the structure at the right end. We cannot prove that the balance lasts. Smaller bases suggest how it ends: after a long chaotic wander, the word suddenly locks into a regular cycle. The wait grows so fast with the base that a base-10 lock-in is probably beyond any computation.

Labels follow the [conventions](../../CONVENTIONS.md). Registers and wraps (collisions) are defined in the [collision law](COLLISION_LAW.md).

## 1. The balance

**Theorem.** While neither end is erased, a register is born at the left every b−1 steps and one leaves at the right every b steps. The net gain is exactly one per b(b−1) steps, and each wrap removes one. ([Collision law](COLLISION_LAW.md), section 2.)

It follows that:

* The length is bounded exactly when wraps keep up with one per b(b−1) steps, to within a constant.
* A cycle whose ends are never erased has a period P divisible by b(b−1), with exactly P/(b(b−1)) wraps. The multiples are 42, 56, 72 and 90 in bases 7, 8, 9 and 10.

## 2. How the smaller bases end

A seed is a starting word. "All settle" means every tested seed reached a cycle or the empty word.

| Base | Seeds tested | Outcome |
|---:|---|---|
| 2, 3, 4, 5, 6 | Every word up to 18, 12, 10, 8, 7 digits | **Finite.** All settle |
| 7 | Every word up to 4 digits (2,800), and 200 random words of 10 to 1,000 digits | **Finite.** All settle, after tens of millions of steps in the slowest cases |
| 8 | Every word up to 4 digits (4,680), in 872 groups that merge early | **Finite.** 127 groups die, 8 enter small cycles within 2×10⁷ steps, 56 lock in later, 681 are open at 10¹⁰ steps |
| 9 | Every word up to 3 digits (819) | **Finite.** 542 open at 10⁶ steps |
| 10 | Every word up to 4 digits (11,110), in 2,123 groups | **Finite.** 184 groups die within 3 steps, 2 enter cycles within 17 steps, 1,937 are open at 2×10⁷ steps |

The seed matters. Bases 7, 8 and 9 cycle quickly from the seed 1, which is why the [base comparison](BASES.md) lists them as periodic. Most other seeds in bases 8 and 9 behave like base 10. **The open question already begins at base 8.**

**Empirical.** One random word of 30,000 digits was run in each base from 3 to 12. After a brief rise every one shrank to the usual size for its base, or was still shrinking at step 32,000.

## 3. Lock-in

Nearly all long-running seeds end in one of two ways. A few in base 7 instead fall into small cycles with end erasures, of period 48 to 192.

* **Lock-in.** The chaos stops and the word becomes a regular cycle. Neither end is erased.
* **Return.** Ends are erased, the word shrinks to a few digits and repeats its whole wander. Base 6 has period 16,251. Base 7 has 1,751,400 and 21,290,166, and one of 1,963,956.

**Finite.** The 56 base-8 lock-ins, from 737 seeds run to 10¹⁰ steps:

| Period | 224 | 448 | 896 | 1,792 | 3,584 | 7,168 | 14,336 | 17,920 | 21,504 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Divided by 56 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 320 | 384 |
| Seeds | 1 | 2 | 2 | 7 | 31 | 9 | 2 | 1 | 1 |

All 56 cycles are different, and none erases an end. Since no two seeds share a cycle, base 8 probably has at least several hundred. In 54 of 56 the multiple of 56 is a power of two. Base 7 behaves the same way, with 672 = 42·16 and 1,344 = 42·32 the most common.

**Heuristic.** The powers of two suggest that the Pascal clocks of the two ends (section 5, and section 8 of the collision law) take over the whole word. This has not been proved, and the factors 3 and 5 are unexplained.

**Finite.** Base 10 has a cycle of this type: 3184 has period 360 = 90·4, entered from the seed 053 at step 17. There is also a cycle of period 144 through 3131 with end erasures.

## 4. How long is the wait?

| Base | Lock-ins | Average wandering per lock-in |
|---:|---:|---:|
| 7 | 31 | about 2.3×10⁷ steps |
| 8 | 56 | about 1.3×10¹¹ steps |

**Empirical.** The averages divide total steps wandered by lock-ins, and assume a constant rate. The base-8 timings fit that only roughly: 9 lock-ins fell between 5.4×10⁸ and 1.07×10⁹ steps, where about 3.5 were expected (p ≈ 0.01). Counting error alone gives a range of about 1.0 to 1.7×10¹¹. The base-7 figure comes from seeds of up to 3 digits stopped at 3×10⁷ steps, with starting words merged when they meet early.

**Heuristic.** The step from base 7 to 8 is a factor of about 5,500. If the same factor applied twice more, base 10 would need about 4×10¹⁸ steps, roughly 200 years at 1.4 seconds per 10⁹. This extrapolates from two points and should not be relied on. It says only that waiting for a base-10 lock-in is probably hopeless, not that one must occur.

## 5. The left front

The [original report](REPORT.md) found that the first digits repeat every 5,760 steps although the middle is chaotic. The reason is that nothing from the middle can catch the left edge.

**Theorem.** Use the firing rows of the [collision recursion](COLLISIONS.md), F_(j+1)(z) = F_j(z) + F_j(z+1) modulo two. Measure position from the left edge, which moves one site left per row. While no wrap has its left survivor within the first L ≥ 2 sites, the first L entries of the rows repeat with period exactly 2^⌈log₂ L⌉ rows. One row in this moving frame is b−1 steps.

*Proof.* Put G_j(u) = F_j(e−j+u), where e−j is the leftmost firing site of row j. Then G_(j+1)(u) = G_j(u) + G_j(u−1). As a polynomial in Y this is multiplication by 1+Y modulo Y^L, so entries depend only on entries closer to the edge. Since (1+Y)^(2^k) = 1+Y^(2^k), the rows return after 2^k ≥ L rows. The edge entry G_j(0) is always 1, so no smaller power of two works. A site moves left one place per row, and z fires at z+jb, so the same u recurs every b−1 steps. A wrap changes only entries beyond its left survivor. ∎

**Finite.** For the digits themselves the period in base 10 is 9·2^⌈log₂ L⌉ steps. The labels (digit minus time, modulo 10) need a further factor of 5. This gives the reported 720, 1,440, 2,880 and 5,760. Over 2×10⁷ steps the digit version held for every window of up to 64 sites. Larger windows need one extra site of margin and a settling time after each wrap: 10 steps for 128 sites (about 2×10⁷ windows), 40 steps for 256 sites (about 10⁷ windows). Those margins were found by increasing them until the exceptions vanished, so they are fitted, not derived.

**Finite.** In 2×10⁸ steps no wrap came within 65 sites of the left edge after step 2,333. The nearest after step 10⁵ was at 96 sites. Toward the edge, wraps become about five times rarer per 10 sites.

This explains why erasure of the left end is rare. It does not prove that it never happens.

## 6. Where this leaves the problem

* **Known.** The rule between collisions, the effect of a collision, the exact balance, and the clocks at both ends.
* **Likely.** Base 10 is bounded and eventually periodic. Lengths show no trend over [13.6 trillion steps](FAST_SOLVER.md), long words shrink, and bases 7 and 8 lock in.
* **Missing.** A proof that long words lose registers fast enough. The chaotic middle must be handled on average, and no method here does that.

If the project is reopened, the best targets are a proof that every base-4 or base-5 word settles, and an explanation of lock-in in base 7, where it can be observed in minutes.

## Reproduction

From this directory, `sh code/across_bases/check.sh` takes a few minutes. It needs GNU C++17 on 64-bit Linux.

To repeat the base-8 search (about an hour for the first two rounds on 15 cores of a Ryzen 7950X3D):

```sh
mkdir -p build/base8
cp code/across_bases/ia.cpp code/across_bases/dedup.cpp code/across_bases/run_search.sh code/across_bases/summary.py data/across_bases/base8_seeds.txt build/base8/
cd build/base8
sh run_search.sh 8 base8_seeds.txt 15
```

It stops with Ctrl+C and resumes with the same command. Later rounds are ten times longer each.

| File | Purpose |
|---|---|
| `ia.cpp` | Solver for bases 4–10 with exact cycle detection. Its stated entry step is an upper bound |
| `run_search.sh`, `summary.py`, `dedup.cpp` | Parallel search, progress summary, merging of seeds |
| `cycles.cpp` | As `ia.cpp`, and also prints a cycle's lengths, end erasures and shortest word |
| `all_seeds.cpp`, `settle.cpp`, `brent.cpp`, `long_words.cpp` | Exhaustive short seeds, base-7 settling, single seeds with the literal rule, long random words |
| `left_front.cpp`, `left_reach.cpp` | Left-front periods with margins, and how near wraps come to the left edge |
| [data/across_bases/](data/across_bases/) | Base-8 seeds, the 56 lock-ins and their cycles, base-7 and base-10 results |

The base-8 search was run on the author's computer. All 56 periods were then recomputed on a second machine with the same solver, and one (seed 5015) with the separate literal program.
