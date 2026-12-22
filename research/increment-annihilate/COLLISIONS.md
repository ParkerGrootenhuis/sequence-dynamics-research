# From 103 to the next collision

**Result.** There is an event-to-event recursion for increment and annihilate. Between exceptional collisions the system is a shifted Pascal triangle calculation over bits. A row containing a sufficiently long unbroken run predicts when that description needs to be reset. The method retains the current configuration. I do not have a recurrence using only earlier collision times.

**Update.** The [collision law](COLLISION_LAW.md) now proves the fourth and fifth timings conjectured below, from base 10 upward.

**Convention.** Start at the digits [1,0,3] at time zero. Increment singletons in base b, writing 10 on overflow, and erase whole repeated runs simultaneously. Here a collision of interest is a wrap, a loss of b units of gap charge. Ordinary local erasures are handled inside the recurrence. The charge is the sum of (left digit minus right digit) modulo b over adjacent pairs, taking residues in 0,…,b−1. A leading overflow contributes one extra unit. Erasures touching either end are reported separately.

## How to picture the rule

Think of one bit for each possible firing site. A 1 means the digit will overflow there. Copy the pattern, shift the copy one place, then cancel every overlap. For example, starting from one bit, successive rows are 1, 11, 101, 1111, 10001. A longer starting word supplies several such patterns, sometimes starting on different rows. A solid stretch of b ones is the warning sign. One extra bit decides whether the two ends actually meet. At that point read off the new word, erase any exceptional runs by the original rule, and start the calculation again.

In base 10 the first ten wrap steps are 142, 446, 450, 505, 1114, 1122, 1131, 1138, 1711 and 1744. The short gaps make it particularly important to restart the calculation.

## An exact recursive algorithm

**Theorem.** The following rule predicts the first wrap from a nonempty state with nonzero first digit, b≥4, in which the only repeated runs are internal pairs 11 immediately followed by 0. If that condition fails, take one literal update, accounting separately for boundary erasures, and try again. Stop at the empty word. A time horizon is needed if no future collision has yet been established.

**Coordinates.** At the restart, assign each digit x position z congruent to −x modulo b. Use the smallest nonnegative representative for the first digit. Thereafter use the smallest position at least the previous one. A surviving position reads (n−z) modulo b at local time n. At transition n=z+jb it fires, placing a child at z−1 while staying at z. An ordinary equal-position pair disappears together at the next transition. Mark those waiting pairs and omit them from the single-particle occupancy bits.

Temporarily ignore equality between different positions. Until a gap reaches b this is exact. A birth splits a gap or creates a new left edge. An ordinary pair at z−1 disappears with its parent at z still present, so a gap can grow by just one. Simultaneous pair deletions are separated by surviving parents. Consequently the first nonlocal contact is exactly a gap of b, seen in the word as a zero gap and a charge loss of b. Multiple contacts may coincide.

**First block.** Split the occupied positions into blocks ib through ib+b−1. Within each block, bit t means position ib+t. For each adjacent pair of blocks A,B, read the following tests.

* If A has only bit 0, a waiting pair at its last site and B has bit 0, the loss occurs at step 1.
* Otherwise let t be the highest occupied singleton bit of A. For 1≤t≤b−1 a loss occurs at step t+1 if B contains all bits 0 through t. Take the earliest hit across blocks.

Indeed the last singleton in A must be the left endpoint. The right endpoint is the matching position in B. Erasing all intervening sites requires a wave of consecutive firings up to t in B. Each successive site toggles its predecessor, so all the initial bits from 0 through t must equal one. A waiting pair in A is gone before that contact. The step-1 case is the initial wave already waiting to disappear.

For a full block of b steps without earlier contact, positions 1,…,b−1 fire according to their original occupancy. Position 0 fires last according to its bit XOR bit 1. Thus a block x with right neighbour y becomes

    x XOR (x >> 1) XOR (((y XOR (y >> 1)) AND 1) << (b−1)).

