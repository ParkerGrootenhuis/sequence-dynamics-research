# The machine under the collisions

**Result.** Increment and annihilate is a shift register in disguise. Read digit x as the monomial X^x over arithmetic modulo two. One generation is multiplication by X in the ring GF(2)[X]/(X^b+X+1). A collision never disturbs this except by an occasional fixed kick. Cutting the word at its ascents gives a second exact description, a short row of b-bit integers that shift, carry to the left, and fuse by XOR.

In the family b=H+2, H=2^m, this proves the fourth and fifth collision formulas, and the first 40 in total. The state after each collision is a fixed finite set of points on a lattice of spacing H. The collision times arrive in bursts that double. Base 10 follows the shared schedule for exactly nine collisions. Its boundedness is still open.

**Convention.** Time zero is [1,0,3]. H=b−2 throughout. A collision is a wrap, the loss of b units of gap charge, as in the [preceding report](COLLISIONS.md). A repeated run is erased one step after it appears.

## Summary

| Label | Statement |
|---|---|
| Theorem | Polynomial law. Holds for every base, every word and every step |
| Theorem | Gap charge equals first digit − last digit + b·(number of ascents), so length is bounded exactly when the number of registers is bounded |
| Theorem | Wrap-free circular words of charge b·2^j have periods dividing 2^j times the order of X. For base 10 that is 2^j·889 = 2^j·7·127 |
| Theorem (computer-assisted) | Collisions 1–9 have the listed times and types for all H=2^m≥8, collisions 10–20 for H≥16, collisions 21–40 for H≥32 |
| Finite | Collisions 41–80 follow quadratics fitted at bases 66, 130 and 258 and confirmed at base 34 |
| Conjecture | Doubling law. In the large-base limit exactly 5·2^(k−4) collisions have occurred by the end of burst k≥5, leaving 11·2^(k−4) registers |
| Theorem | Base 10 right end. While no fusion reaches the last j+1 registers, they repeat with period exactly 2^⌈log₂(10(j+1))⌉ sweeps of ten steps |
| Finite | Fusion disturbances reach register 9 from the right only 5 times in 2×10⁹ steps, and become rarer by a factor of 2 to 6 per register toward the right end |
| Open | Boundedness in base 10 |

## 1. The polynomial law

**Theorem.** For a word w let Φ(w) be the sum of X^x over its digits x, in GF(2)[X]/(X^b+X+1). Then

    Φ(next w) = X · ( Φ(w) + sum of X^d over erased runs of odd length, d the repeated digit ).

*Proof.* A singleton x<b−1 becomes x+1, which multiplies its monomial by X. A singleton b−1 becomes 1,0, contributing X+1=X^b. An erased run of even length contributed zero. A run of odd length contributed X^d, which must be removed. ∎

The position of a digit does not matter. This is a linear feedback shift register with b bits of memory.

**Theorem.** Every run of length at least three is created by a wrap. Two neighbouring survivors with nothing erased between them become equal only as 0,b−1 → 1,1,0, and the next digit is then 0. A longer run therefore needs a bridge between two equal digits, whose gaps sum to a positive multiple of b.

**Finite.** Over 20 million steps in base 10 every odd run was 111. There were 109,987 of them against 222,156 wraps. The kick is then always the same, X² after the step, and about half the wraps deliver one. In the shared family schedule below, collisions 5 to 80 all deliver one.

### What this explains

* **Crystal periods.** Over GF(2), X^10+X+1 = (X³+X+1)(X⁷+X⁵+X⁴+X³+1). The orders of X are 7 and 127. These are the two unexplained elementary periods in section 12 of the [original report](REPORT.md). Crystal A, 18654, has Φ zero in the septic factor. Crystal B, 18, has Φ zero in the cubic factor.
* **Factors of two.** On a circle with charge bk, positions live modulo bk and moving by b is the same as advancing one row. The state is an element of GF(2)[X]/(X^(bk)+(1+X)^k), and without wraps it evolves by multiplication by X. For k=2^j the modulus is (X^b+X+1)^(2^j). In base 10, X has order 889, 1778, 3556, 7112 for k=1,2,4,8 (computed). The pending pairs are determined by the previous step, so the word repeats when the element does, and the period up to rotation divides the order. This proves the period half of the conjecture in section 12 at charges 10·2^j. It does not exclude primitive crystals at other charges. At charge 30 the new factors have orders 3 and 262,143.
* **Short periods in nearby bases.** If b=q=2^m then X^q=X+1, so X^(q²)=X and the order divides b²−1, the period found in the [base comparison](BASES.md). If b=q+1 then X^q=(X+1)/X, a fractional-linear map of order three. If b=q+2 then X^q=(X+1)/X², which is not fractional-linear. **Heuristic.** This is an algebraic reason for the 2^m+2 family being harder.

