# Kolakoski checkpoint 3 — Eight ways to move a loop

At every depth from three onward, exactly eight permutations of the phase states preserve every directed input transition. They act like the rotations and reflections of a square. They touch only the last three levels. One of them forces perfect balance on the images of a particular family of loops, including every most biased loop at depth 21.

The classification and cancellation are proofs. Which loops maximize density was checked at depths 3 through 21. The density conjecture remains open in this investigation.

## What is moving?

The Kolakoski word 122112122… lists its own run lengths. One decoding level reads a digit x, writes x copies of its current symbol, then switches symbol. A phase bit 0 means write ones and 1 means write twos. Stack d decoders, with phases listed from input to output. One digit now moves a state of d bits along a directed edge labeled by that digit. We let the input vary freely. The true sequence follows one particular path, starting with all phases zero.

Write A_d and B_d for the moves on input 1 and 2. A symmetry here is a permutation commuting with both. The output word, length L and excess D (ones minus twos) may change. Maximizing D/L on closed walks gives an upper bound on the limiting upper excess of the true sequence. Indeed, at fixed depth one can strip cycles from any path, leaving a bounded remainder. Stopping inside an edge also costs bounded error. Complementing the final phase gives the opposite bound. Driving these bounds to zero would suffice for density one half.

## Theorem — The three moves

Write the last three phases as a,b,c. All other phases stay put. Addition of bits below is modulo two.

* C flips c. It complements the output.
* B flips b. It complements the word entering the last decoder, without changing its length. Here B without a subscript is a phase flip.
* F sends (a,b,c) to (1−a,b,c+b). It flips a and also flips c whenever b is 1.

To check F on one edge, let v be the word emitted by level a, n its length, and m the length emitted by b. Flipping a complements v, keeping n fixed. The new m is 3n−m. Thus the change in the toggle of c is n modulo two, exactly the toggle of b. The correction c+b therefore works at both ends of the edge. Direct substitution gives FB = CBF, with functions applied right to left. C commutes with both. All three square to the identity. The eight maps C^i B^j F^k with binary exponents send any final triple to eight distinct triples. BF has order four and conjugating it by B inverts it. This is the dihedral group of order eight.

## Why there cannot be more

Write a state as (r,u), first phase r and remaining phases u. Set P = A_(d−1), Q = B_(d−1), H_0 = P and H_1 = Q. The two moves take this state to (1−r,H_r u) and (1−r,H_r² u). Depth zero is a singleton, so induction makes both moves permutations.

The graph is transitive. On r=0, first applying B_d then undoing A_d acts by P. Applying A_d twice acts by QP. Together these generate P and Q on this half, which is transitive by induction. A_d connects the halves. Inverses are positive powers in a finite permutation group.

Any commuting permutation either preserves or exchanges the halves, since the change it makes to the first bit is constant along every edge. If it preserves them, its restriction on r=0 commutes with P and QP, hence P and Q. Commutation with A_d forces the identical restriction on r=1. Conversely every lower-depth symmetry extends this way.

If it exchanges halves, its map h from the first half to the second must satisfy hP=Qh and hQP=PQh, hence hQ=Ph. This would interchange the two input moves at depth d−1.

At depths 3, 4 and 5 such an interchange is impossible. A word and its digitwise complement would have the same number of fixed states. The following finite witnesses are independently reproducible with auto.py.

| Depth | Word | Fixed states | Fixed states for complement |
|---|---|---:|---:|
| 3 | 11 | 0 | 8 |
| 4 | 111212 | 0 | 8 |
| 5 | 1111 | 16 | 32 |

To reproduce by hand, start each bit string in turn, feed the word through each decoder, and count the strings for which every decoder reads an even number of digits.

At depths 1, 2 and 3 the groups have sizes 2, 4 and 8. Transitivity bounds the size by the number of states because the image of one state determines the whole permutation. The final flips and F attain the bounds. The witnesses therefore settle depths 4 through 6.

