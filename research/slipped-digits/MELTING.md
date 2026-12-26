# Why frozen pieces melt: an argument for every slip

**Status: draft proof in parts, unfinished.** Written by Claude, asked by Parker, 26 December 2026. Not reviewed by anybody yet.

[FROZEN_PIECES.md](FROZEN_PIECES.md) shows for slips 1 to 5 that long frozen pieces melt: the right end loses more runs than the left end gains. Each slip needed its own certificate, with 62 million lines for the right end at slip 5. Here is an argument by hand that covers all slips S ≥ 1 at once, as far as it goes.

| Part | Status |
|---|---|
| The left end gains at most ST + 1 runs in T steps | **[Theorem, draft proof]** for every S |
| Once the right end has lost a run in a step, it loses S or S + 1 runs in every later step | **[Theorem, draft proof]** for every S |
| It cannot lose exactly S too many times in a row | **[Finite]** for S = 1 to 15. **Open** for every S |
| The right end does start to lose runs | **[Finite]** for S = 1 to 5, within 9 steps. **Partial** by hand for S ≥ 3. Open for every S |

## Words

Run i has the digit v_i and the length k_i. In one step it becomes a run with the digit v_i and the length

> 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i],

where [ ] is 1 if the statement is true and 0 if not. Behind it a new run of length 1 with the digit d = k_{i+S+1} is *inserted* if d is neither v_i nor v_{i+1}.

Run i is *frozen* if it becomes itself and nothing is inserted behind it. That means

- (F1) k_i = 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i], and
- (F2) k_{i+S+1} is v_i or v_{i+1}.

A *frozen stretch* is a row of neighbouring frozen runs. A frozen stretch from run a to run b keeps its runs in the next step. The runs a to b − S − 1 are still frozen then, as they see nothing that has changed. A frozen piece in the sense of FROZEN_PIECES.md is a frozen stretch with S + 1 more runs at its right end. So its right end moves as b does.

## The left end

> **Theorem.** Let a be the first run of a frozen stretch that keeps at least S + 2 frozen runs. In T steps its left end gains at most ST + 1 runs.

*Proof.* The digits may be any numbers here. Number the places of the new row so that run a stays at place a. Its length and all those up to place a + S are the same as before. Run a − 1 is not frozen.

**If something is inserted behind run a − 1,** it is a run (d, 1) with d = k_{a+S}, and it now stands at place a − 1. The length it sees at distance S + 1 is that at place a + S, which is d. By (F1) its length would have to be at least 2. So it is not frozen, and the gain is 0.

**If not,** then run a − 1 changes its length from k to some k′ ≠ k. Go on to the left, for as long as nothing is inserted.

1. *Runs a − 1 to a − S.* Such a run j sees the places j + S and j + S + 1, which are a or beyond, so they have not changed. Its new length was computed from just these. So it is frozen in the new row, and is gained. If a run (d, 1) is inserted behind j, then it sees d = k_{j+S+1} at distance S + 1, and as above it is not frozen, and the gain ends there.
2. *Run j = a − S − 1.* If something is inserted behind it, the gain ends as before. If not, then it sees k′ at distance S, but its new length was computed from k. It is frozen in the new row exactly if v_j is neither k nor k′. For if v_j is one of the two, exactly one of the two lengths matches it.
3. *There is no more.* Let run a − S − 1 be gained, so its digit is neither k nor k′. Let w be the digit of the run to its left in the new row. This run sees k′ at distance S + 1. By (F2) it can only be frozen if w = k′. If it was inserted, then w = k. If it is the run a − S − 2 itself, with nothing inserted behind it, then k was one of its digit and the next one, so again w = k. In both cases w ≠ k′.

So a step gains at most S + 1 runs. After a step that gains S + 1, the length k′ that the next run on the left sees at distance S + 1 is neither its own digit nor the next one. So a new run is inserted behind it, and by the first case the next step gains 0. As S + 1 + 0 ≤ 2S, the sum over T steps is at most ST + 1. ∎

This is the bound that the certificates gave for S = 1 to 5. It cannot be improved: gains of ST + 1 do occur in the tests.

## The right end

