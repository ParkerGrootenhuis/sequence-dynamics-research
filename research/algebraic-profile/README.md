# Algebraic profile of the growth constants

What kind of numbers are the growth constants in this repository? This project proves the same facts about thirteen of them. It leaves out a few very small cases, and the degree-13,697 constant of [slipped digits](../slipped-digits/README.md) with S = 2, which was found later.

**Theorem** (computer-assisted, given each project's minimal polynomial H). For all thirteen:

- the Galois group of H is the full symmetric group S_n, where n is the degree;
- the growth constant is neither a Pisot number nor a Salem number;
- it is a Perron number: strictly larger in absolute value than all its conjugates.

| Constant | Degree n | Value | Galois group | Roots outside the unit circle | Share | Second-largest modulus |
|---|---|---|---|---|---|---|
| Rebellion | 28 | 1.2869367024 | S_28 | 16 | 57% | 1.209028 |
| NC Range | 73 | 1.1679656178 | S_73 | 38 | 52% | 1.097525 |
| NC Consensus | 127 | 1.2294758942 | S_127 | 76 | 60% | 1.158316 |
| NC Median | 149 | 1.2040340310 | S_149 | 81 | 54% | 1.149356 |
| Stuttering look-and-say | 415 | 1.4453300117 | S_415 | 285 | 69% | 1.370768 |
| Blind max | 476 | 1.3090312826 | S_476 | 290 | 61% | 1.164613 |
| Difference-and-say | 489 | 1.1069764763 | S_489 | 313 | 64% | 1.075437 |
| NC1 | 752 | 1.4229287787 | S_752 | 464 | 62% | 1.243615 |
| NC2 | 1,533 | 1.4863439644 | S_1533 | 997 | 65% | 1.246323 |
| [Slipped look-and-say](../slipped-digits/README.md), S = 1 (`right_only` in the data) | 1,757 | 1.2124522620 | S_1757 | 1,105 | 63% | 1.110900 |
| Blind sum | 7,506 | 1.3955677757 | S_7506 | 4,756 | 63% | 1.194367 |
| NC4 | 8,031 | 1.5767682019 | S_8031 | 4,979 | 62% | 1.281369 |
| NC4, own length twice | 10,895 | 1.5887569611 | S_10895 | 6,697 | 61% | 1.310044 |

For the stuttering polynomial, Matiychenko's [preprint of December 2026](https://github.com/Mikeblackbelt/stuttering-look-and-say-sequences-in-other-bases) also shows that the group is S_415. The two were found separately, and his appears to be the earlier. It covers the stuttering rule in all bases from 2 to 20.

The root counts are exact. The decimals are rounded. Machine-readable table: [data/roots.tsv](data/roots.tsv).

## The roots of slips 0, 1 and 2

Three pictures of [slipped look-and-say](../slipped-digits/README.md). Each dot is a root of the growth constant's minimal polynomial. Slip 0 is Conway's look-and-say. Slips 0 and 2 are not among the thirteen above.

| Slip 0: 71 roots | Slip 1: 1,757 roots | Slip 2: 13,697 roots |
|---|---|---|
| ![71 dots scattered near a circle, and one orange dot outside it on the right.](media/roots_slip_0.svg) | ![1,757 dots in a ring around the circle, thinning out towards the centre, and one orange dot outside it on the right.](media/roots_slip_1.svg) | ![13,697 dots in a dense ring around the circle, thinning out towards the centre, and one orange dot outside it on the right.](media/roots_slip_2.svg) |
| 47 outside the circle (66%) | 1,105 outside (63%) | 8,695 outside (63%) |

*The orange dot is the growth constant. The thin circle is the unit circle. Each root adds a part to the length of the word, and at every step the size of that part is multiplied by the root's distance from the centre. So parts inside the circle die out, parts outside it grow, and the orange dot, the furthest out, wins in the end.*

The counts are exact, and all dots are proved to be there, in the same way as [below](#how-it-is-proved) but with ball arithmetic ([code/roots_pictures.py](code/roots_pictures.py), [output](data/roots_pictures.txt)).

## What it means

**Galois group S_n.** The Galois group records which rearrangements of the roots respect every algebraic relation between them. S_n means all rearrangements do, so the roots have no hidden structure. Consequences for each constant ρ:

- It cannot be written with whole numbers, arithmetic and roots of any order (n ≥ 5).
- There is no field strictly between the rationals and Q(ρ), so ρ is not built in stages from simpler numbers.
- Every power ρ, ρ², ρ³, … also has degree n, since otherwise it would generate a smaller field, or be rational and force all conjugates to have equal modulus.

**Not Pisot or Salem.** A Pisot number is an algebraic integer above 1 whose other conjugates all lie strictly inside the unit circle; for a Salem number they lie inside or on it, with at least one on it. If ρ were Pisot, the length formula C·ρ^t would be off by an error that dies out. Here many conjugates lie outside the circle, and the coefficients of conjugate roots are themselves conjugate, so none is zero: the error keeps growing, though more slowly than the length.

**A contrast.** [Extended NC Max](../extended-nc-max/REPORT.md) with window (2,1) grows by the fifth root of the tribonacci constant: its polynomial x¹⁵ − x¹⁰ − x⁵ − 1 is x³ − x² − x − 1 with x⁵ in place of x. That number is built in stages, so its Galois group is not S₁₅, and its fifth power is a Pisot number. The thirteen constants here have no such structure.

**Pattern** [Empirical]. In every case more than half the conjugates lie outside the circle, and from degree 415 up the share stays between 61% and 69%. No explanation is offered.

## How it is proved

**Galois groups** ([code/galois.py](code/galois.py)). Factoring H modulo a prime reveals the cycle lengths of one permutation in the group (Dedekind). From a few primes per polynomial:

1. No degree of a proper factor fits all the primes, so H is irreducible and the group is transitive. Two leftover degrees are excluded separately: 18 for blind sum (by [`research/nc-variants/code/exclude_small_factors.py`](../nc-variants/code/exclude_small_factors.py)) and 1 for NC4 own length twice (no divisor of the constant term is a root).
2. No block size fits all the primes, so the group is primitive.
3. A power of some permutation is a single cycle of prime length q ≤ n−3. By Jordan's theorem the group contains the alternating group A_n.
4. Some permutation is odd, so the group is S_n.

This uses the factorisations already saved for the irreducibility certificates of six polynomials, and new ones for the others ([data/factorisations/](data/factorisations/)), all made with [`research/nc4/code/ddf.c`](../nc4/code/ddf.c). Step 1 also gives an in-tree irreducibility proof for Stuttering's degree-415 polynomial, previously attributed to Comes (2022).

**Root counts** ([code/roots.cpp](code/roots.cpp)). Approximate roots are found numerically, then certified with exact integers: for any point z, H has a root within n·|H(z)/H′(z)| of z. The n discs obtained this way have radius below 10⁻⁴³, are pairwise disjoint and do not touch the unit circle, so each holds exactly one root and its side of the circle is certain.

The irreducible factor H is what each project established; this project does not re-derive it. Its scope and conditions (for example "given the grammar") carry over.

## Reproducing

| Command | Needs | Time |
|---|---|---|
| `python3 research/algebraic-profile/code/galois.py` | standard library | 1 s |
| `python3 research/algebraic-profile/code/roots_table.py small` | g++, libgmp-dev | 1–2 min |
| `python3 research/algebraic-profile/code/roots_table.py large` | g++, libgmp-dev | 25 min on two cores |
| `python3 research/algebraic-profile/code/roots_pictures.py 0 1` | numpy, python-flint | 1 s on 24 threads |
| `python3 research/algebraic-profile/code/roots_pictures.py 2` | numpy, python-flint | 1.5 min on 24 threads |

[code/polynomials.py](code/polynomials.py) loads the thirteen polynomials from the projects that establish them. In CI these are `algebraic-profile-galois` (every push), `algebraic-profile-roots` and `algebraic-profile-roots-large` (manual). The pictures are checked by `algebraic-profile-roots-pictures` (every push) and, for slip 2, `algebraic-profile-roots-pictures-2` (manual).

[Back to the research index](../README.md)
