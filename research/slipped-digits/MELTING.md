# Why frozen pieces melt: an argument for every slip

**Status: draft proof, with one part open:** the last row of the table. [One theory for every slip](EVERY_SLIP.md) shows how the work went on from here. Written by Claude, asked by Parker, 26 December 2026. ChatGPT reviewed the first version, corrected it, and added the proof that chains of neutral steps end. Claude checked that proof. Another Claude session then read everything as a third reader. It found the arguments here sound, and one wrong sentence about [what a frozen piece is](#two-meanings-of-frozen-piece), now corrected. No person has read it yet.

[FROZEN_PIECES.md](FROZEN_PIECES.md) shows for slips 1 to 5 that long frozen pieces melt: the right end loses more runs than the left end gains. Each slip needed its own certificate, with 62 million lines for the right end at slip 5. Here is an argument by hand that covers all slips S ≥ 1 at once, as far as it goes.

| Part | Status |
|---|---|
| The left end gains at most ST + 1 runs in T steps | **[Theorem, draft proof]** for every S |
| Once the right end has lost a run in a step, it loses S or S + 1 runs in every later step | **[Theorem, draft proof]** for every S |
| It cannot lose exactly S too many times in a row | **[Theorem, draft proof]** for every S, by ChatGPT |
| The right end does start to lose runs | **[Finite]** for S = 1 to 6, within 9 steps, and [for S = 7 to 34](NO_ENDLESS_WAIT.md). **For every S** if the first run that is not frozen has the digit 2, by ChatGPT. **Partial** by hand for S ≥ 3. **Open** for every S |

## What starts the melting

Each run depends on two sizes further to the right, S and S + 1 places away. If one of them changes, the run may no longer stay as it is. Here 24 frozen runs (the ice) stand in front of [a row that flips between two states for ever](PAIRS.md#2-what-was-found), for S = 7. One size in that row changes, and the ice begins to melt.

![Two groups of four rows with the same runs. In the first, the block of ice stays in place and gets shorter from the right: 24, 20, 13 and 5 runs. In the second, the ice slides 7 places to the right in each step, and its right end stays almost in the same place.](media/pair_melts_ice.svg)

*Both parts show the same four rows. Whether the digits or the counts are held still is only a matter of view. What depends on what is the same. ([Program](code/melting/pair_pictures.py))*

The open question is whether a row can go on changing for ever without the ice being affected.

## Words

Run i has the digit v_i and the length k_i. In one step it becomes a run with the digit v_i and the length

> 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i],

where [ ] is 1 if the statement is true and 0 if not. Behind it a new run of length 1 with the digit d = k_{i+S+1} is *inserted* if d is neither v_i nor v_{i+1}.

Run i is *frozen* if it becomes itself and nothing is inserted behind it. That means

- (F1) k_i = 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i], and
- (F2) k_{i+S+1} is v_i or v_{i+1}.

A *frozen stretch* is a row of neighbouring frozen runs. A frozen stretch from run a to run b keeps its runs in the next step. The runs a to b − S − 1 are still frozen then, as they see nothing that has changed.

On this page and in [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md) a *frozen piece* is a frozen stretch a to b that cannot be made longer, together with the runs b + 1 to b + S + 1 that it sees. So its ends move as a and b do. Lengths of pieces are counted in frozen runs, b − a + 1.

### Two meanings of "frozen piece"

[FROZEN_PIECES.md](FROZEN_PIECES.md) means something stricter: every window of S + 2 runs must occur in an *endless* frozen row. Here a run only has to stay as it is in *this one step*. An earlier version of this page said that the two are the same. That was wrong, as the third reader found. For S = 1 the first run of `11 22 12` (digit, then length) stays as it is, but no endless frozen row contains these three runs.

| S | Windows whose first run is frozen in one step | Of these, in endless frozen rows | The others: only among the last … frozen runs of a stretch |
|---|---|---|---|
| 1 | 72 | 15 | 5 |
| 2 | 432 | 37 | 8 |
| 3 | 2,592 | 97 | 10 |
| 4 | 15,552 | 244 | 12 |
| 5 | 93,312 | 631 | 14 |

