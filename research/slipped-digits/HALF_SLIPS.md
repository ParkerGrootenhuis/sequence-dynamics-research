# Slips between whole numbers

Can the slip be a number such as −½ or ⅓? Yes, on average: give every run its own whole-number slip, and mix two neighbouring whole numbers. The growth then seems to change without jumps, and at some mixtures it is a simple exact number.

![Growth per step against the average slip, for patterned and random mixtures](media/growth_curve.png)

- **Taking turns between slips −1 and 0** (average −½) gives growth **√2 = 1.41421…**, from every start except some whose words stay short.
- The same holds for slips 1 and 2 (average 3/2), and by reflection for −3 and −2 (average −5/2).
- **Which starts are the exceptions is not known**, beyond examples such as 22, which never changes. In 600 random starts none turned up.
- **Coin flips instead of turns** at average −½ give about 1.3722703840, a number with no equation that we know.

The question is Parker Grootenhuis's. The first tests at −½ were made by Claude in another chat; the proofs, programs and measurements here are by Claude (Opus 5.6). A separate Claude session read the proofs and rebuilt the inequalities for −½ and 3/2 with its own program (not those for "count digit count"); it found no gap. No person has reviewed them yet, so they are called draft proofs. No claim of priority is made.

## The rule

Number the runs x = 0, 1, 2, … and give run x a whole-number slip s(x). Write count x at time x and digit x at time x + s(x) + ½, in order of time; ties go in order of x. If every s(x) = S, this is [ordinary slip S](README.md), up to the ends of the word. On a circle the times go round.

- **Patterned:** s(x) = ⌊(x+1)α⌋ − ⌊xα⌋. The slips are the two whole numbers around α, as evenly spread as possible, and their average is α. No extra constant is needed.
- **Random:** each run gets S + 1 with chance α − S, and otherwise S, where S = ⌊α⌋. The choice is made afresh at every step.

For α = −½ the patterned rule writes "digit count" for run 0, "count digit" for run 1, and so on. From 1 it gives 11, 12, 1112, 1312, …

## Results

| Rule | Growth per step | Which starts | Status |
|---|---|---|---|
| α = −½ | √2 | all, on line and circle, except those whose length grows at most in proportion to the step number (such as 22, which never changes) | Theorem, draft proof, computer-assisted |
| α = 3/2 and −5/2 | √2 | all, except those that grow by at most 1.4 per step | Theorem, draft proof, computer-assisted |
| α = 2m − ½, any whole m | √2 | circles made of 1-runs with single other digits between them, such as 13 | Theorem, draft proof |
| Each run writes "count digit count" | √3 | all, with the same exception as for −½ | Theorem, draft proof, computer-assisted |
| Each run writes "digit count digit" | (1 + √13)/2 = 2.30277… | all except 333 | Theorem, draft proof |
| Coin flip at −½ | 1.3722703840 | random starts | Numerical |

The proofs do not say which starts belong to the exceptions. From the start 1, α = −½ does grow by √2 (proved below). [Empirical] For each of −½, 3/2 and −5/2, all 200 random starts (100 lines and 100 circles) grew, by 1.4141 to 1.4144 per step ([data](data/half-slips/many_starts.txt)).

## Why √2: a two-beat rhythm

Take α = 2m − ½. Pair the runs as (0, 1), (2, 3), …; the slips in a pair are 2m − 1 and 2m. Sorting by time shows that the new word is a row of **blocks**

    d₀ c₀ c₁ d₁

where d₀, d₁ are the digits of one pair and c₀, c₁ the counts of the pair m places further on. Neighbouring blocks end and begin with digits of neighbouring runs, which differ. So blocks never merge, and no run in a block is longer than 3.

Call a word **clean** if every second run is a run of 1s and the runs between are single other digits, as in 1113 or 1213. In a clean word every pair is a run of c 1s and one other digit x, always in the same order. Its block is 1 c 1 x, or x 1 c 1 for the other order. Hence:

- a single 1 (c = 1) becomes a run of three 1s;
- a longer run of 1s (c > 1) becomes two single 1s, on both sides of the c.

The new word is clean again. If A is the number of single 1s and B the number of longer 1-runs, then

    A′ = 2B,   B′ = A,

and both double every two steps. On a circle there are no ends, so this is exact, for every m. **That proves the third row of the table.** The words settle into 1313… → 11131113… → 13131313…

## Every start: a score for the irregular spots

A **defect** is a pair of neighbouring runs that are both not 1s, or a run longer than 1 of another digit. A word without defects is clean, up to its ends. Two steps are left: defects must grow more slowly than √2, and then they cannot matter.

**Step 1: defects grow slowly.** [code/half-slips/prove.py](code/half-slips/prove.py) uses a table that gives a score of at least 0 to every stretch of two or three neighbouring runs, and at least 1 to every stretch with a defect. Let F be the sum over the word. For every local situation the program checks, in whole numbers,

    score of the new block ≤ μ × (score of the old stretches it came from) + h(before) − h(after),

where h depends only on the local situation. Added up along the word the h-terms cancel, except at ends, so F′ ≤ μF + C with a constant C.

