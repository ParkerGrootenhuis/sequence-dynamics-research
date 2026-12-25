# The growth of Roman numeral look-and-say

The rule: replace each run of equal letters by its length, as a Roman numeral with 4 = IV, followed by the letter. Term 1 is I. On a circle the word has no ends.

**Theorem 1 (computer-assisted, draft proof).** From I:

1. Only the letters I and V occur. No run of I is longer than 5 and no run of V is longer than 2.
2. The lengths satisfy a linear recurrence of order 28 from term 18 on, and no shorter one. Its characteristic polynomial is (x+1)(x−1)²(x²+1)(x²+x+1)(x⁴+x³+x²+x+1) · p(x), where
   p(x) = x¹⁷ + x¹⁶ − x¹⁴ − x¹³ + x¹¹ + x¹⁰ − x⁸ − x⁷ − x⁶ + x⁴ − x² − x − 1.
3. p is irreducible. Its largest root λ lies between 1.0980785015 and 1.0980785016, and its other 16 roots have size below 1.09. The length of term n, divided by λⁿ, tends to a positive number.

**Theorem 2 (computer-assisted, draft proof).** Take the 261 circular words of 1 to 10 letters I and V, counting turned copies once. For 197 of them the length grows like λⁿ in the same sense. Another 58 fall into a loop. The other 6 contain a run of 9 or 10 equal letters, which brings in the letter X, and this proof does not cover them.

The programs are [prove_line.py](code/prove_line.py) and [prove_circles.py](code/prove_circles.py).

## 1. Blocks

Cut the word before every I that follows a V. It becomes a row of blocks I^a V^b, followed by a tail of I's, with possibly a single V in front. In one step a block (a, b) becomes:

| a | New block or blocks |
|---|---|
| 1, 2 or 3 | (a + 1 + b, c) |
| 4 | (1, 1) and then (1 + b, c) |
| 5 | (1 + b, c), and it gives one V to the block on its left |

Here c = 2 if the block on the right has a = 5 at this moment, and so gives a V; otherwise c = 1. A first block with a = 5 has no left neighbour, so its V becomes a new first block, written (0, 1), which then turns into (1, c). The tail goes I, II, III, IIII, and then becomes a block (1, 1) and a new tail I.

So the only thing a block ever needs from the rest of the word is one yes-or-no answer per step: does my right neighbour have a = 5? Written as 0s and 1s, for ever, this is the block's **signal**. News only travels to the left.

## 2. Why ordinary cuts fail

The blocks (5,2) and (3,1) turn into each other while the signal 0101… arrives, and they send the same kind of alternating signal on. A row of such blocks stays frozen and passes a message along any distance. It is used up from the right end, two steps at a time.

A cut in Conway's sense needs two parts that never affect each other: the letters that touch must stay different for ever. **[Finite]** Term 61 from I has 3,822 places between two runs, and at every one of them the touching letters become equal within 7 steps.

## 3. Self-consistent signals

Suppose that we claim, for every block that occurs, the signal it hears for ever. What a block sends to the left is then fixed by the rule. The claims are right if they agree with each other:

- the first bit a block sends says whether its a is 5 now;
- after that, it sends what the first of its new blocks sends;
- the last of its new blocks hears the rest of the block's own signal;
- if a = 4, the new block (1, 1) hears what the block after it sends.

**These conditions have only one solution.** What a block sends at step n depends only on what it heard before step n. So if two solutions agree up to step n, they agree up to step n + 1.

It therefore does not matter how the claims were found. The program guesses them from finite strings and then checks the conditions exactly.

## 4. An infinite list made of families

The signals are eventually periodic, with period 7 (1010000 repeated, or a shift of it). The part before the period can be as long as you like, but only because a stretch 01 01 01 … gets longer. So the list has two kinds of entry:

- **single states** (a, b, signal);
- **families** (a, b, u (01)^m rest) for every whole number m ≥ 8.

For start I the list closes with **281 single states and 76 families**. The conditions of section 3 are compared as formulas in m, so one comparison covers every m. Where a step lowers m below 8, the result is a single state and is compared separately. All 1,798 comparisons hold. This also proves part 1 of Theorem 1, because the program would stop if a run of six appeared.

