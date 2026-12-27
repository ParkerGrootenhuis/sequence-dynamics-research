# Slipped look-and-say on a circle: one open question

*A two-page summary for a mathematician. Parker Grootenhuis, with Claude and ChatGPT, December 2026.*

**Please read this first.** The proofs below are drafts. They were written by two AI systems, which also checked each other's work. Another session of one of them then read the steps that hold for all slips, and found no gap in them. Some parts rest on computer searches. No person has checked them. A reader who finds a mistake would help us as much as one who finds a proof.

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

What seems to be true (draft proofs):

| | Statement | Slips |
|---|---|---|
| 1 | A circle either never changes, like `11331222` for S = 1, or makes a new run at least once in every five steps. [Proof](EVERY_SLIP_FACTS.md) | all S ≥ 1 |
| 2 | The lengths of every circle follow a linear recurrence. One recurrence serves all circles of the same slip. [Proof](NO_ENDLESS_WAIT.md) | S = 1 to 34 |
| 3 | If some circle does *not* follow a recurrence, then for the same slip there is a circle that grows linearly: N<sub>t+P</sub> = N<sub>t</sub> + G for all t, with P, G ≥ 1. [Proof](LINEAR_CIRCLE.md). One can even take P = 2. [Proof](TWO_PHASES.md) | all S ≥ 1 |

Here N<sub>t</sub> is the number of runs after t steps. The next word always has the length 2N<sub>t</sub>. So for S > 34 one question is left:

> **Open question. Is there a slip S and a circle whose number of runs grows linearly in this way?**

If the answer is no, every circle follows a recurrence, for every slip. If it is yes, nothing is decided: such a circle follows a recurrence itself. We know of none. For S ≤ 34 there is none, by the proof of statement 2. All growing circles that we have run for larger slips grow exponentially, by a factor of about 1.265 per step.

## How the proof goes

**Frozen stretches.** Call a run *frozen* if a step leaves it as it is and inserts nothing behind it. By a finite form of statement 1, any long enough row of runs without a long frozen stretch soon makes a new run. So if frozen stretches stay short, the neighbourhood of a run decides its own future, and there are finitely many kinds of neighbourhood. That gives a recurrence.

**They melt.** What if a frozen stretch gets long? In T steps it gains at most ST + 1 runs at its left end. Once its right end has begun to lose runs, it loses at least ST + ⌊T/(n + 1)⌋ of them in T steps, with n depending on S only. So it melts.

![Rows of coloured cells, one row for each step. A long blue block of frozen runs grows at its left end. Its right end stays in place for six steps and then moves left about twice as fast, so the block gets shorter, from 38 runs to 5. Around it are mostly orange, active runs.](media/melting.png)

*A real circle for S = 1, picked because its right end waits for 6 steps, the longest wait for this slip. ([Program](code/melting/melting_picture.py))*

**The wait.** The one gap is the time before the right end begins to lose runs. During such a *wait*, the first run p behind the stretch makes a new run in each step, and the lengths at p and at the S places behind it do not change. If waits are bounded, all is well. For S ≤ 34 a finite search shows that no wait lasts for ever, and so waits are bounded. For every S this is proved if p has the digit 2. For the digits 1 and 3 it is open.

**Endless waits are mostly harmless.** If p waits for ever and many runs are inserted close behind it, then a finite neighbourhood of p decides this. So such waits do not spoil the recurrence. Only waits that end, but last as long as one likes, can do that. By an argument with averages (an invariant measure and Birkhoff's theorem), each very long wait has another long frozen stretch at a bounded distance behind it. That one has waited for long too, and so on. A long enough chain of them contains two waiting runs that look alike. Cut there, and close the piece to a circle. It consists of bounded active parts that repeat, with frozen stretches between them that grow. That is the circle in statement 3.

## What a linear circle would look like

- The circle that the proof makes has one or more active parts. Each comes back exactly after P steps, and in fact [after two](TWO_PHASES.md). Behind each stands a frozen stretch, which has grown by some number g of runs in that time.
- These g runs, closed to a circle, are themselves a circle that never changes, for the slip S mod g. By a small search this needs g ≥ 4 and g ≠ 7.
- One active part is probably enough. For S ≤ 11 nearly every possible right end of a frozen stretch can be joined to every kind of left end.
- Counting runs and lengths has given no contradiction so far.

## What would help us

1. **A reason why a circle that changes must grow faster than linearly**, or an example of one that does not.
2. **Known results.** Is there a theorem about growth in Lindenmayer systems with one-sided context, or in expanding cellular automata, that applies here? Vitányi showed in 1974 that no algorithm can tell the growth of every system with context. So a proof probably has to use what is special about this rule.
3. **A check of the proof**, above all of statement 3. It is the newest part, written on 26 and 27 December 2026.

The [overview page](README.md) has the other results, among them the growth constants for small slips. For S = 1 and 2 these are algebraic numbers of degree 1,757 and 13,697. We found no earlier study of the slips S ≥ 1, but no expert has been asked.

[The proof in one piece](PROOF.md), by a shorter way that does not need statement 3 · [The proof step by step, with its history](EVERY_SLIP.md) · [Back to slipped look-and-say](README.md)
