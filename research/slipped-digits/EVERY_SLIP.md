# One theory for every slip

*Where the proof stands, how it came about, and what blocks it. 27 December 2026.*

**Status: a map. Steps 1 to 5 are [checked in Lean](lean/README.md), in the form of PROOF.md. Step 6 is open.** Nothing is proved on this page. [PROOF.md](PROOF.md) has the proof in one piece, and every step below links to the page where it was found. The proofs were written by two AI systems, Claude and ChatGPT, asked by Parker, and checked by them. Parker has read the proof in one piece. **No mathematician has checked any of it.**

## 1. The aim

> **Conjecture.** For every whole number S, the lengths of every circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3, follow a linear recurrence.

For S = 0 this is proved and [checked in Lean](lean/README.md), and follows from [Conway's theorem on a circle](CIRCLE_THEOREM.md) too. For S = 1 to 34 there is a [draft proof](NO_ENDLESS_WAIT.md). Slip −1 − S is slip S [in a mirror](README.md#what-matters-is-the-distance), so negative slips need no work of their own. From here on S ≥ 1.

What would make it *one* theory is that the same argument serves all slips. **It does, except for one step.**

## 2. The chain

Call a run *frozen* if a step leaves it as it is and puts nothing behind it. The right end of a frozen stretch *waits* if the first run behind the stretch gets a new run behind it in every step, while its own length and the next S lengths stay the same.

An *endless wait* is one that never ends. It is *slow* if it makes at most S + 1 new runs in a step on average, from the start on.

| | Step | For | How | Read by |
|---|---|---|---|---|
| 1 | A circle never changes, or it makes a new run at least once in every five steps. [Page](EVERY_SLIP_FACTS.md) | all S ≥ 1 | by hand and a small graph | both AIs, and a third reader; [checked in Lean](lean/README.md) |
| 2 | Long frozen stretches melt: once the right end has begun to lose runs, it loses more than the left end gains. [Page](MELTING.md) | all S ≥ 1 | by hand | both AIs, and a third reader; the form in PROOF.md is [checked in Lean](lean/README.md#proofmd-section-by-section) |
| 3 | If a slip has a slow endless wait, it has one that comes back to itself exactly and ends in a frozen tail. [Page](REPEATING_WAITS.md) | all S ≥ 1 | by hand | both AIs; the form in PROOF.md is [checked in Lean](lean/README.md#proofmd-section-by-section) |
| 4 | Such a wait comes back after *two* steps. So there are two rows A and B that make each other. [Page](TWO_PHASES.md) | all S ≥ 1 | by hand | both AIs, and a third reader; the form in PROOF.md is [checked in Lean](lean/README.md#proofmd-section-by-section) |
| 5 | If a slip has no slow endless wait, one recurrence serves all its circles. [Page](FAST_WAITS.md) | all S ≥ 1 | by hand | both AIs, and a third reader; the form in PROOF.md is [checked in Lean](lean/README.md#proofmd-section-by-section) |
| **6** | **There are no such rows A and B.** | **S = 1 to 34 only** | [computer search](NO_ENDLESS_WAIT.md) | **open for S ≥ 35** |

So if step 6 holds for a slip, that slip has no slow endless wait, by the steps 3 and 4, and then it has the recurrence, by step 5. If step 6 fails, nothing is decided. So step 6 is enough, but perhaps more than is needed.

The third reader is another Claude session. The column is about the separate pages. The proof in one piece has a simpler form of step 5. It was written by Claude and [read by ChatGPT](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/162), which found no gap. In step 6, slip 34 rests on one program only. For S = 1 to 34 the search shows more: no wait lasts for ever at all.

That the right end loses *more* than the left end gains, in step 2, is needed only for *one* recurrence for the whole slip. For a recurrence for each circle a [shorter argument](PROOF.md#7-other-stretches-stay-short) is enough.

**A person should look first** at the [statements in Lean](lean/README.md#the-statements): do they say what is meant? The proof of steps 1 to 5 is checked. No endless wait is known, so the steps 3 to 5 could not be tried as a whole on an example.

### Another way in: a circle that grows linearly

Until 27 December the chain went a longer way, through three results that are not needed any more. They are still draft proofs in their own right, read by both AIs and a third reader:

- A very long wait has another long frozen stretch close behind it, which has waited for long too, and so on. In a long enough chain two waiting runs look alike. [Page](CHAINS_OF_WAITS.md)
- Cut there and close the piece to a circle. So if some circle has no recurrence, there is a circle that grows only *linearly*. [Page](LINEAR_CIRCLE.md)
- Such a circle grows by the same number of runs every two steps. [Page](TWO_PHASES.md)

They say something more: a slip without the recurrence would not only have two rows A and B, but a whole circle made from such rows. So if the two rows cannot be excluded, it would be enough to exclude the circle.

## 3. What blocks it

> **Open.** Is there a slip S ≥ 35 with two rows A and B like this? Each makes the other. Both have the same digit at place 0 and the same lengths at the places 0 to S. Both put a new run right behind place 0. And both end in an endless frozen tail.

Let g be the number of new runs in the two steps together. If there is such a pair, then:

| It must have | Proof |
|---|---|
| the digit 1 or 3 at place 0, not 2 | [by ChatGPT](NO_ENDLESS_WAIT.md#the-digit-2-a-proof-for-every-slip) |
| in A or B a run beyond place S that is not frozen | [Theorem D](REPEATING_WAITS.md) |
| at most 2S new runs: g ≤ 2S | [Theorem M](TWO_PHASES.md). Even [fewer than 2S](PAIRS_PROOFS.md#3-fewer-than-2s-new-runs) |
| more than 12 new runs for the digit 1, more than 8 for the digit 3 | [computer-assisted](FEW_INSERTIONS.md) |
| at most (21S² + 35S − 44)/2 runs that are not in the tail | [computer-assisted](SIX_WINDOWS.md) |

So for each single slip a finite search decides it. [A new one](PAIRS.md) is fast enough for a few slips beyond 34, but not for every slip.

**Why it is hard.**

- *Without new runs the rows are easy to follow.* In long stretches without them they repeat, or they are frozen. Each new run shifts all that comes after it, and with many of them, no order is known.
- *The two ends of the range do not meet.* The number of new runs is excluded up to 12, and allowed up to 2S. We have no lower bound that grows with S.
- *One cannot look at a few places only.* A frozen tail is allowed, and it looks the same as a stretch that would have to be excluded.
- *Rows that nearly do it exist.* For S = 5, 9, 13, … two rows [make each other](REPEATING_WAITS.md#4-such-rows-do-exist-without-the-waiting), and only some of the lengths at the places 1 to S differ. So a proof has to use that these lengths are the same. [All such pairs up to S = 28](PAIRS.md) are known: five families and four single ones.

**A guess.** For S > 17 such rows only repeat their frozen tail from place S on, or earlier. [If that is true](PAIRS.md#4-the-guess), the open step is closed. For large slips even less would do: ChatGPT proved that two rows as in the open question [change over nearly 3S/2 places or more](PAIRS_PROOFS.md#2-a-wait-would-need-a-long-changing-part). For one kind of tail, one that repeats every five runs, it also [proved an exact limit](tails/FIVE_RUN_TAILS.md) at every fifth slip. That excludes a wait there. [With the same method](tails/SHORT_TAILS.md) no slip has a wait whose tail repeats within 20 runs, except perhaps for one kind of tail (a draft proof). It is enough that [the lengths repeat within 20 runs](tails/FREE_DIGITS.md), with three open cases (a draft proof). At slip S a tail can take up to 2S runs to repeat, so this does not close the step.

**What would help.** A proof of that guess. Or a reason why many new runs cannot fit into two such rows, or a way to follow a run across a place where a new run comes in, or a slip with such a pair. Nobody has proved that there is none.

## 4. How it came about

All of this happened in three days, 25 to 27 December 2026.

1. **One slip at a time (25 December).** First [slip 1](FROZEN_PIECES.md): long frozen pieces lose more at one end than they gain at the other. Then slips 2 to 5, each with its own computer certificate. The one for the right end at slip 5 had 62 million lines. It was clear that this would not go on.
2. **All slips at once (26 December).** ChatGPT [used up its usage](EVERY_SLIP_FACTS.md#history) on a proof of step 1 and left two short notes. Claude made a proof from the crumbs, with nine steps in place of five. Later ChatGPT rebuilt its own. The same day step 2 was proved by hand for every slip, and one gap was left: the wait. With the mirror lemma and a search the recurrence went from slip 5 to slip 34.
3. **Fewer waits to exclude (26 December).** Looking at one slip after the other had stopped being useful. ChatGPT excluded the digit 2 for all slips. Then the question itself was made smaller: fast waits do no harm, slow ones [can be taken to repeat](REPEATING_WAITS.md), and only a circle that grows linearly can be in the way.
4. **Two rows (27 December).** ChatGPT proved that everything repeats after two steps. Since then we have squeezed the two rows from both sides: they need [more than a few new runs](FEW_INSERTIONS.md), and [six quiet windows](SIX_WINDOWS.md) limit their size.
5. **One text, and a shorter way (27 December).** Claude wrote the [whole proof in one piece](PROOF.md). The chain had gone through long chains of waits and a circle that grows linearly. Written as one argument, that turned out to be a detour: the results on slow endless waits were already enough.

**Mistakes on the way.** The first version of FAST_WAITS.md claimed something about endless waits that [had no proof](FAST_WAITS.md#history). "Frozen piece" was used [in two meanings](MELTING.md#two-meanings-of-frozen-piece), and the proof for slips up to 34 had to be written again. Both programs of FEW_INSERTIONS.md [had the same mistake](FEW_INSERTIONS.md#7-the-checks). Each was found by another reader. So there may be more.

## 5. What this theory does not give

- **The growth rate or the degree of a slip.** A recurrence would exist, but its size and its growth would still have to be computed for each slip. There is no formula for them. See [SURVIVING_LOOPS.md](SURVIVING_LOOPS.md) for what is known on the degree.
- **That all circles of a slip grow at the same rate.** This has a [draft proof](GROWTH_RATE.md) for S = 1 and 2.
- **Very large slips.** What they tend to is [another question](LARGE_SLIPS.md), with other methods.

[A two-page summary for a mathematician](SUMMARY.md) · [Slipped look-and-say](README.md)
