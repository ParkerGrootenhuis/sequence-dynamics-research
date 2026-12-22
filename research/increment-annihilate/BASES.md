# Increment and annihilate — Pascal's triangle and the first return

Start with the single digit 1 at time zero in base b ≥ 2. Erase every maximal run of length at least two in its entirety. Advance every singleton by one, writing 1 followed by 0 on overflow. These changes are simultaneous. There is no extra erasure pass.

## Main result

**Theorem.** Let P be the smallest power of two at least b and put δ=P+1−b. The following hold for seed 1.

| Condition | First cycle entry | Least period |
|---|---:|---:|
| b=P | 2 | b²−1 |
| b<P and δ a power of two | δ(b−1)+2 | b(b−1) |
| All other bases | No repeated state through time (P+2)(b−1) | Later returns possible |

For b<P the state at time (P+2)(b−1) is exactly the three digits [1,0,b−δ]. The theorem only rules out an early repeat in the third case. In particular base 6 eventually cycles.

**Finite check.** A direct simulation tested bases 2 through 129. All 29 predicted short cycles matched, including their first entry times. No other base repeated before its simulation cutoff. The sweep stops at 3b(b−1)+10 steps or length above 12b, whichever comes first, unless a repeat is detected earlier. A separate check compares every sampled row with the algebraic formula through the first return test for bases 3–129.

**Update.** These results are for seed 1. Most other seeds in bases 8 and 9 do not settle quickly. See [balance across bases](ACROSS_BASES.md).

## How to see the triangle

Take a snapshot every b−1 steps. Call the snapshot at time (r+1)(b−1) row r. Write a leading 1, then use positions k=0,1,…, each containing digit −k modulo b when occupied. For 0 ≤ r < b, keep exactly the positions where binomial(r,k) is odd. For instance in base ten the sparse row 8 gives 102, and row 9 gives 10921.

This is ordinary Pascal addition modulo two. In binary, k is a submask of r if each 1 bit of k is a 1 bit of r. Write A(r,k)=1 then, and zero otherwise, including negative indices or k>r. These are the parities of the binomial coefficients because over arithmetic modulo two, (1+x) raised to 2^j equals 1+x^(2^j). Multiplying the factors for the set bits of r selects precisely the submasks.

**Finite example.** A filled circle marks a surviving position after the leading 1. In base 9 the comparison row has only two occupied positions. In base 10 every position in the comparison row survives.

| Base | Row δ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Earlier state | After collapse |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 8 | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● | `101` | `101` |
| 10 | 7 | ● | ● | ● | ● | ● | ● | ● | ● | — | `109876543` | `103` |

## Exact row formula through the first wrap

**Theorem.** For b ≥ 3 and 0 ≤ r ≤ P, concatenate the following pieces in order.

1. A leading 1.
2. The digits −k modulo b for 0 ≤ k < b with A(r,k)=1, in increasing k.
3. An extra pair 11 exactly when A(r−1,b−2) and A(r−1,b−1) both equal 1.
4. The digits −k modulo b for b ≤ k ≤ r with A(r−1,k−1)=1, in increasing k.

The pair in item 3 is waiting to be erased. In this case the ordinary entry at b−1 is absent by Pascal addition. The part beyond the first b positions lags one row.

### Proof of the update

The first row is 10. Freeze position labels within the next block of b−1 steps, giving the leading 1 position −1. At local time t a survivor at position k reads (t−k) modulo b. In the transition arriving at time t=1,…,b−1, the positions k congruent to t modulo b fire. The new 1 lies at k−1 and the 0 at k. If an occupant is already at k−1, the two ones there disappear together on the following step. Within each block of b positions, firings proceed from left to right. A site that receives an extra copy has already had its own opportunity to fire, if any. An initial waiting pair at b−1 disappears on step one, before it could fire.

First perform the update treating distinct positions as distinct labels. We check below that equal digits from different positions never meet during the input states of these steps. The leading position fires on the last step. Relabel old positions by adding one, giving the new leading child position −1. For new positions 1 through b−1 the ordinary occupancy is the exclusive-or of the two preceding occupancies at k−1 and k. If the last firing creates a double at old b−2, it is still visible as the waiting pair at new b−1. New position 0 comes from the old leader. New position b receives exactly the ordinary old b−1 bit, because old b never fires in these steps. Beyond b the same exclusive-or update applies to the delayed row. This proves the formula by Pascal addition, provided there are no other collisions.

### Why the modular digits do not interfere earlier

Set H=P/2, so H<b. At any local time 0 ≤ t ≤ b−2 of a block starting with r<P, the occupied positions lie between −1 and r. Only a gap of b between consecutive distinct occupied positions could create an unintended run. We show all such gaps are smaller than b in the position-based update.

