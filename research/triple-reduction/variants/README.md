# Variants of triple-reduction look-and-say

The [triple-reduction rule](../README.md) reads each run aloud as usual but writes a run of exactly three equal digits as the digit alone (`333` → `3`). Here the same idea is applied to every short run length.

For each run length k = 1, 2, 3, 4, a run of k copies of d becomes one of:

| Code | Output | Example for `333` |
|---|---|---|
| S | say: count then digit | `33` |
| D | digit only | `3` |
| C | count only | `3` (written as the count) |
| E | erase | nothing |

Runs of length 5 or more are always said. A rule is written as four letters for lengths 1–4: ordinary look-and-say is `SSSS`, triple reduction is `SSDS`.

All statements below are **finite computations** (exact simulation for the stated number of steps). No growth law here is proved.

## From seed 1 (all 256 rules, 4,000 steps or until length 6×10⁶)

The fourth letter never changed the outcome from `1` (each group of four rules agreeing in lengths 1–3 behaved identically). Any rule whose first letter is not S is trivial: `1` → `1` (D or C) or the string dies (E).

| Rule (lengths 1–3) | Behaviour from `1` |
|---|---|
| SSS (ordinary) | Exponential, ratio 1.3035 per step (Conway's constant) |
| SCS (pairs → count) | Exponential, ratio 1.2804 |
| SSC (triples → count) | Exponential, ratio 1.2443 |
| SCC | Exponential, ratio 1.2237 |
| **SSD (triple reduction)** | **Linear**, about 0.857 digits per step (log-log slope 1.007) |
| SSE (triples erased) | Cycle of period 6: 11 → 21 → 1211 → 111221 → 2211 → 2221 → 11 |
| SCD | Cycle of period 9 (length 13) |
| all others | Short cycles or death |

So of the four single changes to the triple rule, only "digit only" gives linear growth. Writing the count keeps exponential growth (with a smaller rate), and erasing triples collapses the orbit of `1` into a 6-cycle.

## Other seeds (16 rules with first letter S; seeds 2, 3, 12, 22, 123, 3112, 21123211)

| Rule | Behaviour |
|---|---|
| SSDS (triple reduction) | Linear from every seed tried: about 0.857 per step from single-digit seeds, about 1.71 per step from 3112 and 21123211 |
| SDSS (pairs → digit) | Linear but trivial: from `2` the orbit is 2, 12, 1112, 3112, 13112, … and just appends a repeating block |
| **SSES (triples erased)** | **Quadratic** from 3112 and 21123211; a 6-cycle from `1` |
| Exponential rules | As from seed 1, with the same ratios |

## Triples erased (SSES): quadratic growth

From `3112` the length is 22,462 at step 2,000, then 347,004 at step 8,000, then 1,379,726 at step 16,000. The log-log slope rises to 1.99, which fits L ≈ 0.0054 n². Digits up to 5 appear.

Out of 16 random seeds over the digits 1–3 (lengths 4–12):

* 11 fall into short cycles (6 of period 2, 5 of period 6);
* 5 grow, all reaching about 49,400–49,800 digits at step 3,000.

That is the same size to within 1%, so the quadratic constant looks universal for the growing seeds. Whether the growth is exactly quadratic, and why some seeds escape the cycles, is open.

## Files

* [lasvar.c](lasvar.c): the rule family. Build with `gcc -O3 -march=native lasvar.c -o lasvar -lm`, then run `./lasvar RULE N [seed]`, for example `./lasvar SSES 16000 3112`.
* [data/lasvar_sweep.txt](data/lasvar_sweep.txt): all 256 rules from seed 1.
* [data/lasvar_seeds.txt](data/lasvar_seeds.txt): 16 rules from 7 other seeds.
* [data/ses_random_seeds.txt](data/ses_random_seeds.txt): SSES from 16 random seeds.

An independent check of the original triple-reduction growth rates (L/n ≈ 0.8574, R/n ≈ 0.4685, L/R ≈ 1.8301 to 10⁶ steps) is in [increment-annihilate/code/las3b.c](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/blob/main/research/increment-annihilate/code/las3b.c) on `main`.
