# Increment and annihilate from 103 — When the two Pascal patterns meet

**Rule.** Start from the three digits [1,0,3] at step zero. In base b erase all maximal runs of length at least two and simultaneously increment all singleton digits. The maximum digit becomes [1,0]. Erase newly created runs only on the next step. The five bases are b=H+2 for H a power of two from 4 through 64. The previous [base study](BASES.md) shows that the seed-1 path reaches 103 after 2(b−1)² steps in this family. All times below restart there.

**Update.** The [collision recursion](COLLISIONS.md) now proves the second and third timings conjectured below.

## Result

**Theorem.** For every H=2^m with m≥2 the first loss of a full base of gap charge occurs at

    T = 2b² − 6b + 2 = 2H² + 2H − 2.

At that time the entire state is [b−2,1,1] followed by descending odd digits b−1,b−3,…,5. Two steps later it is [1,0,2,1] followed by b−1,b−3,…,7, with an empty tail for base 6. For example base 10 passes through 811975, 91086 and 102197 at steps 142–144.

**Finite.** The first five losses from literal simulation follow this schedule. The first four columns of event times fit the same formulas for all nine bases tested through 1,026. Only the first formula is proved here.

| Base | First | Second | Third | Fourth | Fifth |
|---:|---:|---:|---:|---:|---:|
| 6 | 38 | 126 | 130 | 141 | 228 |
| 10 | 142 | 446 | 450 | 505 | 1,114 |
| 18 | 542 | 1,662 | 1,666 | 1,905 | 4,154 |
| 34 | 2,110 | 6,398 | 6,402 | 7,393 | 15,994 |
| 66 | 8,318 | 25,086 | 25,090 | 29,121 | 62,714 |

**Conjecture.** The second, third and fourth times are 6b²−16b+6, 6b²−16b+10 and 7b²−21b+15. The fifth fits 15b²−40b+14 for the eight tested family members from 10 through 1,026. At b=6 that expression would give 314. The fifth event is the first failure of these particular shared timing formulas. The raw digit sequences differ much earlier.

## Gap charge and the two clocks

For neighbouring digits x,y take the least nonnegative residue of x−y modulo b. Let C be their sum over the word. Initially C=b−2. One wrap is the loss of b units of this sum after accounting for the contribution of the left end.

**Theorem.** If neither end is erased during the first n transitions, then

    C(n) = b−2 + floor(n/(b−1)) − b W(n),

where W counts wraps with multiplicity. Indeed, joining consecutive survivors across an erased stretch adds the intervening gaps modulo b, losing a nonnegative multiple of b. Incrementing both preserves the gap. When the right survivor overflows, its inserted 1 consumes one unit of the incoming gap and restores it as the gap from 1 to 0. If the incoming gap after bridging is zero, the two original survivors were equal modulo b. The intervening sum was then at least b because distinct surviving runs cannot be adjacent equal digits. The insertion returns b units in that case, so the net loss remains nonnegative. An overflow at the left end adds one unit. This happens every b−1 steps. Boundary erasures require a separate correction and are flagged in the data.

The left digit visits 1 through b−1 in order and the right digit advances modulo b. Any cycle with both ends intact throughout and a nonzero leading digit therefore has period divisible by b(b−1). For b=10 this gives a conditional divisor of 90. The experiment does not prove the ends survive forever. When both ends stay intact, bounded charge and bounded length are equivalent here. Each positive gap is at most b−1. To see the converse, each survivor emits one or two digits, and long equal runs could in principle obscure the bound. Instead use the previous step. Its number of surviving singleton runs is at most its charge plus one. The next length is at most twice this number.

## Proof of the first wrap

Give each digit a permanent integer position z, so that at time n its value is n−z modulo b. The positions at time zero are −1,0,d with d=H−1=b−3. A firing at transition n (arriving at step n) has n=z+jb for some integer j. The old particle becomes 0 and creates a 1 at z−1. First consider an auxiliary process that erases only equal positions and ignores coincidences between distinct positions with the same residue. Positions stay ordered. A duplicate created by a firing vanishes at the following transition. Its parent one position to the right remains. The leftmost position has no neighbour to the left, and its succession of new children extends the span by one every b−1 steps. The rightmost particle has no parent to its right that could duplicate it.

### A Pascal update at firing times

Let F_j(z) indicate a firing of site z at transition z+jb in this auxiliary process. Row zero has ones at 0 and d. The firing at zero is virtual, encoding the initial pair [1,0] at positions −1 and 0. Positive sites up to d have their first firing opportunity in increasing order, so only d fires in that first sweep.

Between two consecutive opportunities at z, there is exactly one chance for z+1 to send a child to z, one tick after the first opportunity. A particle present at both the original site and the incoming birth cancels in a pair, otherwise the one present remains. There is time for deletion before the next opportunity. This yields

    F_(j+1)(z) = F_j(z) XOR F_j(z+1).

Sites further left than −j have no firing in row j, since a new child waits b−1 more steps before firing. Thus in polynomial notation with the coefficient of X^(d−z) representing z, row j is

    (1 + X^d)(1 + X)^j   modulo 2.

This describes firings at staggered times, not one simultaneous snapshot.

### Why a wrap requires b consecutive ones

Before the first gap reaches b, different positions cannot masquerade as equal neighbours. A birth only splits a gap or extends the left edge. A deletion removes a pair at z−1 formed by a firing at z. That parent remains, so a gap can grow by only one. Simultaneous deletions are separated by surviving parents. The first gap reaching b therefore has endpoints z−b and z immediately after the pair at z−1 disappears.