(Found by the third reader, and again by Claude with another program.) So the left ends agree, but the right ends can differ by several runs. Bounds from the two pages must not be mixed. The certificates for S = 1 to 5 use the strict meaning throughout, so they are not affected.

## The left end

> **Theorem.** Let a be the first run of a frozen stretch that keeps at least S + 2 frozen runs. In T steps its left end gains at most ST + 1 runs.

*Proof.* The digits may be any numbers here. Number the places of the new row so that run a stays at place a. Its length and all those up to place a + S are the same as before. Run a − 1 is not frozen.

**If something is inserted behind run a − 1,** it is a run (d, 1) with d = k_{a+S}, and it now stands at place a − 1. The length it sees at distance S + 1 is that at place a + S, which is d. By (F1) its length would have to be at least 2. So it is not frozen, and the gain is 0.

**If not,** then run a − 1 changes its length from k to some k′ ≠ k. Go on to the left, for as long as nothing is inserted.

1. *Runs a − 1 to a − S.* Such a run j sees the places j + S and j + S + 1, which are a or beyond, so they have not changed. If a run (d, 1) is inserted behind j, then it sees d = k_{j+S+1} at distance S + 1, and as above it is not frozen, and the gain ends there. If not, then run j has a new length that was computed from just what it sees now. So it is frozen in the new row, and is gained.
2. *Run j = a − S − 1.* If something is inserted behind it, the gain ends as before. If not, then it sees k′ at distance S, but its new length was computed from k. It is frozen in the new row exactly if v_j is neither k nor k′. For if v_j is one of the two, exactly one of the two lengths matches it.
3. *There is no more.* Let run a − S − 1 be gained, so its digit is neither k nor k′. Let w be the digit of the run to its left in the new row. This run sees k′ at distance S + 1. By (F2) it can only be frozen if w = k′. If it was inserted, then w = k. If it is the run a − S − 2 itself, with nothing inserted behind it, then k was one of its digit and the next one, so again w = k. In both cases w ≠ k′.

So a step gains at most S + 1 runs. After a step that gains S + 1, the length k′ that the next run on the left sees at distance S + 1 is neither its own digit nor the next one. So a new run is inserted behind it, and by the first case the next step gains 0. Put each step that gains S + 1 together with the step after it: the two gain S + 1 ≤ 2S. Only the last step can be left over. So the sum over T steps is at most ST + 1. ∎

The proof uses the S + 2 frozen runs only to know that run a and the lengths at the places a to a + S stay as they are. So it also holds for a shorter stretch, or an empty one, if these are known to stay for another reason (Lemma 2 of [FAST_WAITS.md](FAST_WAITS.md)).

This is the bound that the certificates gave for S = 1 to 5. It cannot be improved: gains of ST + 1 do occur in the tests.

## The right end

Let b be the last run of the frozen stretch, so run b + 1 is not frozen. Number the places of the new row from the left, so that all places up to b stay as they are. Place b + 1 still holds a run with the digit v_{b+1}. Let q > b be the first place at which the new row has another *length* than the old one, or ∞ if there is none. The stretch is taken to be long enough for all runs named below to be in it.

**Lemma.** Let a run i ≤ b be frozen, and let the new row be the same for it but for the length at distance S + 1. Then it is not frozen in the new row.

*Proof.* By (F2) the old and the new length would both have to be v_i or v_{i+1}. As they differ, exactly one of them is v_i, and (F1) fails for the new one. ∎

> **Statement 1.** If q ≤ b + S + 1, the stretch loses exactly b + S + 2 − q runs, and run q − S − 1 is the first that is not frozen.

The runs up to q − S − 2 see nothing new, and for run q − S − 1 ≤ b the lemma applies. ∎

> **Statement 2.** If run b + 1 changes its length, the loss is S + 1. Call this a *good* step. If it does not, a run of length 1 is inserted at place b + 2. If the old length at that place was not 1, the loss is S. Call this a *neutral* step.

This is statement 1 with q = b + 1 and q = b + 2. ∎

> **Statement 3 (no way back).** After a step that loses at least one run, every step is good or neutral.

*Proof.* The step has q ≤ b + S + 1. The first run that is not frozen in the new row is i = q − S − 1 ≤ b. If it changes its length in the next step, that step is good. If not, a run is inserted behind it, so the new length at place q is neither v_i nor v_{i+1}. Its length in the new row was computed with the old length at q, and it comes out the same with the new one. So the old length at q was not v_i either. As run i was frozen before, the old length at q was v_{i+1}, by (F2).

