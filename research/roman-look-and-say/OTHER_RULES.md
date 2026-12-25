# The other three Roman rules

Two choices give four rules: say the count or the letter first, and write 4 as IV or IIII. The [main page](README.md) is about the first row.

| Rule | From I | Label |
|---|---|---|
| Count first, 4 = IV | grows by 1.0980785… per step, degree 17 | **Theorem, draft proof** (computer-assisted) |
| Count first, 4 = IIII | at most about 9 new letters per step, so growth factor 1 | **Theorem, draft proof** (by hand, below) |
| Letter first, 4 = IIII | grows by 1.1353635… per step, **degree 26** | **Theorem, draft proof** (computer-assisted) |
| Letter first, 4 = IV | no sign of exponential growth: 1,890 letters after 900 steps | **Empirical** |

**What decides it.** The words grow fast only if new runs keep appearing, and that happens when a V lands inside a run of I's.

- **Count first, 4 = IV.** IIII becomes IV I, which has an I on each side of the V.
- **Count first, 4 = IIII.** This never happens, because a V can only be the first letter of a count.
- **Letter first, 4 = IIII.** Six I's become I VI, which is split.
- **Letter first, 4 = IV.** Six I's are split here too, but from I this seems to stay rare.

## Letter first, 4 = IIII

    I, II, III, IIII, IIIII, IV, IIVI, IIIVIII, IIIIVIIIII, …

**Theorem (computer-assisted, draft proof).** From I, the lengths satisfy a recurrence of order 37 from term 26 on, and no shorter one. The growth is the largest root of the irreducible polynomial

    x^26 − x^25 + x^24 − x^23 + x^22 − x^21 + x^20 − x^19 − x^12 + x^11 − x^10 + x^9
      − 3x^8 + 3x^7 − 3x^6 + x^5 − 2x^4 + 2x^3 − 2x^2 + 2x − 2,

which lies between 1.1353635195 and 1.1353635196.

The proof is the one in the [report](REPORT.md). Written backwards, this rule also has blocks I^a V^b and signals that travel to the left. Only the table for one step, the period of the signals (now 8) and the two ends change. The list closes with 407 single states and 92 families, and all 2,509 exact comparisons hold. We planted 906 wrong claims, one at a time, and the checker rejected every one (this test is not in the repository).

**Circles.** Of the 261 circular starts of up to 10 letters I and V, 229 have the same growth and 30 fall into a loop. The proof does not cover the other 2, which bring in the letter X.

**Earlier work.** OEIS had no match for the terms on 25 December 2026, and its only Roman look-and-say entries are for the first rule. We have not searched beyond that.

## Count first, 4 = IIII: why it cannot grow fast

Start from I. Suppose that a word has only I's and V's, with runs of at most 7 I's and at most 2 V's. That is true at the start.

- **The next word is of the same kind.** A run of a I's becomes a + 1 I's if a ≤ 4, and V followed by a − 4 I's if a is 5, 6 or 7. A run of b V's becomes b I's and one V. So each new run of I's has at most 5 + 2 = 7 letters. Two V's can meet, but never three.
- **At most one new run of V's appears.** Each old run of V's gives one V. A run of I's gives at most one V, at its front, and this touches the V of the run before it. Only at the left end is there no run before it.

So term n has at most n runs of V's, and a length of at most about 9n. It never becomes empty, so the growth factor is 1.

## Checks

```sh
python3 code/prove_line.py letter-first       # a few seconds
python3 code/prove_circles.py letter-first    # a few seconds
```

The polynomial is in [data/Roman_letter_first.csv](data/Roman_letter_first.csv). The numbers for the last row of the table are in [data/other_starts.txt](data/other_starts.txt).

**Who did what.** Parker's question about Conway's 20 led to trying the other rules. Claude (Anthropic) found the degree 26 and the proofs.

[Back to the project page](README.md)