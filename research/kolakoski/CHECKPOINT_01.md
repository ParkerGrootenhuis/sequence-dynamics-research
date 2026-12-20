# Kolakoski checkpoint 1 — Why some bounds stall

The word starts 122112122122… and its successive run lengths reproduce the word. The aim is to prove that the proportion of ones in prefixes tends to 1/2. This checkpoint explains several finite-depth plateaus. It does not establish convergence.

## Results in brief

- **Finite.** The maximum cycle ratios through depth 21 agree with Michael Rao’s table. His table reaches depth 33. These are upper bounds for a much larger family of words.
- **Finite.** I enumerated all maximizing cycles through depth 21. At each depth they form one or two disjoint simple loops. A circular run-length test predicts every transition between adjacent bounds through 21, including four unchanged transitions.
- **Theorem.** Whenever the critical components are simple loops, a loop-specific test gives the exact number of extra levels the upper bound survives. The proof is below. This is a derivation for the project, with no claim of priority.
- **Open.** A bound can decrease strictly and still stay above 1/2. We need to quantify how much bias survives repeated changes of the maximizing loop.

## A graph that relaxes self-description

At one level read a symbol x and write x copies of the current output symbol, then switch that symbol. With initial symbol 1 this transforms Kolakoski into itself. Stack d copies. The state is d bits, each indicating which symbol comes next. An edge consumes one input and produces a block containing k ones in length l. Each new level in the code is inserted on the input side. Its starting bit chooses which old edge to take once or twice.

Write B(d) for the largest ratio of total ones to total length around a directed cycle. The graph lets the input be arbitrary. Actual Kolakoski follows a path with itself as input. Flipping the last output phase exchanges ones and twos, so

    1 − B(d) ≤ liminf frequency of 1 ≤ limsup frequency of 1 ≤ B(d).

**Certificate.** For B(d) = p/q the checker finds integer state weights h satisfying

    q k − p l ≤ h(end) − h(start)

on every edge and finds a cycle attaining equality. Adding the inequalities cancels intermediate weights. The remaining endpoint difference and at most one unfinished output block contribute a bounded error at each fixed depth. This argument does not assume the limiting frequency exists.

An edge has zero slack when equality holds. All maximizing cycles use only zero-slack edges. Conversely any cycle of zero-slack edges maximizes. We compute strongly connected components of that graph. There are no self-loops because the first phase switches each step. For each nonsingleton component the program verifies that the internal edge count equals its vertex count, hence each vertex has exactly one internal successor. The resulting simple loops exhaust the maximizers.

## Theorem — the plateau test

For a loop, write its input labels around a circle. A circular derivative replaces each run by its length. It fails if the circle is constant (the periodic extension has an infinite run) or any run exceeds two. Otherwise rotate to a run boundary and repeat on the resulting circular word. Let h be the number of successful derivatives.

If all maximizing components at depth d are simple loops, B(d+j) equals B(d) precisely for 0 ≤ j ≤ the maximum h over those loops.

**Proof.** Forgetting j input-side levels of a closed walk yields a closed walk at depth d with the very same final output. Thus bounds cannot increase. If equality holds, the projected walk must stay in one maximizing component, so its input repeats that component’s loop labels. Those labels are produced by j alternating run expansions on cycles. Circular differentiation undoes them, so j derivatives must succeed. Conversely each successful circular differentiation supplies a periodic string of valid lengths, with alternating output symbols. Run boundaries can be used as the extra level’s starting points. Iterating this construction lifts the loop, rotating its starting point or repeating the period as needed so the phase states return. The final density is unchanged.

**Consequence.** These plateaus are finite. For a loop of m edges with h ≥ 1 successful derivatives, each derivative except possibly the last produces a word with no three consecutive ones, even across its seam. At least one third of its symbols are twos, so its length is at most 3/4 of the previous length. Every successful derivative contains at least two symbols. Thus 2 ≤ m(3/4)^(h−1). This conclusion is conditional on the simple-loop structure, verified here only through depth 21.

## Finite — What the calculation found

| Depth | B(d) | Maximizing loops | Length of each loop | Extra levels survived |
|---:|---:|---:|---:|---:|
| 5 | 12/23 | 1 | 8 | 1 |
| 6 | 12/23 | 1 | 8 | 0 |
| 9 | 26/51 | 2 | 16 | 1 |
| 10 | 26/51 | 2 | 16 | 0 |
| 11 | 312/617 | 2 | 16 | 0 |
| 19 | 10118/20185 | 2 | 28 | 0 |
| 20 | 94877/189367 | 2 | 194 | 0 |
| 21 | 10456/20877 | 2 | 268 | 0 |

The transitions 1→2, 5→6, 7→8 and 9→10 are exactly the plateaus through depth 21. They all use alternating inputs whose first derivative is all ones. At depths 11 through 21 every maximizer already contains a forbidden triple on its input circle. The test predicts a strict decrease from 21 to 22, consistent with Rao’s published depth-22 value 14573/29103.

## How closely can the actual sequence follow these loops?

A finite substring of Kolakoski cannot contain three equal letters. List its run lengths, omitting a singleton at either end because it might be incomplete. All retained lengths are consecutive complete runs, hence another substring of Kolakoski. Repeat. Encountering a length above two certifies impossibility. Passing the test does not certify occurrence.

For each loop and starting position we increase the length until this test fails. At depth 21 the ordinary no-triples rule alone permits up to 22 consecutive labels. Repeating the test on the lengths reduces the maximum to 11. Thus at least one edge in every 12 input steps lies off the maximizing loops. At depth 20 the corresponding figures are 21 and 14. The bound refers to input steps, not final output length. Distinct critical loops are vertex-disjoint, so a switch also requires a departure.

## The quantitative obstacle

Put s(e) = h(end) − h(start) − q k + p l. On every projected cycle the mean loss from B(d) equals the sum of s divided by q times the output length. Minimizing this expression over projections of depth d+2 cycles gives exactly B(d) − B(d+2). Some edges outside the maximizing loops have zero slack, and other loops may have very small average slack. Counting departures alone cannot control the loss uniformly.

**Finite.** For d = 1 through 19 the largest ratio of excesses (B(d+2) − 1/2)/(B(d) − 1/2) is 115/123, attained at d = 6. This number is a finite diagnostic, not a proposed universal constant. Any eventual upper bound strictly below one on these ratios would prove the density conjecture. A next experiment should study entire return paths through nearly maximizing states and test whether their combined loss can be bounded relative to the current excess.

## Reproduction and sources

Run `sh code/check.sh` from the [project directory](README.md). See [code/](code/) for the programs and [data/](data/) for the reference tables.

The rows of cycles.txt contain depth, numerator, denominator, maximum edge output length, maximum potential and one input word per maximizing component. The C++ calculation checks the graph. Python checks plateau lengths and substring exclusions using those rows.

- [Vašek Chvátal, Notes on the Kolakoski Sequence, DIMACS 93-84](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1993/93-84.html)
- [Michael Rao, Trucs et bidules sur la séquence de Kolakoski, section 1.1](https://www.arthy.org/kola/kola.php)