Now look at run i + 1 = q − S ≤ b + 1. It had the length at q at distance S, and that was its own digit. So its length came out as at least 2. Its place lies before q, so this is also the length that stands there now. The run that is inserted behind i has the length 1. So the next step has its first changed length at place i + 1, and it is neutral. It loses S ≥ 1 runs, so the argument can be repeated. ∎

**What follows.** Let at most n neutral steps come in a row. Then in the T steps *after* the first step with a loss, the right end loses at least ST + ⌊T/(n + 1)⌋ runs, for as long as the stretch keeps more than S + 2 frozen runs. The left end gains at most ST + 1. So the stretch melts.

## Neutral steps in a row

Let a neutral step follow a neutral one. The length 1 was inserted at place q, and it is neither v_{q−S} nor v_{q−S−1}. So with digits 1, 2 and 3 these two are 2 and 3 in some order. Moreover v_{q−S} is the old length at q, by the proof of statement 3. Call the place p = q − S a *mark*. So at a mark

> v_p = k_{p+S}, and v_p and v_{p−1} are 2 and 3 in some order.

The next step has q = p, so the next mark is S places further left. A chain of n neutral steps has n − 1 marks p_0, p_1, …, p_{n−2} with p_t = p_0 − tS and p_0 = b + 2 − S.

For S ≥ 2 all this can be read in one frozen row. A neutral step changes nothing at the places up to b + 1, and the next step only needs the runs from b − S + 1 to b, and what they see up to their next mark. So the pieces for successive steps fit together.

> **Theorem.** For every S there is a bound on the number n of neutral steps in a row. For odd S ≥ 7 it is n ≤ 2S − 2, and for even S ≥ 8 it is n ≤ 2S − 7.

The proof was found by ChatGPT in the review of this page. Claude checked it line by line and tested its steps by machine.

*Proof for S = 1.* Here p_0 = b + 1. This run keeps its length, a run is inserted behind it, and the length next to it is its own digit. So its length is 2. The next mark b has v_b = k_{b+1} = 2, and k_b = 2 as well, as v_{b+1} is 3 and is the length at b + 2. A third mark would need v_{b−1} = k_b = 2 = v_b, but neighbours differ. So there are at most two marks, and n ≤ 3.

*Proof for S ≥ 2.* Put e_i = [k_{i+S} = v_i]. By (F2), k_{i+S+1} is either v_i or v_{i+1}, so [k_{i+S+1} = v_i] = 1 − e_{i+1}. So (F1) becomes

> k_i = 2 + e_i − e_{i+1}.

In particular, *two neighbouring frozen runs do not both have the length 3.*

Write the bits e in rows of S + 1, one row for each mark: E_t(d) = e_{p_t − d} for d = 0, …, S. The end of a row is the start of the next one, so E_t(0) = E_t(S) = 1 as long as there is a next mark. Compare a row x = E_{t−1} with the next row y = E_t. Let u_d = v_{p_t − d} be the digits of the second one, and L_d = k_{p_{t−1} − d} the lengths of the first. Then for 1 ≤ d ≤ S

> L_d = 2 + x_d − x_{d−1}, and y_d = [L_d = u_d],

and for d < S the length L_d is u_d or u_{d+1}, by (F2). So if y_d = 0, then u_{d+1} = L_d.

**Column 1 is 0 from row 3 on.** If y_1 = 1, then u_1 = L_1 = 1 + x_1. As u_0 and u_1 are 2 and 3, this gives x_1 = 1, u_1 = 2 and u_0 = 3. So if E_t(1) = 1, then also E_{t−1}(1) = 1, and v_{p_t} = v_{p_{t−1}} = 3. The first is the length at p_{t−1}. So (F1) there says that both p_{t−2} and p_{t−2} + 1 have the length 3. They are neighbours, and frozen for t ≥ 3, a contradiction.

**Column 2 is 0 from row 4 on.** Now L_1 = 1, so u_2 = 1. But L_2 = 2 + x_2 is not 1. For S = 2 this contradicts E_t(S) = 1.