Retain a waiting pair at the top bit if its original occupant and the incoming bit are both present. Include an empty block at the left to receive new births. For a partial block h<b use only shifts from bits 1 through h, keeping the pending pair created by the last shift. This is the independent block implementation in predict.py.

**Direct search across blocks.** Choose d at least the largest position. Encode position z by exponent k=d−z. Write F_j for the polynomial of firings at times z+jb, with coefficients modulo two. A singleton initially at z contributes a source monomial at sweep j_z=−floor((z−1)/b), its first strictly positive opportunity. Group these monomials into S_j. Then

    F_j = S_j XOR (1+X) F_(j−1)
    F_j = XOR over r≤j of (1+X)^(j−r) S_r.

Between two opportunities at z the only incoming child is from z+1, one tick after the earlier opportunity. Before the very first opportunity an incoming child is possible at residue zero, and the formula includes it. This proves the recurrence. A power 2^a of 1+X is 1+X^(2^a), so a selected row can be evaluated by shifts and XOR using the binary expansion of j−r.

**Collision test.** After the first b steps a candidate time N=z+jb+1 qualifies precisely when the following conditions hold in the uncorrected process.

1. F_j contains b consecutive ones from position z−b+1 through z, or exponents k through k+b−1.
2. F_(j+1) has a one at z−b, or exponent k+b.

The last two members of the run make the pair just left of z. Each earlier intermediate site is empty after its own update precisely when its bit equals the bit immediately to its right. The second condition supplies the surviving left endpoint. This proves necessity and sufficiency up to the first contact. For N=b+1 the left endpoint's previous opportunity is at time zero, so checking F_(j+1) directly also covers initialization.

Take the earliest candidate across sweeps. Runs are found by doubling the tested span with bitwise ANDs. A row may cover several physical times. If r is the first source row, no firing in row j lies left of −(j−r). Thus no candidate can precede j(b−1)+r+1, giving a stopping bound. The algorithm searches rows, not every digit generation. It does not guarantee a speedup for dense, frequent collisions.

**Reconstruction.** At local time N, position z has settled occupancy given by row floor((N−1−z)/b)+1. This is its next firing bit after accounting for the latest possible incoming child. If N−1−z is divisible by b and the previous row contained both z and z+1, show a waiting pair instead of the cancelled bit. Read occupied positions in increasing order and reduce digits modulo b. The first contact is now visible. Restart on the resulting word. The implementation can reconstruct any time up to the first wrap. Later times require the restart because a run of three ones erases completely, whereas binary addition would leave one.

## Second and third wrap times

**Theorem (computer-assisted).** For b=H+2, H=2^m, m≥2, the first three wrap times from 103 are

    T1 = 2b²−6b+2
    T2 = 6b²−16b+6
    T3 = T2+4.

The first formula and first-collision state are from the [preceding family study](FAMILY_103.md). For completeness, the initial firing polynomial using d=H−1 is (1+X^d)(1+X)^j for j≥0. A virtual firing at position zero and time zero supplies the initial 10 at sites −1 and 0. The third digit occupies site H−1. In the first b ticks the only new sites come from the third digit at tick H−1, the leading digit at tick b−1 and the middle digit at tick b. None creates a gap of b. Before j=H−1 the shifted copies have a gap or touch only at their edges, and at H−1 their overlap cancels. At j=H+l for 0≤l≤H−2 the three pieces are A_l, X^(H−1) A_(l+1), X^(2H−1) A_l, with A_i=(1+X)^i. They are separated until l=H−2. Then a run of H+2 ones starts at exponent H−2. Row 2H−1 has only runs of H−1 and later rows start too late. The contact is at z=1 and N=(2H−2)b+2. The reconstruction rule yields [b−2,1,1] then descending odd digits b−1 through 5.

**Restart one step after T1.** The word is [b−1,1,0] followed by descending even digits b−2 through 6. Put d=2H−2. The singleton sites are 1, b−1, b, b+2,…,2H−2. In the initial partial sweep the positive sites above b fire without contact. Consequently row zero consists of z=1 and the full interval b−1,…,2H−2. Its polynomial is

    P = 1+X+…+X^(H−3)+X^(2H−3).