| Rule | Runs in a stretch | μ | Inequalities checked |
|---|---|---|---|
| −½ | 2 | 1 | 4,006 |
| 3/2 | 3 | 7/5 | 41,683 |
| count digit count | 2 | 1 | 2,147 |

Why finitely many situations are enough:

- *Lengths.* Runs inside a block have length at most 3. (For "count digit count" it is 5: a run can only consist of c, d, c and one count from each neighbour.)
- *Large digits.* After two steps, counts above 3 (or 5) come only from a bounded number of exceptional places, below. A larger digit therefore never equals a count beside it, except there. The program treats all larger digits as one symbol, which may stand next to itself without merging.
- *Exceptional places.* The ends of a line, the seam of a circle with an odd number of runs, and a lone run left over by the pairing touch at most a fixed number of runs, depending on m. So do the runs of length above 3 that arise there. Cut the sum at these places. Each cut costs at most the range of h and a few scores, which goes into C.

So F, and with it the number E of defects, is at most a constant times t when μ = 1, and at most a constant times 1.4ᵗ for 3/2. In the second case this uses 1.4 < √2.

**Step 2: then the growth is √2.** A defect can only spoil the counting A′ = 2B, B′ = A in the few blocks near it: those whose digits, counts, or anything between them touch it. A block is made from the digits of one pair and the counts of another, m pairs away, so this stretch is about |m| pairs long, and each defect touches only a bounded number of blocks. So |A′ − 2B| and |B′ − A| are at most k(E + 1), with k depending on m. Put y = A + √2·B. Then

    y′ = √2·y + e,   |e| ≤ k′(E + 1).

As E grows more slowly than √2ᵗ, the quotient y/√2ᵗ tends to a limit ℓ ≥ 0.

- If ℓ > 0, then y grows like √2ᵗ. Runs of 1s make up half of all runs, up to E + 1, and each word is twice as long as the previous word's number of runs. So the length grows like √2ᵗ too.
- If ℓ = 0, then y is minus the sum of all later errors, e(t)/√2 + e(t+1)/2 + …, so y is at most a constant times E's bound: t for −½, and 1.4ᵗ for 3/2. The same holds for the length. ∎

**For "count digit count"** the same argument works with √3. In a clean word a run of a 1s writes a 1 a, and a single other digit x writes 1 x 1. So a single 1 becomes a run of five 1s, and a longer run of 1s becomes three single 1s: A′ = 3B, B′ = A, and y = A + √3·B.

**−5/2** follows from 3/2 by the reflection below. The proof covers both ways of pairing the runs, since a lone run at the front is one more exceptional place.

**The start 1 at −½ grows.** Its words are clean from the beginning. On a clean line only a lone last run disturbs the count, and it costs at most one: A′ ≥ 2B − 1 and B′ ≥ A. So y′ ≥ √2·y − 1, and y grows for ever once it exceeds 1/(√2 − 1) = 2.42. At step 5, A = 0 and B = 2, so y = 2.83. ∎

## "Digit count digit"

A run of c copies of d writes d c d. Neighbouring runs have different digits, so nothing ever merges, and every run can be followed separately. If c ≠ d it becomes three single symbols, and if c = d one run of length 3. With x for any digit other than 1:

    x → x, x, 1        1 → 111        111 → 1, 1, x

The matrix has the characteristic polynomial (λ − 1)(λ² − λ − 3), and its largest root is (1 + √13)/2. Any of the three kinds leads to the other two. Every other run leads to them within a few steps, except 333, which becomes itself. A run becomes 333 only if it is 333 already, and two such runs cannot be neighbours. So 333 is the only start that does not grow. ∎

## The reflection

**Any slips [Theorem, draft proof].** Writing a word backwards turns the slips s(x) into −1 − s(x), read backwards. *Proof.* Time runs the other way, so a digit that comes s + ½ after its count now comes s + ½ before it, which is −1 − s + ½ after it. ∎

- *Random mixtures:* α and −1 − α therefore follow exactly the same law. In the measurements the two sides differ by 0.0001 (root mean square), which is the noise.
- *Patterned mixtures:* the reflected pattern is the pattern of −1 − α if the number of runs is a multiple of the denominator of α. Otherwise it is shifted. The growth shows no difference beyond the noise (0.0002) [Empirical].

So −½ is its own mirror image. But that is not the reason for √2, since 3/2 has it too. The reason is the two-beat rhythm.

## The curve [Empirical]

Average growth in windows of 200,000 symbols, for α = k/60 from −3 to 2, two starts each; the plan was fixed in advance. ([data](data/half-slips/growth_curve.csv))

| | Random | Patterned |
|---|---|---|
| Jumps | none seen | none seen |
| At whole numbers | the known growths of slips 0, 1 and 2, within 0.0002 | the same |
| Two starts differ by at most | 0.0005 | 0.005, near 3/2 and similar places, where words settle slowly |
| Shape | smooth between whole numbers, with corners at them | more corners, clearest at 4/3 and 3/2 |
| Highest point | 1.3722 at −½ | √2 |
| Higher than both neighbouring whole slips | at 109 of the 148 mixtures between −½ and 2 | at 117 of 148 |