**Column 3 alternates from row 4 on.** Now L_2 = 2, so u_3 = 2, and L_3 = 2 + x_3. So y_3 = 1 − x_3.

**Two columns further.** Let column d − 1 be 0 and let column d alternate, from row R on, with d + 2 ≤ S.

- If x_d = 1, then y_d = 0, so u_{d+1} = L_d = 3. But L_{d+1} = 1 + x_{d+1} ≤ 2. So y_{d+1} = 0.
- If x_d = 0 and x_{d+1} = 0, then y_d = 1, so u_d = L_d = 2. Also L_{d+1} = 2, and u_{d+1} is not u_d. So y_{d+1} = 0.

So column d + 1 is 0 from row R + 2 at the latest. After that, u_{d+2} = L_{d+1} = 2 − x_d and L_{d+2} = 2 + x_{d+2}. So y_{d+2} = 1 exactly if x_d = x_{d+2} = 0. As soon as x_d = 1, both y_d and y_{d+2} are 0, and from then on column d + 2 is the same as column d. So columns d + 1 and d + 2 are again 0 and alternating, from row R + 4 at the latest.

**The end.** For odd S this reaches column S, which would alternate. For even S it reaches column S − 1, and then the first case makes column S equal to 0. But column S is always 1. ∎

*The numbers.* For S ≥ 3 the place p_0 + 1 ≤ b is frozen too. So the first contradiction comes one row earlier, and everything after it as well: for odd d ≥ 3, column d − 1 is 0 and column d alternates from row 2d − 3 on. Now keep only the last columns d to S, and start from a row with a 1 in column d.

- For odd S ≥ 7 take d = S − 2. The number of possible rows goes 2, 1, 0. So row 2S − 4 is impossible, and n ≤ 2S − 2.
- For even S ≥ 8 take d = S − 5. The number goes 16, 4, 3, 0. So row 2S − 9 is impossible, and n ≤ 2S − 7.

**[Finite]** The longest chains, exactly:

| S | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n | 3 | 3 | 4 | 5 | 7 | 7 | 12 | 9 | 16 | 13 | 20 | 17 | 24 | 21 | 28 |

So the bounds of the theorem are reached for S = 7 to 15. *The first version of this table was too large by 1 for S ≥ 2:* it allowed any run at b + 1, but a run there must keep its length while something is inserted behind it. ChatGPT found this too. That the bounds are reached for every larger S is a guess.

## The wait at the start

As long as q ≥ b + S + 2, a step loses nothing. Call a row of such steps a *wait*.

**If q ≥ b + S + 3, the wait ends with this step.** The run (d, 1) inserted behind run b + 1 has d = k_{b+S+2}, and that length does not change. So run b + 1 is frozen now, a gain of 1. The run (d, 1) at place b + 2 sees d at distance S, so its length changes. The next step is good.

**So q = b + S + 2 at every step of a wait except possibly the last.** Count the places from run b + 1 = place 0, and let v be its digit. At step t a run with the digit d_t is inserted behind it, where d_t is the length at place S + 1. The run inserted one step before now stands at place 1. So d_t is neither v nor d_{t−1}. With digits 1, 2 and 3, d_t alternates between the other two, a < b. The lengths at the places 0 to S do not change.

**[Finite]** The longest possible waits, exactly:

| S | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Steps | 6 | 5 | 5 | 7 | 8 | 8 |