## 5. The left end

The first block keeps giving V's to the left, and each one starts a new first block. The signal of first block number k is

    S(k) = 00001 (01)^k 00001 (01)^(2k+2) 000 0101000 0101000 …

It has two growing stretches, so it is in none of the families. The program shows by exact rewriting, with k as a symbol, that for every k ≥ 7 a first block with signal S(k) leads to the next first block, with signal S(k+1), after exactly 4 steps. The earlier ones are followed one at a time.

## 6. The lengths

For a state x let F(x) be the power series whose coefficient at zⁿ is the number of letters that x has become after n steps.

- For a single state, F(x) = a + b + z · (the sum of F over its new blocks).
- For a family, F = A + z^(2m) B up to a fixed shift of m, where A and B do not depend on m. This is because a frozen stretch loses one 01 every 2 steps.
- The contributions of the first blocks k ≥ 7 are geometric series in k.
- The tail produces a new block (1, 1) every 4 steps.

Altogether this is a system of **475 linear equations** whose coefficients are polynomials in z. Its determinant is 1 at z = 0. By Cramer's rule the total length series is a fraction whose top and bottom have degree at most **697**, the sum of the largest degrees in the rows.

A recurrence for such a series needs to be checked only finitely often: once it has held often enough in a row, compared with 697, it holds for ever. The program computes 1,494 exact coefficients. The recurrence of order 28 fails at term 17 and holds at every later place, which is more than enough.

Leaving out any one factor gives a recurrence that fails after term 17. So the order 28 is the smallest possible, and the λⁿ part of the lengths is really there.

**The polynomial.** p is irreducible because it is irreducible modulo 7; the program compares its factors modulo several small primes. The sign of p changes between the two bounds for λ. That the other roots are smaller is shown with exact fractions, by squaring the roots nine times and applying Pellet's test.

## 7. Circles

On a circle there is no tail and no left end. The program lets the word run for 20 steps, guesses the signal of every block, adds these states to the list and closes it: 206 single states and 38 families. It then checks that what each block sends is what its left neighbour was assumed to hear, all the way round. The degree bound is 346. The lengths satisfy a recurrence with polynomial p for 90 starts, and (x−1) p for 107.

The 58 loops are found directly: the same circular word comes back.

## 8. How it was checked

- The lengths from the linear system equal the lengths of the real words for terms 5 to 110, and for circles during 40 steps.
- The factor p was first found in another way, from the lengths alone, modulo large primes. This was done twice, independently.
- **Attempts to fool the checker.** We changed the claimed signals one at a time: 562 changes for the single states and one for each of the 76 families. The checker rejected every one. (This test is not in the repository.)
- No person has reviewed the proof yet.

## 9. Numerical results

From [other_starts.py](code/other_starts.py); its output is in [data/other_starts.txt](data/other_starts.txt).

- **Other starts on a line [Empirical].** All 126 words of 1 to 6 letters I and V, and also X, VX, IIX, XVI, MI and LXC, have p in the shortest recurrence of their lengths modulo 2⁶¹ − 1. Each recurrence was confirmed by at least 16 further terms.
- **The six remaining circles [Empirical].** They have p too, with recurrences of order 28.
- **The spelling 4 = IIII [Empirical].** After 900 steps, five starts (I, II, V, X, IIX) have between 1,126 and 1,568 letters, and they gain between 69 and 107 letters per 60 steps. From I, the growth factor is 1; [Other rules](OTHER_RULES.md) has a short proof.

## 10. What failed

- Ordinary cuts, as in section 2.
- Moving cuts between blocks, with 1 to 6 blocks of look-ahead or with the right neighbour's future as the state. These were tried in another chat and gave no consistent finite list. That fits section 4: the true list is infinite.

## 11. Open

- Where Conway's "twentieth degree equation" comes from. He uses the same rule; see the [README](README.md).
- Every start on a line, and every circle. **[Conjecture]** Every circle either falls into a loop or grows like λⁿ.
- A proof short enough to read without a computer.

[Back to the project page](README.md)