There are no later sources. The initial partial sweep has no consecutive firing pair, and row zero has no run of length b. For j≥1 the row is

    P A_j = (1+X^(H−2)) A_(j−1) + X^(2H−3) A_j.

**Exclusion of earlier rows.** proof.py certifies that for 1≤j≤4H−2 no interval of H+2 ones exists. Here is how the finite calculation covers unbounded m. For each prospective start k<8H, seek an offset 0≤i≤H+1 where the coefficient is zero. Larger k are beyond the degree. A coefficient of A_j is one precisely when its nonnegative index is a binary submask of j, by the power-of-two identity. Track the signed carries for j−1, H+1−i, k+i, k+i−H+2 and k+i−2H+3 and three running submask flags. For each input bit of j,k keep the set of states obtained by both choices of the i bit. This is existential quantification of i, with all j,k choices retained separately.

Read at least two low zero bits of H. Close the finite state set under any number of additional low zero bits, then read the one bit of H and two upper zero bits. Filter out j=0 and j=4H−1 and force its top bit zero. Now j<4H and k<8H. A zero final carry on H+1−i is exactly the offset constraint. Each index with nonzero carry is negative or too big to contribute. In each of the 1,057 terminal sets a valid offset has XOR zero. The closure contains 328 lower-bit states. This is a finite exhaustive certificate, independent of how many bases were simulated.

**First qualifying run.** Write h=4H−1. Row h is the XOR of two even-index combs shifted by H−2 and an all-ones interval starting at 2H−3. It has one long run from exponent 2H−3 through 4H−1. The earliest qualifying b-bit window ends at exponent 4H−1, followed by a zero. Hence k=3H−2 and z=−H. Rows h+1 and h+2 are widely separated copies of rows 0 and 1. Row j≥4H+2 cannot arrive sooner since the minimum position in row j is at least 1−j. Adding the restart time gives T1+1+hb−H+1=T2.

**Why the third wrap follows four ticks later.** For H≥8 reconstruct the word at local time N=hb−H+1. The row-j interval of exponents starts at 3H−2+(j−1−h)b and has length b. These are all the contributing rows.

| j−h | Exponent interval | Singleton exponents | Waiting pair |
|---:|---|---|---|
| −2 | −8 to H−7 | 0,4,…,H−8 | none |
| −1 | H−6 to 2H−5 | H−4 to 2H−5 | none |
| 0 | 2H−4 to 3H−3 | 2H−3 to 3H−3 | 2H−4 |
| 1 | 3H−2 to 4H−1 | none | 3H−2 |
| 2 | 4H to 5H+1 | 4H, 5H−2 | none |
| 3 | 5H+2 to 6H+3 | 6H−3, 6H−1 | none |

To check the table, substitute into P A_j. In ascending order, A_(4H−4) through A_(4H−1) select multiples of four, residues 0 and 1 modulo four, even indices, and all indices within their degrees. For j=4H+r use A_j=(1+X^(4H)) A_r. Check the two adjacent bits ending at each interval's first exponent in the preceding row for a waiting pair. Lower rows have only negative exponents in their intervals and higher rows start beyond their degrees.

Read from largest exponent down, replacing k by (N−d+k) modulo b. Write D(a) for the descending list b−1 through a. The second wrap word is

    [b−4,b−6,b−3,1,1,1,0] D(2) [1,1,0] D(3) [b−1,b−5,…,9].

For q=1,2,3 ticks later, direct substitution gives

    P_q [1,1,0] D(2+q) [1,1,0] D(3+q) [q,q−1] R_q
    P_1 = [b−3,b−5,b−2]
    P_2 = [b−2,b−4,b−1]
    P_3 = [b−1,b−3,1,0].

Here R_q adds q to each member of [b−5,b−9,…,9], an empty list for b=10. Each pair disappears while the following 0 and b−1 produce a fresh 110. On tick four the final 0 of P_3 supplies another 1 just as the pair vanishes. The new word is

    [1,0,b−2,2,1,1,1,0] D(6) [1,1,0] D(7) [4,3] R_4.

