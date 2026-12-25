# Slipped look-and-say in other bases

[Slipped look-and-say](README.md) writes each count as one symbol. Here the count is written in base b, so in base 2 "three 1s" becomes `11 1`. The rest is the same: say each count right away, its digit S runs late. Everything on this page is on a [circle](README.md#on-a-circle), where the recurrence of the lengths shows the degree without extras.

**Degree of the growth constant:**

| Base | S = 0 | S = 1 | S = 2 | S = 3 | S = 4 |
|---|---|---|---|---|---|
| 2 | 3 | **60** | 3 | 60 | 3 |
| 3 | 3 | **191** | **149** | **4,440** | 32,131 |
| 4 and more | 71 | 1,757 | 13,697 | 618,365 | ? |

**Growth per step:**

| Base | S = 0 | S = 1 | S = 2 | S = 3 | S = 4 |
|---|---|---|---|---|---|
| 2 | 1.4655712 | 1.1473641 | 1.4655712 | 1.1473641 | 1.4655712 |
| 3 | 1.3247180 | 1.3038540 | 1.4575473 | 1.3855417 | 1.3900588 |
| 4 and more | 1.3035773 | 1.2124523 | 1.2647670 | 1.2507171 | |

| Claim | Status |
|---|---|
| Base 2: only whether S is odd or even matters | **Theorem** |
| Base 4 and more: the same as ordinary slipped digits, if no run of the start is longer than 3 | **Theorem** |
| Degrees 60, 191 and 149, from the start 1 | **Theorem**, computer-assisted, not independently reviewed |
| Degree 4,440: the polynomial is known and irreducible, but that it holds for ever was tested only modulo 15 primes | **Finite** |
| 32,131 is the degree of the recurrence modulo one prime; irreducibility was not tested | **Finite** |
| The same degrees from a second start (base 3, S = 1 to 3) and from two more (base 2, S = 1) | **Finite** |

The degrees for S = 0 are known: Nathaniel Johnston treats the [binary](https://njohnston.ca/2010/11/the-binary-look-and-say-sequence/) and [ternary](https://njohnston.ca/tag/integer-sequences/page/2/) look-and-say sequences, with x³ − x² − 1 and x³ − x − 1. For base 4 and more see the [main page](README.md); 618,365 is computed, not proved.

## Two simple facts

**In base 2 only odd or even matters.** *Proof.* With two symbols the digits of the runs alternate: 0, 1, 0, 1, … Round a circle their number is even, if there is more than one run. So the digit S runs back is this run's own digit if S is even, and the other one if S is odd. The rule never sees more of S than that. ∎

**From base 4 on nothing changes.** *Proof.* After a step with one-symbol counts, counts and digits alternate round the circle, and any two digits that follow each other differ. So no run contains two digits with a count between them, and none is longer than 3. In base 4 and more, every count up to 3 is one symbol, the same in all bases. ∎

So bases 2 and 3 are the only new ones on a circle. On a line the first S counts stand together and can form longer runs.

## What it suggests

In base 2 the late digit is always known in advance, and the degree does not grow with S at all. With three symbols it is not known, and the degree does grow, though not at every step: base 3 is simpler at S = 2 than at S = 1, and no reason is known. This fits the idea that the degree grows because each late digit brings news from S runs away. **[Heuristic]** Nothing here proves that.

## The polynomial for base 2, S odd

x⁶⁰ − x⁵⁹ − x⁵¹ + x⁵⁰ − x⁴⁷ − x⁴³ + 2x⁴² + x³⁸ − x³⁷ − x³³ + x³² + x³⁰ − x²⁷ + x²⁶ − 2x²⁵ + 2x²⁴ − 2x²³ + x²¹ − x²⁰ + x¹⁹ − x¹⁷ + x¹⁶ − 2x¹⁵ + 2x¹⁴ − 2x¹³ + x¹² − x⁹ + 2x⁸ − 2x⁷ + 2x⁶ − 2x⁵ + x³ − 2x² + 2x − 1

The others are in [data/bases/](data/bases/), constant term first.

## How it is proved

[code/base_cuts.cpp](code/base_cuts.cpp) uses the method of the [main proofs](README.md#the-proofs-for-s--1-2-and-3): it proves a list of cuts, builds all the pieces that occur, and stops when no new piece appears. A cut may now also fall inside a count. The lists of cuts are stored, so the finite lists of pieces can be rebuilt in seconds: 6,741 pieces for base 2, and 3,688, 2,135, 24,428 and 181,593 for base 3.

[code/base_polynomials.py](code/base_polynomials.py) then checks with whole numbers that the polynomial annihilates the lengths N times in a row, where N is the number of pieces. By the Cayley–Hamilton theorem it then does so for ever. Its factors modulo a few primes leave no degree for a proper factor, so it is irreducible, and the growth constant, its largest root, has exactly that degree.

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `./base_cuts 3 1 1 0 GRAPH WORDS ../data/bases/cuts_3_1.txt` | Proves the cuts for base 3, S = 1, start 1, and builds the pieces | 1 s |
| `./merge_states GRAPH SMALL`, then `python3 base_polynomials.py SMALL ../data/bases/poly_3_1.txt` | The exact degree | 2 to 20 s |
| `./word_recurrence GRAPH WORDS 1200` | The recurrence modulo one prime, without a given polynomial | 1 s |
| `./base_cuts 3 1 1 60 GRAPH WORDS` | Finds the cuts itself; for S = 3 and 4 the threshold was 500 | seconds; minutes for S = 4 |

CI runs base 2, S = 1 and base 3, S = 1 and 2 as `slipped-digits-bases`, and base 3, S = 3 as the slow check `slipped-digits-bases-3`.

[Slipped look-and-say](README.md) · [Research index](../README.md)