Let b be the last run of the frozen stretch, so run b + 1 is not frozen. Number the places of the new row from the left, so that all places up to b stay as they are. Place b + 1 still holds a run with the digit v_{b+1}. Let q > b be the first place at which the new row has another *length* than the old one.

**Lemma.** Let a run i ≤ b be frozen, and let the new row be the same for it but for the length at distance S + 1. Then it is not frozen in the new row.

*Proof.* By (F2) the old and the new length would both have to be v_i or v_{i+1}. As they differ, exactly one of them is v_i, and (F1) fails for the new one. ∎

> **Statement 1.** If q ≤ b + S + 1, the stretch loses exactly b + S + 2 − q runs, and run q − S − 1 is the first that is not frozen.

The runs up to q − S − 2 see nothing new, and for run q − S − 1 ≤ b the lemma applies. ∎

> **Statement 2.** If run b + 1 changes its length, the loss is S + 1. Call this a *good* step. If it does not, a run of length 1 is inserted at place b + 2. If the old length at that place was not 1, the loss is S. Call this a *neutral* step.

This is statement 1 with q = b + 1 and q = b + 2. ∎

> **Statement 3 (no way back).** After a step that loses at least one run, every step is good or neutral.

*Proof.* The step has q ≤ b + S + 1. The first run that is not frozen in the new row is i = q − S − 1 ≤ b. If it changes its length in the next step, that step is good. If not, a run is inserted behind it, so the new length at place q is neither v_i nor v_{i+1}. Its length in the new row was computed with the old length at q, and it comes out the same with the new one. So the old length at q was not v_i either. As run i was frozen before, the old length at q was v_{i+1}, by (F2).

Now look at run i + 1 = q − S ≤ b + 1. It had the length at q at distance S, and that was its own digit. So its length came out as at least 2. Its place lies before q, so this is also the length that stands there now. The run that is inserted behind i has the length 1. So the next step has its first changed length at place i + 1, and it is neutral. It loses S ≥ 1 runs, so the argument can be repeated. ∎

**What follows.** If at most n neutral steps can come in a row, then from the first loss on, T steps lose at least ST + ⌊T/(n + 1)⌋ runs. The left end gains at most ST + 1. So the stretch melts.

## Neutral steps in a row

Let a neutral step follow a neutral one. The length 1 was inserted at place q, and it is neither v_{q−S} nor v_{q−S−1}. So with digits 1, 2 and 3 these two are 2 and 3 in some order. Moreover v_{q−S} is the old length at q, by the proof of statement 3. The next step has q − S in place of q. All these places lie in the old frozen row. So N + 1 neutral steps in a row need a frozen row in which, for N places q′ at distance S from each other,

> v_{q′} = k_{q′+S}, and v_{q′} and v_{q′−1} are 2 and 3 in some order.

A frozen row can be built run by run from right to left. A new run depends only on S + 1 lengths and one digit. So for a given S the longest chain can be found exactly.

**[Finite]** At most so many neutral steps can come in a row:

| S | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n | 3 | 4 | 5 | 6 | 8 | 8 | 13 | 10 | 17 | 14 | 21 | 18 | 25 | 22 | 29 |

So for S = 1 to 15 a frozen stretch melts once its right end has begun to lose runs.

**[Empirical]** The table follows n = 2S − 1 for odd S ≥ 7 and n = 2S − 6 for even S ≥ 8. This was read off from S ≤ 13. The values 22 and 29 for S = 14 and 15 were predicted from it before they were computed.

The bound has to grow with S. If one looks only at a few places next to each q′ and forgets that the pieces belong to one row, the chain can go on for ever. So a proof for every S must use that the row closes up after S places.

## The wait at the start

As long as q ≥ b + S + 2, a step loses nothing. Call a row of such steps a *wait*.

**If q ≥ b + S + 3, the wait is over.** The run (d, 1) inserted behind run b + 1 has d = k_{b+S+2}, and that length does not change. So run b + 1 is frozen now, a gain of 1. The run (d, 1) at place b + 2 sees d at distance S, so its length changes. The next step is good.