## 2. The register machine

Cut the word at each strict ascent. For example 2 1 | 9 8 5 | 7 0. Each piece is descending, so it is a subset of {0,…,b−1}, hence a b-bit integer. Keep a second mask D for digits currently doubled and about to vanish.

1. Clear D. Shift every register up by one bit.
2. A bit leaving the top of a register drops the pattern 11 (digits 1 and 0) into its **left** neighbour by XOR, or starts a new register at the left end. If a 1 was already there, digit 1 is marked in D.
3. Two neighbours fuse when the smallest digit of the left one is at least the largest digit of the right one. The alive masks combine by XOR. A digit present in both, or already doubled in either, is marked in D and removed.
4. Drop empty registers.

This is the original rule in different coordinates. An ascent is lost exactly when neighbouring pieces fuse or one disappears.

**Finite.** The machine reproduced the literal word, including doubled digits, with zero mismatches for 1,000,000 steps in each of bases 4–12, 14, 18, 34 and 66, for 20,000,000 steps in base 10, and from random seeds in bases 6 and 10. (My first version cancelled doubled digits one step early and failed about once per ten thousand steps. The D mask is necessary.)

**Theorem.** For every word, the gap charge is first − last + b·(ascents). *Proof.* Each gap is x−y, plus b exactly when x<y. The differences telescope. ∎

With R registers, R = 1+ascents. A register has at most b distinct digits, so the next word has at most 2bR digits. Bounded length and a bounded number of registers are equivalent, with no condition on the ends. Combining this with the charge identity, while neither end is erased,

    R(n) = 2 + floor(n/(b−1)) − floor((n+3)/b) − W(n).

A register is born at the left every b−1 steps. One leaves at the right every b steps. The difference is one per b(b−1) steps, 90 in base 10, and each wrap removes one. **Finite.** This held at every step for 5,000,000 steps in base 10, where R never exceeded 89.

Before a fusion, information passes only leftward. Older registers never see younger ones. This gives a cleaner setting for the one-way barrier observed in section 13 of the original report.

## 3. A collision is a fold

Use the Pascal coordinates of the preceding report. Site z=H−1−k fires at time z+jb, and row j satisfies F_(j+1)=(1+X)F_j. At a collision, sites z−b and z hold equal neighbouring digits.

