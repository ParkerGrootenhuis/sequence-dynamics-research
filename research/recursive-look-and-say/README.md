# Recursive look-and-say

This variant applies look-and-say separately to the run lengths and to the run values, then recombines the two descriptions. **Status: Exploratory.** The growth figures below are **Empirical**, except for the expand rule, which is elementary.

Start from the seed `(1)`. Split the word into maximal runs v₁^k₁ … v_m^k_m, and let K = (k₁, …, k_m) and V = (v₁, …, v_m). Apply ordinary look-and-say to each list. LS(K) is K read aloud as count, length, count, length, …; LS(V) is the same for the values. Then recombine:

| Recombination | Next word | Growth from seed 1 |
|---|---|---|
| **concat** | LS(K) followed by LS(V) | **2**: length ≈ 1.5233 · 2ⁿ |
| **alternate** | one pair from LS(K), then one from LS(V), and so on | about 1.887, irregular |
| **expand** | LS(K) read as run lengths, LS(V) as their values | linear: length n + 1 |

**concat [Empirical].**
- **The ratio settles.** For generations 17–21, L(n)/2ⁿ is 1.523346, 1.523300, 1.523315, 1.523281 and 1.523272. Generation 21 has 3.2 million symbols.
- **The word is almost periodic.** It is almost entirely the block 1311 repeated. Half the runs have length 1 and half have length 3, and the very few others ("defects") number in the tens.
- **The defects grow more slowly.** A word made only of that block doubles in length each step. The defects grow much more slowly than 2ⁿ, which suggests the growth constant is exactly 2, but that is not proved.
- **The front cycles.** The beginning of the word repeats with period 3.

**alternate [Empirical]:** the growth estimate over generations 16–23 is 1.886. About 58% of symbols start a new run and 62% of consecutive run lengths differ, so the structure is far from periodic.

**expand [Theorem, elementary]:** the word is 1ⁿ at step n.
- **The descriptions.** The single run gives K = (n) and V = (1). Then LS(K) = (1, n) and LS(V) = (1, 1).
- **The new word.** Reading these as one run of length 1 with value 1, then one run of length n with value 1, gives n + 1 ones.

| File | Purpose |
|---|---|
| [code/recursive.py](code/recursive.py) | The three recombinations; `python3 code/recursive.py` prints growth estimates |
| [data/lengths_seed1.csv](data/lengths_seed1.csv) | Lengths from seed 1 for concat and alternate up to about 3 million symbols |

[Back to the research index](../README.md)