Summing the gaps gives 5b−13 at ticks zero through three and 4b−12 at tick four. With the leading overflow on tick four this is exactly one wrap. For b=6 the direct finite check in small.py gives times 38,126,130 and charges 17,17,17,17,12 from time 126 through 130. This completes the third timing argument.

## Evidence beyond the theorem

| Base | First | Second | Third | Fourth | Fifth |
|---:|---:|---:|---:|---:|---:|
| 6 | 38 | 126 | 130 | 141 | 228 |
| 10 | 142 | 446 | 450 | 505 | 1,114 |
| 18 | 542 | 1,662 | 1,666 | 1,905 | 4,154 |
| 34 | 2,110 | 6,398 | 6,402 | 7,393 | 15,994 |
| 66 | 8,318 | 25,086 | 25,090 | 29,121 | 62,714 |
| 8,194 | 134,234,110 | 402,718,718 | 402,718,722 | 469,819,393 | 1,006,796,794 |

**Finite.** The fourth time matches 7b²−21b+15 in all twelve family bases through 8,194. The fifth matches 15b²−40b+14 in the eleven tested bases starting at 10. At 6 that expression gives 314, while the fifth wrap occurs at 228. 

**Conjecture.** These two formulas continue throughout the indicated families. The largest values are predictions from the exact recursion. The search used a fixed horizon of 20b² per interval and checked formulas only after finding the events.

A promising next step is to apply the same finite-state exclusion to the restart immediately after the third wrap. The descending stretches give geometric sums in the firing polynomial and the tail has spacing four. The main obstacle is excluding every earlier qualifying window when several source rows contribute. Nothing here establishes eventual periodicity or unbounded growth.

## Reproduction

Use Python 3 with assertions enabled. From the project directory run `sh code/collisions/check.sh` to regenerate and compare the outputs in temporary storage. For individual commands below, copy `code/collisions/` to a temporary working directory and run there. Generate reference.txt before using compare.py or comparing the block output.

- `python3 quick.py 10 2000` lists wrap steps, multiplicities, endpoint flags and word lengths.
- `python3 proof.py` verifies the all-base exclusion used for the second wrap. `python3 small.py` checks the first three events by literal simulation in the five smallest family bases.
- `python3 trials.py` reproduces timings.csv. It also checks the reconstructed hit words against the block method through base 66.
- `python3 test.py` compares the block method with literal updates over 2b+1 ticks for words of lengths one through five in bases 4 through 8 with nonzero leading digit and every zero preceded by one.
- `g++ -O3 -std=c++17 reference.cpp -o ref` followed by `./ref > reference.txt` regenerates the literal baseline. Each line gives base, time and multiplicity, with −1 for endpoint deletion. Time zero labels the final word after 500,000 updates.
- `python3 bench.py > stats.txt` and `cmp predicted.txt reference.txt` compare the block predictor with the baseline. All events, multiplicities, endpoint flags and final words agreed across 2.5 million transitions. The columns of stats.txt give base, final length, total wrap units, boundary steps, block iterations and literal reset ticks.
- `python3 compare.py` compares the Pascal search against the same event records. Its columns give base, horizon, event steps including endpoint erasures, and events additionally checked by the selected-time test.

**Finite.** Both recursive implementations matched the literal baseline on all 22,576 recorded event steps. These include 125 endpoint deletions, all in base 6. The remaining 22,451 steps each have one or more wraps. See pascal_checks.txt for the independent Pascal comparison.

| Base | Steps with wraps | Wrap units | Endpoint deletions | Final digit count |
|---:|---:|---:|---:|---:|
| 6 | 16,450 | 16,635 | 125 | 37 |
| 10 | 5,458 | 5,490 | 0 | 380 |
| 18 | 436 | 436 | 0 | 11,363 |
| 34 | 87 | 87 | 0 | 6,107 |
| 66 | 20 | 20 | 0 | 2,411 |
