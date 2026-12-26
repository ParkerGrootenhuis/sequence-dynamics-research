# Twelve degrees, predicted before they are computed

**Status: Empirical.** Written on 25 December 2026, before any of the twelve degrees was computed. By Claude (Opus 5.6), at Parker Grootenhuis's request. [The results](#results) were added afterwards: **the straight formula passed.**

The [first test](PREDICTIONS.md) of predicting degrees passed, but all six rules were of one kind. This one uses new kinds of rules and sets two formulas against each other.

## The two formulas

Take a long word that a rule has made, and count its different stretches of r neighbouring runs.

- **Straight** (new): when r grows by one, the count goes up by a nearly constant number. The degree is that number divided by **2.19**.
- **Curve** (old): degree ≈ 1.53 × (number of stretches as long as the [reach](NEIGHBOURHOODS.md))^0.78, unchanged.

The straight formula needs no reach. It was found after the degrees were known, by looking at them, so it has no support yet from a real prediction. The constant 2.19 is the median of the 20 slipped rules that were used to fit the curve, have a degree of at least 20 and have settled (below). Why it should be near 2 is not known.

## The rules

[Slipped look-and-say](README.md) on a circle, with the counts written in other ways. The digits still run S late.

| System | 1, 2, 3, 4, 5 are written | Remark |
|---|---|---|
| negabinary | 1, 110, 111, 100, 101 | base −2 |
| gray | 1, 11, 10, 110, 111 | Gray code: neighbours differ in one symbol |
| backwards3 | 1, 2, 01, 11, 21 | base 3, least symbol first |
| negaternary | 1, 2, 120, 121, 122 | base −3 |
| factorial | 1, 10, 11, 20, 21 | places worth 1, 2, 6, 24, … |
| doubled | 11, 22, 33, 44, 55 | base 10, said twice |

No degree for these rules is recorded in this repository.

## The predictions

| System | S | Growth | New stretches per extra run | **Straight** | **Curve** |
|---|---|---|---|---|---|
| negabinary | 1 | 1.373 | 73.5 | **34** | **121** |
| gray | 1 | 1.117 | 89.8 | **41** | **296** |
| backwards3 | 0 | 1.292 | 237.0 | **108** | **82** |
| backwards3 | 1 | 1.460 | 99.5 | **45** | **58** |
| backwards3 | 2 | 1.385 | 1,614.2 | **737** | **1,087** |
| negaternary | 1 | 1.506 | 118.8 | **54** | **75** |
| negaternary | 2 | 1.514 | 489.0 | **223** | **354** |
| factorial | 1 | 1.368 | 206.8 | **94** | **133** |
| factorial | 2 | 1.425 | 70.2 | **32** | **92** |
| doubled | 0 | 1.412 | 131.5 | **60** | **36** |
| doubled | 1 | 1.367 | 627.5 | **286** | **366** |
| doubled | 2 | 1.368 | 7,294.5 | **3,329** | **3,413** |

**How the twelve were chosen.** Ten new systems were tried with S = 0 and 1, and S = 2 where that can differ (with two symbols only odd or even matters). A rule counts if it is unsolved, its number of new stretches per run (from 16 to 20 runs) is within 10% of the number from 12 to 16, and the straight prediction is at least 20. The rest are in [the full table](data/numerals/predictions.txt): controls with known degrees, rules that had not settled, very small ones, and backwards base 2, which is ordinary base 2 in a mirror.

## How it will be judged

1. **What is compared:** the degree of the shortest recurrence of the word lengths modulo one prime, leaving out cyclotomic factors, as before.
2. **Error:** for each rule the factor between prediction and degree, whichever way round is above 1. The *typical error* of a formula is e to the root mean square of the logarithms of these factors.
3. **The straight formula passes** if at least 80% of the solved rules are within a factor of 2, *and* its typical error is at most 1.6. Otherwise it fails.
4. **The better formula** is the one with the smaller typical error on the same rules. If the two are within 0.1 of each other, that is a draw.
5. **Undecided:** if fewer than 8 of the 12 can be solved. A rule that cannot be solved counts as untested and is listed.

The predictions and these rules stay as they are. The results will be added below, whatever they are.

## Doubts, written down in advance

- The constant comes only from slipped rules with ordinary counts. Of the older rules of other kinds, one that had settled was off by a factor of 3 (own and left length), and NC Range, which had not settled, by 6.
- The recurrence of the word lengths can be longer than the degree of the growth constant, if smaller factors are present that are not cyclotomic. Nothing in the count of stretches sees the difference.
- For small degrees, chance matters more: 7 of the 12 straight predictions are below 100.

