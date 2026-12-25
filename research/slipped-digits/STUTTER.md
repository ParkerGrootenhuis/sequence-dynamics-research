# Slipped stuttering

Jonathan Comes's *stuttering* look-and-say ([arXiv:2206.11991](https://arxiv.org/abs/2206.11991)) says each count that many times: 111 becomes `3 3 3 1`. This page adds the slip of [slipped digits](README.md): **say the whole clump of counts right away, but the digit S runs late.** Counts are written in base b, everything is on a [circle](README.md#on-a-circle), and the start is 10 (base 2, S odd: 100). The idea of combining the two rules is Parker Grootenhuis's.

**Degree of the growth constant**

| Base | S = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 4 | **24** | 4 | 24 | 4 | 24 | 4 | 24 | 4 | 24 |
| 3 | 8 | **14** | **20** | **57** | **175** | **335** | **675** | 1,094 | 3,174 | 6,080 |
| 4 | 25 | **195** | 284 | | | | | | | |
| 5 | 46 | **580** | 3,357 | | | | | | | |
| 6 | | 888 | | | | | | | | |
| 7 | | 738 | | | | | | | | |
| 8 | | 644 | | | | | | | | |
| 10 | 415 | 628 | 17,715 | | | | | | | |

**Growth per step**

| Base | S = 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 2 | 2.892304 | 2.905123 | 2.892304 | 2.905123 | 2.892304 | 2.905123 | 2.892304 |
| 3 | 2.006226 | 1.995790 | 1.960926 | 1.978115 | 1.971674 | 1.976327 | 1.977220 |
| 4 | 1.878560 | 1.694262 | | | | | |
| 5 | 1.643582 | 1.589506 | | | | | |
| 10 | 1.445330 | 1.502571 | 1.476399 | | | | |

| Claim | Status |
|---|---|
| The degrees in bold, for the start given | **Theorem**, computer-assisted, not independently reviewed |
| The other degrees for S ≥ 1: degrees of the recurrence modulo one prime. For bases 8 and 10 a factor x − 1 is left out. Irreducibility was not tested. Six of them were [predicted first](PREDICTIONS.md) | **Finite** |
| S = 0: 4, 8, 25, 46 and 415 | Known: Comes, and [Matiychenko](README.md#earlier-work). Found again here by the same program |
| In base 2 only odd or even slips differ | **Theorem**, with the same proof as [for plain slips](BASES.md#two-simple-facts) |

No earlier work on slipped stuttering is known here; it was not searched for separately.

## Eighteen pieces

Base 3 with S = 1 is small enough to check by hand. There is one kind of cut: between a 1 and a following `01110`. From then on the word consists of these pieces, and each turns into others from the list:

| Piece | Word | Becomes |
|---|---|---|
| A | 0111 | B |
| B | 010100111 | C |
| C | 011102211010100111 | D C |
| D | 01010011220222111 | E |
| E | 011102212202211210101001010102111 | F G A A H |
| F | 0101001122012221122202221112111 | I |
| G | 011102211 | D |
| H | 011101010102111 | B A A H |
| I | 011102212202211210101010122210101011210101001010102111010102111 | F A A J K G A A H A H |
| J | 01110101010112111 | B A L |
| K | 01110112201112111 | M |
| L | 0111011220111010102111 | N A H |
| M | 01010011220221121010100111010102111 | O C A H |
| N | 01010011220221121010100111 | O C |
| O | 01110221220221122202221112111 | P |
| P | 01010011220122211222022210101011210101001010102111010102111 | Q K G A A H A H |
| Q | 0111022122022112101010101222101010112101010012111 | F A A J K G R |
| R | 0111010102111 | B A H |

*How to use it.* Every piece starts with a single 0 and ends in 1, so neighbouring pieces never merge. The late digit makes each piece need one thing from its right neighbour: the length of its first run, which is always 1. So the count that belongs to that 0 is a single 1, and it goes to the left piece. For example, A has the runs 0 and 111. The 0 gets the count of the next run, `10 10 10`, and gives its first 1 to the left neighbour; 111 gets `1`; then comes the 1 from the right neighbour. This gives 01010·0·1·1·1 with the digits in their places, which is B.

The growth constant is the largest root, 1.9957898, of

x¹⁴ − 3x¹³ + 3x¹² − 2x¹¹ + 2x¹⁰ − 5x⁹ + 6x⁸ − 12x⁷ + 12x⁶ − 12x⁵ + 13x⁴ − 8x³ + 4x² − 2,

which is irreducible.

## What stands out

- **Base 10 crosses over.** Plain look-and-say has degrees 71, 1,757 and 13,697 for S = 0, 1, 2; with stuttering they are 415, 628 and 17,715. So the first slip makes stuttering the simpler one, and the second reverses it again. [The number of different neighbourhoods](NEIGHBOURHOODS.md) explains the first change and nearly the second.
- **Base 3 is the longest ladder of slips** with known degrees in this repository, and all but the last three are proved.
- **A slip can speed up the growth**: in base 10 from 1.445 to 1.503. In base 10 without stuttering, every slip measured so far grows more slowly than slip 0.

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `./base_cuts 3s 1 10 0 GRAPH WORDS ../data/stutter/cuts_3_1.txt` | Proves the cuts and builds the pieces. The s after the base means stuttering | 1 s |
| `./merge_states GRAPH SMALL`, then `python3 base_polynomials.py SMALL ../data/stutter/poly_3_1.txt` | The exact degree | up to 10 s |

CI runs base 2 (S = 1), base 3 (S = 1 to 4) and base 4 (S = 1) as `slipped-digits-stutter`; the slow check `slipped-digits-stutter-more` adds base 3 (S = 5 and 6), base 5 (S = 1) and the modular degree for base 10 (S = 1).

[Slipped look-and-say](README.md) · [Other bases](BASES.md) · [Research index](../README.md)