For d ≥ 7 assume the classification at smaller depths. The subgroup preserving the first bit is normal, being the kernel of the action on the two halves. By the restriction argument it acts precisely on the final three bits, transitively there. Any symmetry must permute its orbits. Forgetting the final three phases therefore induces a symmetry at depth d−3, since later decoders never affect earlier ones. That depth is at least four, so its first bit is fixed by induction. This rules out exchanging halves and completes the proof.

In fact a global input interchange is impossible at all depths ≥ 3. It would normalize the commuting group, so would descend by three levels at a time until reaching a witness. Reversing all arrows is possible. Complement every phase and read the input backwards. At one level the new first symbol is the old last symbol used, and each repeated block is unchanged by reversal. Induction reverses the output. Composing with this reversal accounts for all label-preserving arrow reversals.

## Theorem — Cancellation

Let T = BC, the checkpoint 2 twin. For any closed walk the word u entering the last decoder has even length m because its phase returns. The output excess is the alternating sum of the digits of u, with starting sign given by c. T replaces u by its complement and switches that sign. The constant terms cancel, so D(TW)=D(W), though L(TW)=3m−L(W).

Suppose a simple directed cycle W is its own twin up to rotation. Then

**D(FW) = 0 and L(W) is congruent to 3 modulo 6.**

Indeed FT = CTF. Rotating a closed cycle does not change total excess. Thus D(FW)=D(FTW)=−D(FW). Also T acts by a half-turn because it is a fixed-point-free involution on this cycle. During the first half the last phase flips, so the word entering the final decoder has odd length h on that half. The other half supplies its complement. Together their digits sum to 3h, giving the length claim. The input labels repeat after half a turn. At one further decoder the odd output length switches the new phase, so two laps are needed to return. This alone does not prevent repetition.

This proof also implies that a unique simple maximizing cycle must have a balanced F image **if its twin has equal output length**, since the twin then also maximizes. Equal length alone is insufficient at depth 3.

## Finite — Exact checks of the maximizing cycles

| Depths | Twin of each maximizing cycle | Absolute excess after F |
|---|---|---|
| 3 | Other maximizer | 1 |
| 4–10, 12, 14–17, 21 | Same cycle rotated | 0 |
| 11, 13, 18, 19, 20 | Longer cycle | 3, 9, 21, 7, 67 respectively |

The 19 graphs have 35 simple maximizing cycles counted up to rotation. The self-twin case occurs at 13 depths. At depth 21 each of the two maximizers has 268 input edges and outputs 1,231,743 digits with excess 2,065. F gives 1,231,728 digits, exactly 615,864 of each. At depth 20 the excess drops from 1,161 to magnitude 67. The finite table gives no converse theorem.

## Reproduction

Run `sh code/check.sh` from the [project directory](README.md). See [code/](code/) for the programs and [data/](data/) for the reference tables.

auto.py propagates each possible image of the zero state through both transitions to enumerate the commuting group through depth 11 and checks the three witnesses. In loops.cpp the first three columns of rates.txt supply depth and candidate maximum ones fraction p/q from checkpoint 2. The four legacy columns are ignored. For each edge with k ones, the verifier establishes a potential increase at least qk−pL. Summing around any cycle proves the upper bound. Edges attaining equality inside strongly connected components give all maximizing cycles. The code checks unique continuation there, exact attainment, all eight transformed totals and reversal. State numbers use the first phase as the least significant bit. The twin and reverse columns identify cycles by their smallest state, with −1 for a nonmaximizing image. F_twin gives the length after T applied to F.

## What remains

These eight choices change the initial phases. Nothing proved here makes the actual Kolakoski path sample them evenly. The next concrete test is to measure the cost of leaving a self-twin half-cycle when the input is required to be smooth, separating this case from longer twins. A useful bound must persist as depth grows.

Rao's [transducer notes](https://www.arthy.org/kola/kola.php) provide the graph-bound context. [Group Theory of the Kolakoski Sequence](https://arxiv.org/abs/2605.14234) studies groups generated by decoding moves. This checkpoint studies their centralizer, the permutations commuting with those moves. A targeted check of prior work did not establish priority. No novelty or record-density claim is made.