Write N=z+jb for the firing transition. At N+1 the interior positions z−b+1 through z−2 must be empty. Each of them has already received the possible child from its right in sweep j, and any resulting duplicate has been removed by N+1. Their settled occupancies are F_j(k) XOR F_j(k+1). The leftmost interior site has its next firing opportunity exactly at N+1, which preserves its own occupancy. Since F_j(z−1)=F_j(z)=1 made the pair, all b bits from z−b+1 through z must be one. In the initial sweep the lone actual firing at d cannot make a duplicate, so the argument applies after initialization.

### The first long run

Write A_l=(1+X)^l over binary coefficients. For j<H−1 the two copies of A_j are either separated by a zero or touch at j=H−2. In that touching case only even powers occur within each copy, so no run reaches b. At H−1 both copies are full and cancel at their shared endpoint. For j=H+l with 0≤l≤H−2, use (1+X)^H=1+X^H to obtain

    A_l + X^(H−1) A_(l+1) + X^(2H−1) A_l.

For l<H−2 these blocks have intervening zeros and each is shorter than b. At l=H−2 the middle block has H consecutive ones, with one extra on each side from the even powers of the two outer blocks. This gives exactly b consecutive ones at positions −H through 1. Row 2H−1 is two full blocks overlapping and cancelling in the middle, leaving only two runs of H−1. Rows j≥2H cannot beat the predicted time since the earliest possible firing is j(b−1), and its pair would be removed one step later.

The run ending at z=1 fires at N=1+(2H−2)b. Its left neighbour just outside the run at z−b was zero in row j, so it fires in row j+1 at the same N. These two zeros become adjacent ones at N+1=T. The interior is empty by the XOR calculation. This is precisely a gap of b in the auxiliary process and zero in the digit word. Up to that step the updates agree and the charge loses b for the first time.

For completeness, at T the outer right positions larger than 1 have the row j bits at 3,5,…,H−1, since their next sweep has yet to arrive. To the left of 1−b the remaining span starts at −2H. The sites from −2H through −b have settled to row j+2, whose polynomial is (1+X^d)(1+X^(2H)). Only −2H is occupied there. Converting positions to digits gives the state claimed above. Applying the rule twice proves the second state.

## Half a million transitions from the same seed

**Finite.** The means below are over steps 400,001–500,000. Peaks include step zero. All complete states were checked for repetition through the first repeat or step 500,000.

| Base | Peak | Length at 500,000 | Final 100,000 mean | Cycle result |
|---:|---:|---:|---:|---|
| 6 | 76 | 37 | 29.2 | Entry 9,127, period 16,251 |
| 10 | 499 | 380 | 396.1 | No repeat |
| 18 | 11,602 | 11,363 | 10,584.4 | No repeat |
| 34 | 6,259 | 6,107 | 5,222.4 | No repeat |
| 66 | 2,800 | 2,411 | 2,064.8 | No repeat |

Base 6 enters its cycle at step 9,127 with word `315`. Exactly one transition erases a left boundary run and three erase a right boundary run per cycle. The first left erasure occurs at step 15,570, on a prefix 5542105. The two intact clocks would require a multiple of 30, impossible for 16,251. None of the other four bases erases an endpoint in the tested interval.

**Finite.** Charge accounting over the final 100,000 transitions gives a direct comparison.

| Base | Units added | Wraps | Units removed | Net change |
|---:|---:|---:|---:|---:|
| 10 | 11,111 | 1,117 | 11,170 | −59 |
| 18 | 5,882 | 152 | 2,736 | +3,146 |
| 34 | 3,030 | 0 | 0 | +3,030 |
| 66 | 1,539 | 0 | 0 | +1,539 |

**Heuristic.** Base 10 nearly replaces each unit lost in this interval. The other three gain charge. The larger bases also add charge more slowly, so raw lengths at equal time can be misleading. None of this settles eventual growth or periodicity. The base-10 run follows a known segment of the seed-1 orbit. It does not extend the repository's two-billion-step test.

**Next question.** Derive a correction to the Pascal update when two distinct positions a base apart collide. The second and third losses are four steps apart in each tested family member. Proving this would test whether the method can follow more than the first collision. The long-run target is to control cumulative wrap counts and possible boundary erasures.

## Reproduction

Use GNU C++17 with assertions and Python 3. From the project directory, copy `code/family103/` into a temporary directory and run there. The full sweep may take several minutes. The optional plot needs Matplotlib.

```sh
g++ -std=c++17 -O3 run.cpp -o run
g++ -std=c++17 -O3 early.cpp -o early
./run 2> summary.txt
./early > early.csv
python3 audit.py
python3 plot.py
```

run.cpp writes trajectory.csv at 1,000-step intervals and events.csv for selected transitions through 30,000. A boundary step has wrap field −1 and is excluded from the wrap total. A nonzero clock error records a mismatch against the original leading phase, so mismatches can persist after an erasure. The cycle detector stores one step index per 64-bit fingerprint. It replays the orbit and compares the full words at a match, aborting on a false positive. Distinct fingerprints imply distinct states. The independent Python audit uses literal words throughout the base-6 cycle, checks the first-event states for all five bases, and checks the longer timing formulas against early.csv. The program early.cpp reports net losses at the first five events. No claim of priority is made.
