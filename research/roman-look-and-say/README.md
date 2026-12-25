# Roman numeral look-and-say

Say what you see, and write the counts as Roman numerals, with 4 = IV:

    I, II, III, IIII, IVI, IIIVII, IIIIIVIII, VIIVIIII, …

**Question.** In a footnote to his [notes on nonstandard look-and-say sequences](https://jonnycomes.github.io/look_and_say/papers/intro_nonstandard_look_and_say/look_and_say_intro.pdf), Jonathan Comes writes that Conway once said that Roman numeral look-and-say corresponds to a polynomial of degree 20, and that he would love to be shown a proof. His source is a [Numberphile video](https://www.youtube.com/watch?v=ea7lJkEhytA).

**Answer.** For the rule above, started from I, we get degree **17**, with a computer-assisted proof. In the long run each word is 1.0980785… times as long as the one before. That number is the largest root of

    x^17 + x^16 − x^14 − x^13 + x^11 + x^10 − x^8 − x^7 − x^6 + x^4 − x^2 − x − 1,

and of no simpler polynomial with whole-number coefficients.

**The number is not new.** Ercole S. Banani gave this constant and this polynomial in the OEIS on 27 July 2023 ([A098595](https://oeis.org/A098595)). That page gives no proof or reference for them.

**Why 17 and not 20?** We do not know. In the video, from 7:02 to 7:44, Conway uses the same rule. The transcript on YouTube, read by Parker, has "now the Roman numeral for four is IV. And then this is 111511", which is our sixth term, IIIVII. It goes on: "it turns out that this depends on the root of a twentieth degree equation."

- **Both statements can be true.** A root of our polynomial also solves equations of degree 20: multiply the polynomial by any factor of degree 3. For example, some of the extra factors in our recurrence of order 28 have degrees that add up to 3. Whether Conway had such an equation in mind is a guess.
- **What is ruled out, if our proof is right,** is that 20 is the smallest possible degree for this growth. The smallest is 17.

**The idea of the proof.** Conway's method cuts the word into pieces that never affect each other. Here that fails, because frozen stretches of any length can carry a message from right to left. But the message is always simple: for each block of letters, a string of 0s and 1s that soon repeats itself. So we write down what each block hears, for ever, and check that all these claims agree with each other. The list of blocks is infinite, but it consists of 281 single cases and 76 families whose members differ only in how long a repeated stretch is. The [report](REPORT.md) has the details.

## Status: Proved (computer-assisted); draft proof, not reviewed by a person

| Claim | Label |
|---|---|
| From I on a line: a recurrence of order 28 for the lengths from term 18 on, and the growth above | **Theorem, draft proof** (computer-assisted) |
| Circular starts of up to 10 letters I and V, 261 in all: 197 have the same growth, 58 fall into a loop | **Theorem, draft proof** (computer-assisted) |
| The other 6 circular starts have the same growth | **Empirical** |
| So do 131 other starts on a line | **Empirical** |
| The [other three rules](OTHER_RULES.md): with the letter first and 4 = IIII the degree is 26; the other two do not seem to grow exponentially | See that page |
| Every start on a circle either falls into a loop or has this growth | **Conjecture** |

**Earlier work.** We looked at Comes's notes, the front page of his [degree 415 paper](https://arxiv.org/abs/2206.11991), the README of [his code](https://github.com/jonnycomes/look_and_say), and OEIS A098595 and A098596. We have not searched the literature beyond that.

## Files

| File | Purpose |
|---|---|
| [REPORT.md](REPORT.md) | The proof, what else was tried, and what is open |
| [OTHER_RULES.md](OTHER_RULES.md) | Letter first, or 4 = IIII: three more rules |
| [code/engine.py](code/engine.py) | The rule for blocks, the list of cases, its exact check, and the linear system for the lengths |
| [code/prove_line.py](code/prove_line.py) | The proof for start I |
| [code/prove_circles.py](code/prove_circles.py) | The proof for circles |
| [code/other_starts.py](code/other_starts.py) | Numerical only: other starts, the two rules without fast growth, and ordinary cuts |
| [data/Roman_look_and_say.csv](data/Roman_look_and_say.csv) | The polynomial, as (degree, coefficient) |
| [data/Roman_letter_first.csv](data/Roman_letter_first.csv) | The polynomial of degree 26, for the letter-first rule |
| [data/lengths_from_I.csv](data/lengths_from_I.csv) | Lengths of the first 100 terms from I |
| [data/other_starts.txt](data/other_starts.txt) | Output of `other_starts.py` |

## Checks

Only the Python standard library is needed.

```sh
python3 code/prove_line.py       # a few seconds
python3 code/prove_circles.py    # a few seconds
python3 code/other_starts.py     # about a minute on 16 processors
```

## Who did what

- **Jonathan Comes** asked the question. **Ercole S. Banani** stated the polynomial in the OEIS first.
- **Parker Grootenhuis** brought the question here, and proposed looking for self-consistent cuts, on a line and on circles.
- **Claude** (Anthropic) computed the 17, in one chat from the lengths and in another independently, and found that ordinary cuts fail. Claude also found the proof and wrote the programs and these pages.

[Back to the research index](../README.md)