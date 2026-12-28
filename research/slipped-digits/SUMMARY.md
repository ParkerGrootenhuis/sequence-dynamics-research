# Slipped look-and-say on a circle: one open question

*A two-page summary for a mathematician. Parker Grootenhuis, with Claude and ChatGPT, December 2026.*

**Please read this first.** Two of the results below, rows 1 and 3 of the table, are [checked in Lean](lean/README.md). The other proofs are drafts. All were written by two AI systems, which also checked each other's work. Another session of one of them then read the steps that hold for all slips, and found no gap in them. Some parts rest on computer searches. Parker has read the proof in one piece, but no mathematician has checked any of it. A reader who finds a mistake would help us as much as one who finds a proof.

## The rule

Conway's look-and-say reads `1121` as "two 1s, one 2, one 1". Here the digit is said late. Let a word stand on a circle, with runs of digits v<sub>1</sub>, v<sub>2</sub>, …, v<sub>N</sub> and lengths k<sub>1</sub>, k<sub>2</sub>, …, k<sub>N</sub>. Fix a whole number S ≥ 0, the *slip*. The next word is

> k<sub>1+S</sub> v<sub>1</sub> k<sub>2+S</sub> v<sub>2</sub> k<sub>3+S</sub> v<sub>3</sub> … k<sub>N+S</sub> v<sub>N</sub> (indices modulo N).

So each digit is written behind the length of the run S places ahead. With S = 0 this is look-and-say on a circle. An example for S = 1:

> 132 → 111312 → 11131132 → 1123111332 → 111233211322 → …

We look at circles of at least two runs, with digits 1, 2 and 3 and no run longer than 3. The rule keeps them so.

**As a rule on runs.** Each run keeps its digit, and gets the new length

> 1 + [k<sub>i+S</sub> = v<sub>i</sub>] + [k<sub>i+S+1</sub> = v<sub>i</sub>],

where [ ] is 1 if the statement is true and 0 if not. If d = k<sub>i+S+1</sub> is neither v<sub>i</sub> nor v<sub>i+1</sub>, a new run of digit d and length 1 appears right behind run i. No run ever disappears. So this is a Lindenmayer system with context, in which a run sees only the S + 1 runs ahead of it.

## The question

For S = 0, Conway's theorem makes the lengths follow a linear recurrence. **Is that so for every slip?**

What is known. Rows 1 and 3 are checked in Lean, row 2 is a draft proof that uses a computer search:

| | Statement | Slips |
|---|---|---|
| 1 | A circle either never changes, like `11331222` for S = 1, or makes a new run at least once in every five steps. [Proof](EVERY_SLIP_FACTS.md), [checked in Lean](lean/README.md) | all S ≥ 1 |
| 2 | The lengths of every circle follow a linear recurrence. One recurrence serves all circles of the same slip. [Proof](NO_ENDLESS_WAIT.md) | S = 1 to 34 |
| 3 | If some circle does *not* follow a recurrence, then for the same slip there are two rows A and B that make each other, as described below. [Proof](PROOF.md), [checked in Lean](lean/README.md) | all whole numbers; for 0 and −1 every circle follows one |

**The two rows.** A row here begins with a run p and goes on for ever to the right. One step makes B from A, and one step makes A from B. In both steps a new run is inserted right behind p, and the lengths of p and of the S runs behind it stay the same. From some place on, both rows are frozen: no step changes anything there. So for S > 34 one question is left:

> **Open question. Is there a slip S with two such rows?**

If the answer is no, every circle follows a recurrence, for every slip. If it is yes, nothing is decided. We know of none. For S ≤ 34 there are none, by the proof of statement 2. All growing circles that we have run for larger slips grow exponentially, by a factor of about 1.265 per step.

## How the proof goes

**Frozen stretches.** Call a run *frozen* if a step leaves it as it is and inserts nothing behind it. By a finite form of statement 1, any long enough row of runs without a long frozen stretch soon makes a new run. So if frozen stretches stay short, the neighbourhood of a run decides its own future, and there are finitely many kinds of neighbourhood. That gives a recurrence.

**They melt.** What if a frozen stretch gets long? In T steps it gains at most ST + 1 runs at its left end. Once its right end has begun to lose runs, it loses at least ST + ⌊T/(n + 1)⌋ of them in T steps, with n depending on S only. So it melts.

![Rows of coloured cells, one row for each step. A long blue block of frozen runs grows at its left end. Its right end stays in place for six steps and then moves left about twice as fast, so the block gets shorter, from 38 runs to 5. Around it are mostly orange, active runs.](media/melting.png)

*A real circle for S = 1, picked because its right end waits for 6 steps, the longest wait for this slip. ([Program](code/melting/melting_picture.py))*

**The wait.** The one gap is the time before the right end begins to lose runs. During such a *wait*, the first run p behind the stretch makes a new run in each step, and the lengths at p and at the S places behind it do not change. If waits are bounded, all is well. For S ≤ 34 a finite search shows that no wait lasts for ever, and so waits are bounded. For every S this is proved if p has the digit 2. For the digits 1 and 3 it is open.

**Endless waits are mostly harmless.** Suppose that p waits for ever, and that every such wait makes more than S + 1 new runs in a step on average. Then a finite neighbourhood of p shows whether it waits for ever. Such a p is a wall: nothing behind it reaches a run before it. So each run can be given a label from a finite list, which stops at a wall and decides the labels five steps later. That gives the recurrence.

**The slow ones lead to the two rows.** If some endless wait makes fewer new runs, take one that makes as few as possible. From some place on it is frozen, and what stands before that place comes back to itself after some steps. By counting new runs, it comes back after two. These are the rows A and B.

## What the two rows would look like

These are draft proofs too, some with a computer. Let g be the number of new runs in the two steps together.

- The first run p has the digit 1 or 3, not 2.
- At most 2S new runs: g ≤ 2S. [More than 12](FEW_INSERTIONS.md) if p has the digit 1, and more than 8 for the digit 3.
- At most (21S² + 35S − 44)/2 runs stand [before the frozen part](SIX_WINDOWS.md). So for each slip a finite search decides it, though not for all slips at once.
- Without the condition that the lengths stay the same, such rows exist, for S = 5, 9, 13, … So a proof has to use that condition. Up to S = 28 [all of them are known](PAIRS.md): five families and four single pairs. What they have in common leads to a guess that would close the gap.

If a circle does not follow a recurrence, there is even a [whole circle](LINEAR_CIRCLE.md) that grows linearly, made of such rows. So it would also be enough to exclude that.

## What would help us

1. **A reason why there are no two such rows**, or an example. A reason why a circle that changes must grow faster than linearly would do as well.
2. **Known results.** Is there a theorem about growth in Lindenmayer systems with one-sided context, or in expanding cellular automata, that applies here? Vitányi showed in 1974 that no algorithm can tell the growth of every system with context. So a proof probably has to use what is special about this rule.
3. **A check of the statements.** The proof is written out [in one piece](PROOF.md), and Lean has checked it. What a person still has to check is that [the statements in Lean](lean/README.md#the-statements) say what is meant.

The [overview page](README.md) has the other results, among them the growth constants for small slips. For S = 1 and 2 these are algebraic numbers of degree 1,757 and 13,697. We found no earlier study of the slips S ≥ 1, but no expert has been asked.

[The proof in one piece](PROOF.md) · [The steps, and how they were found](EVERY_SLIP.md) · [Back to slipped look-and-say](README.md)