**So a longer wait has q = b + S + 2 at every step.** Count the places from run b + 1 = place 0, and let v be its digit. At step t a run with the digit d_t is inserted behind it, where d_t is the length at place S + 1. That length changes at every step, and it is never v. So with digits 1, 2 and 3, d_t alternates between the other two, a < b. The lengths at the places 1 to S do not change, and place 1 has the length 1.

**[Finite]** The longest possible waits, exactly:

| S | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Steps | 6 | 5 | 5 | 7 | 8 |

So for S = 1 to 5 the right end always begins to lose runs within 9 steps. Together with the table above, frozen stretches melt for these slips, now without the large certificates.

> **Partial result, for every S ≥ 3.** A wait cannot last for ever if no run is inserted behind the places 1 to S + 2.

*Proof.* Suppose it does. Let λ_m(t) be the length at place m at step t. The run at place j has come from place 1 step by step, so its digit is d_{t−j}, for j ≤ S + 3 and t large. For j ≤ S + 2,

> λ_{j+1}(t + 1) = 1 + [λ_{j+S}(t) = d_{t−j}] + [λ_{j+S+1}(t) = d_{t−j}],  (∗)

and λ_{j+S+1}(t) is a or b, as nothing is inserted.

1. *The places S + 1 to 2S alternate between a and b.* For S + 1 this is d_t itself. Let it be true for place j + S, with 1 ≤ j ≤ S − 1. Then the first bracket in (∗) is the same at every step. So is the left side, a place up to S. So the second bracket is too, and place j + S + 1 alternates.
2. *j = S.* The left side is d_{t+1}, and the first bracket is a constant c. So a = 1 + c and b = 2 + c, and place 2S + 1 has the length d_{t−S} exactly if d_{t+1} = b.
3. *j = S + 1.* As d_{t−S−1} is the other one of the two values, the first bracket is now 1 exactly if d_t = b. The left side alternates, by 1. If it were d_{t+1}, then for d_t = a it would be b = 2 + c ≤ 2, so c = 0, and for d_t = b it would be a = 1, but it is at least 2. So it is d_t, and in both cases the second bracket is c.
4. *j = S + 2.* So the first bracket is always 1 − c, as d_{t−S−2} is again the other value. The left side alternates by 1, as S + 3 ≤ 2S. It takes the values 1 + c and 2 + c. So the second bracket would have to be both 2c − 1 and 2c. For c = 0 the first is −1, and for c = 1 the second is 2. That is a contradiction. ∎

If runs are inserted behind these places too, the digits there no longer simply alternate, and the argument does not apply. The exact search for S = 1 to 5 allows such insertions.

## What is missing1. **Neutral steps for every S.** Show that a chain always ends. The formula suggests about two rounds for each place between q′ and q′ − S.
2. **The wait at the start,** with insertions further to the right. One needs that it always ends. If it does, there is a bound for each S, by taking limits of rows.
3. **Facts 1 and 2** of FROZEN_PIECES.md, which say that long frozen pieces do not appear from nothing. They are checked by computer for S = 1 to 6.

With these three, every circle of 1s, 2s and 3s without longer runs would follow a recurrence, for every slip.

## The checks

- [neutral.cpp](code/melting/neutral.cpp) makes the table for S = 2 to 15. [neutral_second.py](code/melting/neutral_second.py) does S = 1 to 10 in another way: it writes out counts and digits. They agree for S = 2 to 10. The values for S ≥ 11 have one program only.
- **[Empirical]** [left_test.cpp](code/melting/left_test.cpp): 164 million steps at left ends, for ten slips from 1 to 12, partly with digits up to 5. No step gained more than S + 1, none gained anything after one that gained S + 1, and the total was never more than ST + 1.
- **[Empirical]** [right_test.cpp](code/melting/right_test.cpp): 1.8 million rows for nine slips from 1 to 13, 14 steps each. The loss was always as in statements 1 to 3.

CI runs the two table programs as `slipped-digits-melting-neutral` and `slipped-digits-melting-neutral-second`, up to S = 14 and S = 9, and the waits up to S = 4 as `slipped-digits-melting-wait`. The slow checks are `slipped-digits-melting-tests`, `slipped-digits-melting-neutral-15` and `slipped-digits-melting-wait-5`. The outputs are in [data/melting.txt](data/melting.txt).

[Back to slipped look-and-say](README.md)