**Theorem.** Suppose the collision involves row j and exponent k and all gaps are below b once the doubled digits are ignored. Put

    N_i(k') = F_i(k') for k'<k,   N_i(k) = 0,   N_i(k') = F_(i+1)(k'+b) for k'>k,

read at each site's next firing row i. The evolution afterwards is again N_(i+1)=(1+X)N_i until the next collision.

*Proof.* Sites z and z−b fire at the same times, one row apart, so sliding the left part by b sites and one row changes no digit and no firing time. The two colliding digits then occupy one site and are erased. A child crossing the join lands on the same site as before because z−1 and z−1−b differ by b. The restart is an ordinary word with gaps below b, to which the first-contact theorem applies. Dividing by 1+X extends its rows backwards consistently, so one power series describes the whole epoch. ∎

If F_j(k−1)=1 a third 1 arrives at the same moment and the run is 111. This is the kick. Thus **fold, then sometimes kick** is the whole collision law. The configuration can be recovered from the starting word and the list of collision sites and types.

## 4. Every state in the family is a small constellation

**Theorem (computer-assisted).** After collision i≤40, for all H=2^m above the stated threshold,

    F_j = (sum of X^(aH+c) over a fixed finite set of pairs (a,c)) · (1+X)^(j−ρH)

with integer ρ. Neither the pairs nor ρ depend on the base.

| After collision | ρ | Points | Pairs (a,c) |
|---:|---:|---:|---|
| 0 | 0 | 2 | (0,0) (1,−1) |
| 1 | 2 | 4 | (0,0) (1,−2) (2,−3) (2,−2) |
| 2 | 6 | 8 | (0,0) (1,−2) (2,−3) (2,−2) (4,−4) (4,−3) (5,−5) (5,−3) |
| 3 | 6 | 10 | (0,0) (1,−2) (2,−3) (2,−2) (3,−5) (3,−4) (4,−7) (4,−6) (4,−5) (4,−4) |
| 4 | 7 | 12 | (0,0) (1,−2) (1,0) (2,−3) (3,−5) (3,−4) (3,−3) (3,−2) (4,−9) (4,−7) (4,−6) (4,−5) |
| 5, 6, 7, 8 | 15 | 26, 26, 30, 32 | in the data file |
| 9 | 23 | 60 | in the data file |
| 10 | 31 | 94 | in the data file |

So the word after collision 4 in base 1,026 is specified by the same twelve pairs as in base 18. The number of pairs does grow with the collision number. This is compression across bases, not a fixed-size summary valid for all time.

## 5. The collision times

**Theorem (computer-assisted).** T=αH²+βH+γ with the following coefficients.

| Collision | α, β, γ | In terms of b | Run | Holds for |
|---:|---|---|---|---|
| 1 | 2, 2, −2 | 2b²−6b+2 | 11 | H≥8 |
| 2 | 6, 8, −2 | 6b²−16b+6 | 111 | H≥8 |
| 3 | 6, 8, 2 | 6b²−16b+10 | 111 | H≥8 |
| 4 | 7, 7, 1 | 7b²−21b+15 | 11 | H≥8 |
| 5 | 15, 20, −6 | 15b²−40b+14 | 111 | H≥8 |
| 6 | 15, 21, −6 | 15b²−39b+12 | 111 | H≥8 |
| 7 | 15, 22, −5 | 15b²−38b+11 | 111 | H≥8 |
| 8 | 15, 22, 2 | 15b²−38b+18 | 111 | H≥8 |
| 9 | 22, 37, 7 | 22b²−51b+21 | 111 | H≥8 |
| 10 | 31, 43, −8 | 31b²−81b+30 | 111 | H≥16 |
| 11–20 | α=63, β=89…97 | in the data file | 111 | H≥16 |
| 21–40 | α=127, β=182…200 | in the data file | 111 | H≥32 |

For base 6 the first four times are correct by direct simulation. Its fourth run is 111 instead of 11, and the fifth collision, at 228, departs.

### How the proof works

`prove.py` treats all bases at once. A collision needs b consecutive ones in row J starting at exponent k and one further one in the next row. J, k and H are read in binary, lowest bit first. One bit of J multiplies the pattern by 1 or 1+X. Splitting even and odd exponents halves the problem and leaves the same kind of problem with J, k and H halved. A run of ones must survive in both halves. Only finitely many reduced problems occur, 849 for collision 4 and 1,057 for collision 5. A candidate dies once one half is identically zero.

The program closes this set under any number of low zero bits of H, evaluates every survivor at H'=8, and lists all solutions (J,k). It then checks as a statement about quadratics in H that each solution is before the current state, later than the claimed time, or exactly the claimed collision. It therefore proves that nothing else happens first.

`verify_state.py` checks the fold for every H from the threshold to a bound beyond which nothing new can occur. The two rows compared differ from multiples of H by a bounded number of steps. Near a lattice point the bits depend only on (a,c), and between lattice points they repeat with a fixed power-of-two period dividing H. Once the clusters are separated, one H certifies all larger ones. The script also checks that gaps are below b and that neither end is erased.

**Controls.** A time wrong by one, a deleted point, a moved point and an omitted collision are each rejected. Without being told, the program finds the exception for base 10 at collision 10: it reports an earlier collision at 1,744, the literal value.

**Trust.** This is a program-based proof. The checker is about 250 lines of Python with integer arithmetic only. It has not been verified by a proof assistant or by independent software such as Walnut.

## 6. Bursts that double

**Finite.** The collisions cluster just after times (2^k−1)H². The entries below are exact counts.

| Burst k | Leading coefficient | Collisions | Cumulative | Registers left, base 258 |
|---:|---:|---:|---:|---:|
| 4 | 15 | 4 | 8 | 8 |
| 5 | 31 | 1 | 10 | 22 |
| 6 | 63 | 10 | 20 | 44 |
| 7 | 127 | 20 | 40 | 88 |
| 8 | 255 | 40 | 80 | 176 |
| 9 | 511 | 80 | 160 | 351 |
| 10 | 1,023 | 160 | 320 | 700 |

The cumulative column includes isolated collisions between bursts. The last column uses the balance formula. It equals 11·2^(k−4) through k=8, then falls short by 1 and 4. I attribute this to the finite base, because the burst times include terms linear in H. The k=9 and k=10 counts were predicted as 80 and 160 before those runs. The first was confirmed in base 130. In base 130 the k=10 burst had 161. In base 258 it had exactly 160, so I read the extra one as a finite-size effect. In bursts k=6 to 9 the second half begins at βH+γ with β=3·2^(k−1)−2 and γ=2, then β rises by one per collision. This is a zipper: successive neighbouring registers fuse about b steps apart.

**Conjecture.** For each k≥5 and all large enough H, exactly 5·2^(k−4) collisions have occurred by the end of burst k, and 11·2^(k−4) registers remain.

**Heuristic for the powers of two.** (1+X)^(2^kH)=1+X^(2^kH). At such rows the triangle collapses to isolated points with enormous gaps, and gaps are what cause collisions. The next step would be to show that the constellation at the end of burst k+1 is a doubled copy of the one at burst k. I have not found that map.

## 7. What it says about base 10

* Base 10 obeys the shared law for collisions 1–9, through step 1,711. At step 1,744 it leaves. By then the offsets c reach 19 while H is only 8, so the clusters overlap and the lattice picture has no separation of scales.
* **Finite.** Each base leaves later. The last shared collisions are 4, 9 and 20 for bases 6, 10 and 18. Bases 34 and 66 complete the k=8 burst and base 130 completes k=9.
* If the doubling conjecture is right, the shared schedule itself has a **growing** number of registers. Collisions remove only 5/16 of what is born. Boundedness in base 10 would then have to come from what happens after it leaves. No single length bound could hold for every base of the family. A bound that depends on the base is not excluded.
* The clean open question is now: does a row of 10-bit registers, gaining one per 90 steps, always fuse often enough? The polynomial law constrains only the parity of the digit counts. It does not count registers, so it does not settle this.

## 8. The right end of base 10 is a Pascal clock

The [original report](REPORT.md) found that the last digits of the base-10 word repeat with periods 80, 160, 320, 640 and 1,280 steps, a binary-counter hierarchy that stopped at a depth of about 46 digits. This section explains the hierarchy and shows that the depth is not fixed.

**Convention.** Base 10, seed 1 at step 0. Sample the word at steps divisible by ten, called sweeps. Cut it at its ascents as in section 2 and number the registers from the right: register 1 holds the last digit. In the sweep frame no register leaves at the right end. A new one appears at the left once per 90 steps, and fusions remove them.

**Theorem.** Suppose that during a stretch of sweeps the last j+1 registers always update by the linear ten-step rule

    x ← (1+X)·(x + top bit of the register to the right)   modulo X^10,

meaning no fusion reaches them. Then over that stretch they repeat with period exactly 2^⌈log₂(10(j+1))⌉ sweeps.

| Registers from the right | Sites | Period in steps |
|---|---:|---:|
| 1 | 10 | 160 |
| 2–3 | 20–30 | 320 |
| 4–6 | 40–60 | 640 |
| 7–12 | 70–120 | 1,280 |
| 13–25 | 130–250 | 2,560 |
| 26–51 | 260–510 | 5,120 |

*Proof.* List the L=10(j+1) bits of these registers with index 10·(register−1)+(digit), lowest first. One sweep is I+N, where N moves every bit to strictly higher indices. The shift sends index i to i+1, and the incoming top bit from index 10r−1 lands on 10r and 10r+1. Hence N^L=0. Over GF(2), (I+N)^(2^k)=I+N^(2^k), so the map returns to the identity once 2^k≥L. Modulo higher indices, N^m sends index i to i+m. At a sweep the last digit is (step+1) mod 10 = 1, so the state has a bit at index 1, and the linear update keeps it there. Since 10(j+1) is never a power of two, L−2^(k−1)≥2. So N^(2^(k−1)) does not kill that bit, and no smaller power of two is a period. The doubled-digit marks are a function of the previous state and repeat with it. ∎

The period of the whole state doubles exactly when 10(j+1) passes a power of two, at registers 2, 4, 7, 13, 26 and 52. One sweep of a register corresponds to one row of the Pascal recursion in the [preceding report](COLLISIONS.md), so this is (1+X)^(2^k)=1+X^(2^k) once more.

**Finite.** Over 10⁶ sweeps from step 10⁷ the last 11 registers repeated with the predicted periods 16, 32, 32, 64, 64, 64, 128, 128, 128, 128, 128 sweeps. In five stretches where the last 16 registers stayed linear for 1,600 sweeps, registers 12 to 16 gave 128, 256, 256, 256, 256. The jump to 256 at register 13 was predicted before it was measured.

### How deep the chaos reaches

**Finite.** Each sweep from step 10⁵ to 2×10⁹ was classified by the lowest register whose update was not linear.

| Register from the right | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 20 | 25 | 27 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sweeps | 5 | 18 | 104 | 496 | 2,286 | 5,168 | 9,611 | 15,997 | 91,244 | 692,569 | 1,017,428 | 1,005,456 |

Nothing reached registers 1 to 8 after the first five thousand steps. The last disturbance of register 9 was at step 1,155,587,870. From register 26 inwards the counts are nearly flat at about 10⁶, the chaotic middle. Toward the right end they fall by about 1.5 per register at first, and by 4 to 6 per register near registers 10–13.

The pure linear engine, run from the real state with fusions ignored, itself calls for a fusion first at register 22 to 27, in four starting states between steps 10⁷ and 2×10⁹. Over the following 1,024 sweeps the real run agreed with it on the last 19 to 24 registers.

**Consequences.**

* The original depth of about 46 digits is a property of the observation window. The last 11 registers hold 55 digits on average. Over windows of 10⁷ to 10⁸ steps the last 9 or 10 registers are usually untouched, which matches the old measurement. A longer watch gives a shallower periodic region.
* The ten-step map is invertible, so a disturbance is never forgotten. After a deep hit the affected registers repeat again with the same period on a different orbit.
* A period of the whole sequence must reproduce every deep hit. In particular, after the cycle starts, the register-9 disturbances recur with the cycle.

**Open.** Derive the depth law: why the hit rate falls by a factor of about 4 to 6 per register near the right end. Also explain the left front, which repeats every 5,760 steps although its input comes from the chaotic middle.

## What did not work

* Φ alone does not predict collision times. It has 2^10 values in base 10, and very different words share a value.
* Looking for a recurrence using earlier times only. Within a burst consecutive times differ by about b, but isolated collisions such as numbers 4, 9 and 10 need the constellation.
* The minimum number of points roughly triples with each burst (94, 282, 826 after collisions 10, 20, 40), so proving collisions one by one cannot be continued indefinitely.

## Literature

Plain digit incrementing without annihilation is [OEIS A061511](https://oeis.org/A061511). There a(n+10) is the concatenation of a(n) and a(n−1), the same delayed two-term recursion that becomes X^10=X+1 here. A brief search did not find this annihilating rule. Deciding statements about binomial coefficients modulo two with finite automata is established, for example in the Walnut software. The search was brief and no priority claim is made.

## Next checkpoint

1. Compare the constellations after collisions 20, 40 and 80 and find the doubling map. That would prove the burst law for all k at once.
2. Re-check collisions 4 and 5 in Walnut for independent confirmation.
3. In base 10, study the register row as a one-way automaton with fusion. The target is a lower bound on the fusion rate for long rows.
4. Derive the depth law of section 8, and explain the 5,760-step left front.

## Reproduction

From `code/collision_law/`, with GNU C++17 and Python 3, run `sh check.sh` (about a minute). It checks the polynomial law and register machine, the crystal orders, the symbolic states and proofs for collisions 1–10, and the controls. For collisions 1–40, copy `data/collision_law/states.json` next to the scripts and run `python3 prove.py 0 40` (allow about an hour). The thresholds in the printed lines are for single transitions. The table above uses the running maximum.

For section 8, run `sh check.sh` in `code/collision_law/right_end/` (a few minutes). It builds the four programs from the portable solver and reprints the period tables, the pure-engine comparison and the depth histogram.

| File | Purpose |
|---|---|
| `field.cpp`, `gf2.py`, `crystals.py` | Polynomial law, factorisations, crystal periods |
| `registers.cpp`, `flow.cpp` | Register machine and register balance against the literal rule |
| `events.cpp` | Fast register simulation listing time, run type, register index, register count before fusion and digit |
| `chain.py`, `run_chain.py`, `bursts.py` | Fold rule applied to rows, without digit simulation |
| `symbolic.py` | Fits the (a,c) pairs. Its output is only a guess until proved |
| `prove.py`, `verify_state.py`, `controls.py` | Proofs for all H, and negative controls |
| `right_end/rightend.cpp`, `quiet.cpp` | Register periods at the right end, and in quiet stretches |
| `right_end/pure2.cpp`, `depth.cpp` | Linear engine without fusions; depth histogram of disturbances |
