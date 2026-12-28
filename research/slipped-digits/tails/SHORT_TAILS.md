# Tails that repeat within 20 runs: no wait at any slip, with one exception

**Status: a draft proof with a large computer part.** By Claude, asked by Parker, 27 December 2026. ChatGPT [read the proof](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/pull/167), found no gap in it, corrected the wording of the theorem and made the program stricter. No person has read it. The method is ChatGPT's, from [FIVE_RUN_TAILS.md](FIVE_RUN_TAILS.md). Here it is made to work for a tail of any repeat length. The page uses the words of [PAIRS.md](../PAIRS.md) and of that page: *pair*, *wait*, *walk*, *event*.

## 1. The result

> **Theorem V.** Take a frozen tail whose shortest period is n ≤ 20 runs, for digits and lengths together, and a slip S ≥ 80 that it is frozen for. Let the two steps make fewer than 2S new runs. Then no walk from this tail has more than S + 20 places, **except perhaps for n = 6 and S = 4 mod 6.**

The *shortest* period matters only for the exception: a tail of 6 runs also repeats every 12.

A tail with n runs is frozen for S if and only if it is for S + n. So the cases fall into classes: n, and S mod n. For n ≤ 20 there are 113 classes with a tail in them, and 1,048 tails up to rotation. The program settles 112 classes, each for infinitely many slips.

> **So no slip has a wait with a tail that repeats within 20 runs, except perhaps for that one class.**