* For r<H, the entire span is at most H.
* For H ≤ r < P and t ≤ H, position H is present since H is a submask of r and no later position has yet fired into it. To its right the span is at most H−1. To its left the span H+1 is safe unless b=H+1. Even in that case there is an intermediate occupant. At t=0 use position 0. At positive t follow the initial consecutive occupied block from 0. If the first missing position is j ≤ t, position j−1 survives. Otherwise the pair at t−1 is still present. These positions lie strictly between −1 and H.
* For t>H and r<P−1 with r≥H, position H−1 has already settled to the bit A(r+1,H)=1. Both spans from there are at most H.
* For t>H and r=P−1 all positions 0 through b−1 were occupied. The moving pair is at t−1. Its distance from −1 is t<b and the remaining right span is at most P−t<b.

Thus the position calculation represents the true evolution through row P. The argument includes the possible waiting pair, which occupies a single position twice. No further continuation of the formula is assumed.

## The collapse and the periods

At row P the ordinary first part is just 10. The waiting pair is present. The delayed part is 0 followed by the descending digits b−1 through b−(δ−1), with no descending digits when δ=1. This follows because P−1 has every low bit set.

**Power of two.** When b=P ≥ 4, row P is 10110. The next two steps give 211 and then the single digit 3, first seen at step 2. Until this return, the leader and at least one other digit survive after the first overflow. In every block before row P, the rightmost position r is present and cannot receive a duplicate from its right. Thus the return to 3 is the first return to that state. Its period is (b+1)(b−1). The earlier singleton digits 1 and 2 never appear during that cycle. For b=2 direct iteration gives 1, 10, 101, 10110, 1011, 101.

**Other bases.** Here 2 ≤ δ ≤ H. One step after row P the state is 2 followed by 1110 and the last δ−2 descending digits starting at b−1. The triple erases. For 2 ≤ t ≤ δ−1 the state consists of t+1 followed by 110 and a descending list of δ−1−t digits starting at b−1. Each next step consumes one more member of the descending list. At t=δ the state is [δ+1,1] if δ<b−1, or [1,0,1] if δ=b−1. Continuing to t=b−1 gives [1,0,b−δ].

Before this endpoint a state beginning in 1 can occur only at a snapshot or at the initial seed, since the leader runs freely. For r<b the snapshot has exactly three digits precisely when r is a power of two. It then reads [1,0,b−r]. For b ≤ r<P the first part includes positions 0 and H, and the nonempty delayed part includes position r. Row P itself has at least five digits. Hence the endpoint occurred earlier exactly when δ is a power of two, and then only at row δ. If the endpoint is new, no earlier repeat is possible by determinism.

When δ is a power of two the distance between the two occurrences is b(b−1). This is the least period because there is no intermediate occurrence. To locate the first cycle entry, compare row δ−1 with row P. The former is 10 followed by δ−1 descending digits starting at b−1. After one step it has 2 followed by 110 and the same remaining descending digits as the later state with 1110. These states differ, but on the second step both runs vanish and the states agree. Thus entry is exactly δ(b−1)+2.

## Why base 10 matters

| Base | P | δ | State after collapse | Outcome |
|---:|---:|---:|---|---|
| 6 | 8 | 3 | 103 at step 50 | New state. Later period 16,251 |
| 9 | 16 | 8 | 101 at step 144 | Matches row 8. Period 72 |
| 10 | 16 | 7 | 103 at step 162 | New state. Later fate open |
| 11 | 16 | 6 | 105 at step 180 | New state despite odd base |
| 13 | 16 | 4 | 109 at step 216 | Matches row 4. Period 156 |

For every base b=2^m+2 with m≥2 the collapse gives 103. This family includes 6, 10, 18 and 34. Its common state gives a controlled starting point for comparing later dynamics. Base 6 shows that missing the first return does not rule out an eventual cycle. Neither the triangle formula nor the finite sweep proves boundedness or unboundedness for base 10.

**Finite.** From seed 1, base 6 enters its long cycle at step 9,177. For base 10 through step 50,000 the last state of length at most three is at step 168. Running base 10 from 103 instead of 1 skips exactly the first 162 steps. A useful next question is how later collisions across gaps of b alter the Pascal update and whether their cumulative effect controls length.

## Verification and context

From this project directory with GNU C++17, Python 3, a POSIX shell, mktemp and diff, run

```sh
sh code/check_bases.sh
```

The [sweep](code/base_scan.cpp) compares complete vectors. In [base_sweep.csv](data/base_sweep.csv), first and period equal to −1 mean no repeat was detected before the cutoff. The [Python verifier](code/verify_bases.py) independently checks the row formulas and extends bases 6 and 10. Keep assertions enabled. To recreate the illustration with Matplotlib, run `python3 -B code/base_diagram.py` from this directory. It writes `Pascal_Return.png` in the working directory.

The [original investigation](REPORT.md) supplies the decimal experiments. Pascal parity is classical. No priority claim is made for the connection derived here.