So for S = 1 to 6 the right end always begins to lose runs within 9 steps, and frozen stretches melt, without the large certificates. For S = 6 this is new: FROZEN_PIECES.md stops at slip 5. In 457 steps the left end gains at most 6 · 457 + 1 = 2743 runs. The right end can wait 8 steps, with a gain of at most 1 that the first loss makes up for, and then loses at least 6 · 448 + 448/8 = 2744. The rest of the proof for slip 6 is in [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md#proof-of-the-theorem).

> **Partial result, for every S ≥ 3.** If nothing is inserted behind the places 1 to S + 1, there are at most S + 4 steps in a row that insert a run behind place 0 and leave the lengths at the places 0 to S as they are.

*Proof.* Suppose there are S + 5 such steps, 0 to S + 4. Let λ_m(t) be the length at place m before step t. Look at the three times t = S + 2, S + 3 and S + 4. For j ≤ S + 2 the run at place j has come from place 1 one place at a time, so its digit is d_{t−j}. For j ≤ S + 2,

> λ_{j+1}(t + 1) = 1 + [λ_{j+S}(t) = d_{t−j}] + [λ_{j+S+1}(t) = d_{t−j}],  (∗)

and for j ≤ S + 1 the length λ_{j+S+1}(t) is a or b, as nothing is inserted there.

1. *The places S + 1 to 2S alternate between a and b.* For S + 1 this is d_t itself. Let it be true for place j + S, with 1 ≤ j ≤ S − 1. Then the first bracket in (∗) is the same at all three times. So is the left side, a place up to S. So the second bracket is too, and place j + S + 1 alternates.
2. *j = S,* at the first two times, as in the rest. The left side is d_{t+1}, and the first bracket is a constant c. So a = 1 + c and b = 2 + c, and place 2S + 1 has the length d_{t−S} exactly if d_{t+1} = b.
3. *j = S + 1.* As d_{t−S−1} is the other one of the two values, the first bracket is now 1 exactly if d_t = b. The left side alternates, by 1. If it were d_{t+1}, then for d_t = a it would be b = 2 + c ≤ 2, so c = 0, and for d_t = b it would be a = 1, but it is at least 2. So it is d_t, and in both cases the second bracket is c.
4. *j = S + 2.* So the first bracket is always 1 − c, as d_{t−S−2} is again the other value. The left side alternates by 1, as S + 3 ≤ 2S. It takes the values 1 + c and 2 + c. So the second bracket would have to be both 2c − 1 and 2c. For c = 0 the first is −1, and for c = 1 the second is 2. That is a contradiction. ∎

The first version said only that such a wait cannot last for ever, and it needed one place more. The bound S + 4 is from ChatGPT's review. If runs are inserted behind the places 1 to S + 1, the digits there no longer simply alternate, and the argument does not apply. The exact search for S = 1 to 6 allows such insertions.

## What is missing

For S = 1 to 34 nothing is missing any more: see [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md). For larger S it is **the wait at the start,** with insertions behind the places 1 to S + 1. One needs that it always ends. For every S this is known if the run at place 0 has the digit 2. The digits 1 and 3 are open. If it does, there is a bound for each S, by taking limits of rows.

The other thing that was missing, facts 1 and 2 of FROZEN_PIECES.md for every slip, now has a [draft proof](EVERY_SLIP_FACTS.md). So with the wait, every circle of 1s, 2s and 3s without longer runs should follow a recurrence, for every slip.

## The checks

- [neutral.cpp](code/melting/neutral.cpp) makes the table of chains for S = 2 to 15. [neutral_second.py](code/melting/neutral_second.py) does S = 2 to 9 in another way, and then runs real rows that reach the bound. [neutral_proof.py](code/melting/neutral_proof.py) tests the claims about the columns, and the last step of the proof.
- [wait.cpp](code/melting/wait.cpp) finds the longest waits for S = 1 to 5 by trying all rows, run by run. [wait_second.cpp](code/melting/wait_second.cpp), by ChatGPT, does S = 1 to 6. For S = 6, [wait_parallel.cpp](code/melting/wait_parallel.cpp) also rules out 9 steps. Both programs count 1,302,764,235 cases there.
- **[Empirical]** [left_test.cpp](code/melting/left_test.cpp): 164 million steps at left ends, for ten slips from 1 to 12, partly with digits up to 5. No step gained more than S + 1, none gained anything after one that gained S + 1, and the total was never more than ST + 1.
- **[Empirical]** [right_test.cpp](code/melting/right_test.cpp): 1.8 million rows for nine slips from 1 to 13, 14 steps each. The loss was always as in statements 1 to 3.

CI runs `slipped-digits-melting-neutral` (up to S = 14), `slipped-digits-melting-neutral-second`, `slipped-digits-melting-neutral-proof` and `slipped-digits-melting-wait` (up to S = 4). The slow checks are `slipped-digits-melting-tests`, `slipped-digits-melting-neutral-15`, `slipped-digits-melting-wait-5` and `slipped-digits-melting-wait-6`. The outputs are in [data/melting.txt](data/melting.txt).

[Back to slipped look-and-say](README.md)