*Proof.* A wait is a pair, and has fewer than 2S new runs by [Theorem T](../PAIRS_PROOFS.md#3-fewer-than-2s-new-runs).

- *S ≥ 82.* As in [FIVE_RUN_TAILS.md](FIVE_RUN_TAILS.md#1-the-result), m ≤ S + 20. By the proof of [Theorem R](../PAIRS_PROOFS.md#2-a-wait-would-need-a-long-changing-part) the frozen lengths at the places m + 1 to S + ⌈S/2⌉ are mirrored between the two rows. These are at least ⌈S/2⌉ − 20 ≥ 21 places, so one more than n at least. So two neighbouring lengths 2 2 are among them, and their mirror image is 1 1 or 3 3. No frozen row has that.
- *S < 82.* The search of [PAIRS.md](../PAIRS.md#2-what-was-found) covers all tails of up to 21 runs for S ≤ 100, and found no wait. ∎

**What it does not say.** A tail at slip S may take up to 2S runs to repeat. Going on to 21, 22, … never ends, and it does not close the open step of [the proof for every slip](../PROOF.md).

## 2. What changes for other repeat lengths

Sections 2 to 4 of [FIVE_RUN_TAILS.md](FIVE_RUN_TAILS.md#2-counting-from-the-first-event) stay as they are, with n for 5 and s = S mod n. Only the following is new.

- **Values of h.** They are all h = −s mod n. The middle goes up to |h| = H, and one value on each side stands for all beyond. The outer values are tested for N + C runs of A, the middle for S + 21. The pairs (C, H) tried are (29, 42), (50, 66) and (75, 92). As H ≥ C, the outer test is no longer than S + 21.
- **N.** It runs in steps of n. For h > 0 it is 2s mod n, and N = 0 is left out: this is g = 2S. So neither row has to wait for the other for ever.
- **Longer memory.** The program keeps the first 70 + 4n digits and lengths of A, and the common part ends at z = −95 − 4n. As before, it stops with an error if it ever needs more, or if a sign is not as claimed.
- **The digits given beyond place S.** ChatGPT's proof uses that at most two insertions are possible at the beginning. For other tails there may be more. Let R be the largest possible number (section 3).

**The three ways to shorten a walk, for any R.** The notation is that of [section 4 there](FIVE_RUN_TAILS.md#4-when-digits-beyond-place-s-are-given). For t < Z the row A reads only the tail, and has at most R insertions. So among (R + 1)(n + 2) places in a row of this part there are n + 2 without an insertion. Leaving out n of them, and keeping the first two, changes neither the place modulo n nor what is allowed at the seam.

- *Large e:* take n from e, as long as e ≥ C + R + n. The test ends at Z + C before and after, E is not used, and at most R + C insertions are needed.
- *Large D:* leave out n runs between the places C + R and D − 1. The first C − 1 digits of E stay, and all lengths that B asks for lie behind and move along.
- *Large N:* leave out n runs between the places D + C and Z. All lengths that B asks for lie in front of them.

So it is enough to try D and N up to C + R + (R + 1)(n + 3) + 2 + n, and e up to C + 2R + 2n. The program goes further where needed, so that h = D + e is still at least H after the cut.

## 3. A row that reads only frozen runs

The method needs one more thing. As long as a row reads only the tail, the number of insertions has to be limited. If not, the set of states would never come back.

Let the row have the digits V of the tail, and let it have r insertions so far. Then the count at run p is the length K of the tail at place p + S + 1 + r. So each insertion moves the reading by one place. As the tail repeats, there are finitely many states: p mod n, r mod n, and whether the last run was inserted. The question is whether they allow a closed walk with an insertion in it.

**[Finite]** They do not, for any tail of up to 39 runs at any slip: 1.7 million tails. (Up to 20 runs with the program below, the rest with a quick one that is not kept here.) The largest number of insertions was 33, for a tail of 39 runs. CI and the manual check cover only the tails of up to 16 and 20 runs.

> **Conjecture.** A row that reads only frozen runs can never insert for ever, whatever the tail.

This would be a statement about *every* tail. It would not close the open step by itself. Three things are known about a proof:

- **Where it stops. [Empirical]** For all 456 tails of up to 17 runs, no endless walk makes an insertion at the shift r = −S − 1. There each run reads *its own* length in the tail.
- **Local rules are not enough.** Look only at the rules between neighbouring runs, and between places S + 1 apart, for a few such steps. Then a row can get past this shift.
- **Counting is not enough.** In a closed walk both the digits and the lengths run through the whole tail a whole number of times. So each pattern of neighbours is seen equally often per round. Together with the local rules this still allows insertions, for all shares that were tried.

So a proof has to use the order of the runs around the tail. (The last two are quick tests, not kept here.) **Later:** ChatGPT proved the conjecture for [two endless kinds of tails](READING_FROZEN_RUNS.md), among them all whose *lengths* repeat within 20 runs.

## 4. The exception: 6 runs, S = 28, 34, 40, …

The two tails here have the digits 121232 with the lengths 122322, and the digits 123232 with the lengths 232212. The walks really get longer: 2S + 8 places at most slips, and a few more at S = 76 and 82 (172 and 179 places). So the argument of section 1 cannot work.

**[Finite]** For S = 28, 34, …, 100 they are still far from a pair. A pair has to use up all its g new runs.

- All walks of more than S + 20 places have g ≥ S + 2.
- No walk at all, long or short, uses up its new runs. The most that was used is 54.

For g = S + 2 it is 13 at every one of these slips, and for g = S + 8 it is 32 from S = 52 on. So for a fixed h the number seems to stop growing, while g grows with S. That alone would not be enough: h may grow with S as well, so one limit for all h is needed. A proof would need the program to remember a second round of reading. That is not done.

## 5. The checks

[short_tails.py](../code/melting/short_tails.py) does all of sections 2 and 3.

- CI runs `slipped-digits-short-tails`: the tails of up to 10 runs, the control, and the count of section 3 up to 16 runs. Of the exception it only checks that a walk is left for h = 8. All tails up to 20 runs are the manual check `slipped-digits-short-tails-all`, about five minutes on 16 cores.
- **The control.** For six classes the longest walk is known from the search. Asked to exclude walks of that length, the program has to fail, and does.
- **A search without the proof** ([pairs_from_tail.cpp](../code/melting/pairs_from_tail.cpp)) for tails of up to 12 runs and S = 80 to 140 agrees: no walk of more than S + 20 places, but for the exception. (For the exception it went to 100.)
- The list of tails was made in two ways. ChatGPT compared the two lists tail by tail: they are the same.
- ChatGPT also ran the program again for the tails of up to 12 runs. The run for 13 to 20 runs was only done by Claude.

## 6. Where to look for a mistake, and what to try

1. Section 2: the three ways to shorten a walk. Is the box large enough in each case, also after more than one cut?
2. Section 2: does anything else in FIVE_RUN_TAILS.md use that n is 5?
3. Section 1: are all tails of up to 20 runs in the list?
4. **To go further:** prove [the conjecture of section 3](READING_FROZEN_RUNS.md), or settle the exception.
5. **Later:** the same holds for tails whose *lengths* repeat within 20 runs, [with any digits](FREE_DIGITS.md), but for three cases.
6. **For all tails at once** one would have to shorten the tail itself, or find a limit that does not depend on n.

[Tails that repeat every five runs](FIVE_RUN_TAILS.md) · [Rows that make each other](../PAIRS.md) · [The proof for every slip](../PROOF.md) · [Slipped look-and-say](../README.md)

[Why these pages are off the main path](README.md)