Two warnings. The mixture is continuous by construction only in its average, and continuity of the growth is not proved. And the start of a word must not be kept as the sample: it gave growths that were wrong by up to 0.07.

**Degree.** If the patterned growth is continuous in α, it takes every value between 1.3036 and √2, so for some α it is transcendental and has no degree. At fractions the degree is a whole number, if there is one. For patterned ½, ⅓, ⅔, ¼ and ¾ the word lengths from 1 and from 123 follow no recurrence of order below 21 ([data](data/half-slips/simple_fractions.txt)). Low degree is not special to the mirror: 2m − ½ has it for every m.

## The coin flip at −½

Here each run writes "count digit" or "digit count" with equal chance.

**The number [Numerical].** Follow the shares of all stretches of k neighbouring runs, and extend them with the usual Markov rule ([program](code/half-slips/coin_memory.cpp), [output](data/half-slips/coin_flip.txt)):

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Growth | 1.3719643583 | 1.3722507780 | 1.3722691554 | 1.3722703593 | 1.3722703841 | 1.3722703840 | 1.3722703840 |

A separate simulation, 3,822 steps of 6 million symbols, gave 1.3722734 ± 0.0000024, which agrees. A search found no polynomial equation of degree up to 10 with small whole coefficients. That excludes only simple equations.

**No splitting place [Theorem, draft proof].** Conway's look-and-say is solved by cutting words where the two sides never affect each other. Here there is no such place: *any cut between two neighbouring runs of a line can be broken by some coin flips.*

*Proof.* Let the run at the left edge of the cut be c copies of d, and suppose the cut holds.

1. If c ≠ d, the coin can put either one last. The last symbol then stands alone, so the new edge run is one copy of c or of d. It *involves a 1*: its digit or its count is 1.
2. From then on the coins can keep a 1 in it. One copy of a ≠ 1 can become one copy of a again. One copy of 1 becomes 11, and if the run before it puts its digit last, the edge run is exactly two 1s. More than one 1 can become a single 1.
3. If c = d = 1 it involves a 1 already. If c = d ≥ 3, it writes d d, and if the run before puts its own digit last, the edge run is two copies of d, which is case 1.
4. If c = d = 2 and there is no run before, the side is the word 22, which never changes. If there is a part P before it, P does not end in 2. By steps 1 to 3 its edge can come to be one 1, then 11, and then a 2 can be put last. That 2 joins the 22, and three 2s are case 1.

The right side is the mirror image. If neither side is the lone word 22, there comes a step at which both edge runs involve a 1; the coins put a 1 on both sides, and the sides merge. If one side is 22, the argument of step 4 puts a 2 next to it. ∎

[Finite] All words of up to 5 symbols from 1 to 4 were tried: each can show a 1 at its edge after 6 and after 7 steps, except 22.

So coin flips have no finite list of pieces like Conway's. This does not exclude an exact formula of another kind. The analogy is the [shuffled constant](LARGE_SLIPS.md#the-shuffled-constant-is-an-exact-number-but-not-one-of-ours): there every step wipes out the memory, the equations close, and the growth is a root of a polynomial of degree 12.

## Open

1. **Does every growing start reach √2 at 7/2, 11/2, …?** Measured [Empirical]: from 3,000 random symbols on a circle the growth is still 1.413 at 7/2 and 1.406 at 11/2 when the word has millions of symbols, and defects disappear more slowly the larger m is. The method above does not decide it: a search found no score on stretches of three runs with μ ≤ 1.41, only with μ = 1.5 ([output](data/half-slips/find_scores.txt)) [Numerical]. Longer stretches have not been tried.
2. Is there an exact equation at ½ or ⅓, and of what degree?
3. Is the growth continuous in α? Is the random curve smooth between whole numbers?
4. Has the coin flip's 1.3722703840 a formula?

## Programs

All in [code/half-slips/](code/half-slips/); they need numpy.

| Program | What it does | Time |
|---|---|---|
| `prove.py` | The exact check of the scores in [data/half-slips/scores.json](data/half-slips/scores.json), tests on real circles, and the clean words. The proof rests on this one | 20 s |
| `check_rules.py` | The definition, the reflection, "digit count digit", the coin flip's edges | 15 s |
| `rule.py` | The rule itself | |
| `find_scores.py` | The search for scores (scipy) | seconds; 1–2 min for m = 3 |
| `growth_curve.py` | The curve: `run`, `check`, `summary`, `plot` | 11 min for `run` |
| `many_starts.py`, `simple_fractions.py` | The measurements at 2m − ½ and at simple fractions | 1 min; 30 s |
| `coin_memory.cpp`, `coin_simulation.py` | The coin flip's number, two ways | 4 min for k ≤ 8; 1 min |

To test the checker, 12 changes were made to the scores or to μ. Ten were refused. The other two raised the score of a stretch that no step ever writes, which leaves the proof valid.

[Slipped look-and-say](README.md) · [Very large slips](LARGE_SLIPS.md)