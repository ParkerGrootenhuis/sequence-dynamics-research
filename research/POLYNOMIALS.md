# Exact minimal growth polynomials

All CSV rows give (degree, coefficient), in descending degree order, including zeros. These describe exponential growth constants, not necessarily population recurrences. The degree-489, 752 and 1533 tables are copied byte-for-byte from the original certificates. NC Max and Neighbour-sum are written directly from their archived theorems. RG-F has no established growth polynomial. Classical look-and-say is reference only.

[NC Median](nc-median/data/NC_Median.csv) has degree 149 for seed 1. The [proof and checker](nc-median/) distinguish the growth polynomial from the degree-159 population recurrence and its degree-158 eventual form.

[NC Min](nc-min/data/NC_Min.csv) has growth polynomial $x-1$. The [settling theorem](nc-min/REPORT.md) gives an eventually constant population for every nonempty finite seed under either boundary rule.

Stuttering_look_and_say.csv: degree 415 for decimal seed 0, independently reconstructed from exact seed lengths. Irreducibility is due to Comes (2022), arXiv:2206.11991, and is checked independently in [algebraic-profile](algebraic-profile/).

[Roman_look_and_say.csv](roman-look-and-say/data/Roman_look_and_say.csv): degree 17 for Roman numerals with 4 = IV, start I. The population recurrence has order 28; see the [report](roman-look-and-say/REPORT.md). [Roman_letter_first.csv](roman-look-and-say/data/Roman_letter_first.csv): degree 26 for the [letter-first rule](roman-look-and-say/OTHER_RULES.md) with 4 = IIII.

Exploratory exact results: Mixed_difference_and_say.csv is x-2; Difference_red_population.csv is x-1; Difference_red_mass.csv is x^2-2 (mass, NOT population). One-sided RG from R1 has no certified growth polynomial; x-1 is conjectural.

[Extended NC Max](extended-nc-max/REPORT.md) covers a family of windows. All subexponential cases have growth factor 1. For (L,R) = (2,1) the growth factor satisfies $x^{15}-x^{10}-x^5-1=0$. The classification does not give a polynomial for every exponential case.

[Rebellion](nc-variants/data/Rebellion.csv) (an NC variant) has degree 28 for seed 1, reconstructed exactly and checked against the characteristic polynomial of its grammar. Its constant term is −1. The [blind max and blind sum results](nc-variants/README.md) give degrees 476 and 7,506; the exact recurrence polynomials are in [nc-variants/data/exact/](nc-variants/data/exact/).

The thirteen growth polynomials of degree 28 to 10,895 are profiled in [algebraic-profile](algebraic-profile/): each has the full symmetric group as Galois group.