## Results

**The straight formula passed, and it is the better one.** Computed on 25 December 2026, after the predictions above had been merged. All twelve rules were solved.

| System | S | **Degree** [Finite, modulo one prime] | Straight | Off by a factor | Curve | Off by a factor |
|---|---|---|---|---|---|---|
| negabinary | 1 | **23** | 34 | 1.48 | 121 | 5.26 |
| gray | 1 | **33** | 41 | 1.24 | 296 | 8.97 |
| backwards3 | 0 | **124** | 108 | 1.15 | 82 | 1.51 |
| backwards3 | 1 | **52** | 45 | 1.16 | 58 | 1.12 |
| backwards3 | 2 | **757** | 737 | 1.03 | 1,087 | 1.44 |
| negaternary | 1 | **65** | 54 | 1.20 | 75 | 1.15 |
| negaternary | 2 | **224** | 223 | 1.00 | 354 | 1.58 |
| factorial | 1 | **109** | 94 | 1.16 | 133 | 1.22 |
| factorial | 2 | **34** | 32 | 1.06 | 92 | 2.71 |
| doubled | 0 | **64** | 60 | 1.07 | 36 | 1.78 |
| doubled | 1 | **305** | 286 | 1.07 | 366 | 1.20 |
| doubled | 2 | **3,320** | 3,329 | 1.00 | 3,413 | 1.03 |

| Formula | Within a factor of 2 | Typical error | Worst |
|---|---|---|---|
| Straight | 12 of 12 | 1.17 | 1.48 |
| Curve | 9 of 12 | 2.44 | 8.97 |

- **How sure the degrees are.** Each rule was solved with two different lists of cuts, and the degrees agreed. Base 10 with S = 0 and 1 and base 3 with S = 1 gave the known 71, 1,757 and 191 again. Irreducibility was not tested, so none of the twelve is proved to be the degree of the growth constant. *Added on 26 December 2026:* [nine of them were factored since](SURVIVING_LOOPS.md#results). Eight are the exact degree. *negabinary* is not: 23 = 3 + 20, and its growth constant has degree 20. The verdict above stays as it was judged.
- **There is no single constant.** [Empirical, seen afterwards] Counted between 24 and 40 runs, ten of the twelve rules gain 1.84 to 2.18 stretches per run for each degree, which suggested exactly 2. Longer stretches say otherwise: between 100 and 200 runs *factorial* with S = 2 gains 2.13, *gray* 2.88 and *negabinary* 3.42, and these numbers hardly change up to 1,600 runs. So "about 2" is a tendency of these rules and not a law. (For the rules of larger degree, words of 8 million runs are too short to say.)
- **What was left out.** The small rules, and the unsettled ones apart from *bijective2*, have degrees of at most 14. *bijective2* with S = 0 would have been a bad miss: the formula gives 416, and the degree is 1,840. Its count had not settled, which is why it did not count. In a word of 101 million runs the formula gives 829, and it was still rising.
- **What this does not show.** It gives no reason for the formula ([a part of one](SURVIVING_LOOPS.md) was found later). All rules here are still slipped look-and-say, on a circle; only the numerals are new. And it works only when the count settles in a word that fits in a computer.

## Reproducing

| Command, in [code/numerals/](code/numerals/) | What it does | Time |
|---|---|---|
| `g++ -O2 -std=c++17 -o stretches stretches.cpp && ./stretches gray 1` | One line of [data/numerals/stretches.txt](data/numerals/stretches.txt). `./stretches table` lists the numeral systems | seconds; up to half a minute |
| `bash degrees.sh` | The degrees ([data/numerals/degrees.txt](data/numerals/degrees.txt)) from the stored lists of cuts; CI repeats this as `slipped-digits-numeral-degrees` | 15 s |
| `python3 judge.py` | The table of results and the verdict | 1 s |
| `python3 predict.py` | [data/numerals/predictions.txt](data/numerals/predictions.txt); CI checks as `slipped-digits-numeral-predictions` that it has not changed | 1 s |

As a control, the program was also run for base 10 with S = 0 to 2 and base 3 with S = 1 to 3. The numbers of stretches agree with the saved ones exactly, up to 20 runs.

[The first test](PREDICTIONS.md) · [How many neighbourhoods?](NEIGHBOURHOODS.md) · [Slipped look-and-say](README.md)