# Very large slips

What happens to [slipped counts](SLIPPED_COUNTS.md) when the slip S is huge? The answer depends on the order of two limits. If S is infinite from the start, the length grows by exactly 6 per step. If S is large but fixed and the word runs for ever, it grows by about 26.5% per step, close to 1.2654 for every large S measured.

The theorem of part 1 and the model of part 3 were proposed by ChatGPT, in issues [58](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/58) and [59](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/59). Claude checked the proof line by line, rebuilt the model and the experiments with separate programs, and added part 2, the tests with random slips and small slips, and the exact constant for shuffled counts. None of it has been independently reviewed.

| Claim | Status |
|---|---|
| Infinite slip: every start except `22` ends up growing by exactly 6 per step | **Theorem** |
| Slip S agrees with infinite slip as long as the word has at most S + 1 runs | **Theorem** |
| Large slips grow by about 1.26541 per step | **Empirical** |
| Why 1.26541: counts from far away are independent of the digits they land beside | **Heuristic**, a model without fitted numbers |
| Growth stays above some constant larger than 1 for all large S | **Open** |

## 1. Infinite slip

If the lower row is moved so far that the rows no longer overlap, one step writes **all the run lengths, then all the run digits**. From 1:

1 → 11 → 21 → 1121 → 211121 → 13112121 → …

with lengths 1, 2, 2, 4, 6, 8, 14, 18, 24, 30, 36, 42, …

**[Theorem]** Every start except the fixed word `22` satisfies L(t+1) = L(t) + 6 from some generation on. From 1, L(t) = 6t − 24 for t ≥ 7.

### Proof

Let W be the word at generation t, K its run lengths, V its run digits and r the number of runs. The next word is W′ = KV. Write R(X) for the run lengths of a word X. Let b = 1 if the last symbol of K equals the first of V, so that the two parts merge there, and b = 0 otherwise. The first symbol of V is the first symbol of W. Neighbouring symbols of V differ.

**Step 1: the number of runs tends to infinity.** Counting runs of KV gives

    r′ = r + |R(K)| − b,        L′ = 2r.

So r never falls, and it stays the same only if K is constant and b = 1. Then, if r ≥ 2, the next K is (r+1) followed by r − 1 ones, which is not constant, so r rises in the step after. If r = 1, W is m copies of a digit d and W′ = (m, d). If m ≠ d this has two runs. If m = d the next word is (2, d), which is `22` if d = 2 and has two runs otherwise.

**Step 2: the beginning of K stays short.** Write K = P 1ᵃ, where a is as large as possible; P may be empty. The digits V contribute at least r − 1 single runs at the end of the next word, so a tends to infinity. Once a ≥ 2,

    P′ = R(P) followed by the one symbol a + b,        a′ = r − b.

Let p = |P|, and let e be the number of equal neighbours inside P. Then |R(P)| = p − e, so p′ = p − e + 1. At most e entries of R(P) are larger than 1, so R(P) has at most 2e + 1 runs. Hence p″ ≤ 2e + 3. Also p″ ≤ p′ + 1 = p − e + 2. A third of the first bound plus two thirds of the second gives p″ ≤ (2p + 7)/3, which is less than p when p > 7. So p ≤ 7 from some generation on.

**Step 3: P without its last symbol ends up alternating between 111 and 31.** From some generation on, the last symbol H of P is larger than 7, while the others are run lengths inside an earlier P and so at most 7. Write P = QH. Then H is a run of its own, and

    Q′ = R(Q) followed by 1.

- *If some Q has no two equal neighbours*, then R(Q) and Q′ consist of ones only. If Q′ has m ones, the next word is (m, 1). For m ≥ 2 it is followed by 111. For m = 1 the word 1 goes on to 11, 21, 111.
- *Otherwise every Q has equal neighbours.* Then the length never rises, so it becomes constant, m, with exactly one pair of equal neighbours each time. Then R(Q) consists of ones and a single 2. So every later Q consists of ones and one 2, ends in 1, and has at most 3 runs; having m − 1 runs, it has m ≤ 4. For m = 4 it must be 1211 or 1121, and 1211 → 1121 → 2111, which has two pairs. For m = 3 it must be 211, which gives 121 with none. For m = 2 it would be 21, which has none. So this case cannot last.

And 111 → 31 → 111.

**Step 4: the count.** From then on K is either 1 1 1 H 1ᵃ or 3 1 H 1ᵃ, alternately, with H ≠ 1 and a ≥ 2.

- If K = 1 1 1 H 1ᵃ, the word W begins like the K before it, with 3, so b = 0. K has 3 runs, and r′ = r + 3.
- If K = 3 1 H 1ᵃ, W begins with 1, so b = 1. K has 4 runs, and r′ = r + 4 − 1.

So r rises by 3 and L = 2r by 6, every time. From 1, generation 7 has K = 1 1 1 7 1⁸, with H = 7 ≠ 1, and generations 7 and 8 have 18 and 24 symbols; the same alternation runs from there. ∎

[code/infinite_slip.py](code/infinite_slip.py) tests every formula above on all 9,840 words of up to 8 symbols from 1, 2, 3, and on 3,000 larger ones. The first settle by generation 9 and the second by generation 13.

## 2. When does a finite slip notice that it is finite?

**[Theorem]** If a word has at most S + 1 runs, one step with slip S gives the same word as infinite slip. *Proof.* With r ≤ S runs the two rows do not overlap. With r = S + 1 they overlap in one column, which reads the last length and then the first digit, as before. ∎

By part 1, the start 1 has 3t − 9 runs at generation t ≥ 7. So slip S and infinite slip agree up to about generation S/3. [Finite] For all S from 12 to 259 the first difference is at generation ⌊S/3⌋ + 5 or ⌊S/3⌋ + 6. Then the counts begin to fall between the digits, and exponential growth starts [Empirical]:

| S | First difference | Growth per step, last ten steps before 4 × 10⁸ symbols | The ten before | The ten before |
|---|---|---|---|---|
| 64 | 26 | 1.26542 | 1.26549 | 1.26547 |
| 256 | 90 | 1.26541 | 1.26542 | 1.26536 |
| 1,024 | 346 | 1.26541 | 1.26532 | 1.26482 |
| 4,096 | 1,370 | 1.26541 | 1.26521 | 1.26106 |

So the limits do not commute, if the measurements can be trusted. For a fixed generation t, large S gives infinite slip, and L(t) to the power 1/t tends to 1: **proved**. For a fixed large S, the growth per step seems to settle near 1.2654: **measured**. For S = 0 to 3 the growth is proved to be exponential; for no larger S is it.

## 3. Why 1.2654?

### Exact bookkeeping

Take a circle, so that there are no ends. Let v(i) be the digit of run i, and c(i) the count written before it, which is the length of run i + S. In the next word:

- each old digit v(i) sits in one run, of length 1 + [c(i) = v(i)] + [c(i+1) = v(i)], where [ ] is 1 if true and 0 if not;
- between it and the next old digit there is one more run, the single count c(i+1), exactly when c(i+1) differs from both v(i) and v(i+1).

So the number of runs is multiplied by exactly 1 + (the share of gaps with such an extra run).

### The model [Heuristic]

**Assumption:** for large S, the counts near a place are independent of the digits near it, because they come from far away. Counts may still be correlated with their neighbouring counts, and digits with digits.

Let p(j) and q(j) be the shares of j = 1, 2, 3 among the digits and the counts. Neighbouring digits differ, so the two ways for a count to merge exclude each other, and

    growth = 2 − 2 (p(1)q(1) + p(2)q(2) + p(3)q(3)).

To close the equations one has to follow blocks of k neighbouring counts and k neighbouring digits, extending a block of counts by one with the usual Markov rule. Nothing is fitted. [code/slip_blocks.cpp](code/slip_blocks.cpp):

| Block length k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Growth per step | 1.2674851 | 1.2655083 | 1.2653974 | 1.2654096 | 1.2654103 | 1.2654103 | 1.2654103 |

Different starting tables lead to the same values. [The limit rule](SLIP_LIMIT.md) studies k → ∞: it has a steady state (draft proof), with growth 1.26541030380713 (numerical).

### Tests

[code/slip_dependence.cpp](code/slip_dependence.cpp) runs circles of up to 230 million runs. All outputs are in [data/large_slips.txt](data/large_slips.txt).

| | Growth per step |
|---|---|
| Model | 1.265410 |
| Fixed slips 64, 200, 1,000, 4,096 and 30,000, three starts each: mean | 1.265413 ± 0.000004 |
| A fresh random slip at every step, three starts: mean | 1.265403 |
| Counts shuffled at every step, two starts: mean | 1.267486 (k = 1 of the model: 1.267485) |

- **The random slip** makes counts and digits independent on purpose. It gives the same growth as the fixed large slips. So at this accuracy the model's assumption costs nothing.
- **Shuffled counts** are what k = 1 describes: independent, and without memory of their neighbours. The difference between 1.26749 and 1.26541 is therefore due to the order of neighbouring counts. For example, two neighbouring counts are never both 3: the count between two runs of length 3 would have to equal two different digits. Shuffling destroys that.
- **Small slips** should break the assumption, and they do. The dependence is the mutual information between three neighbouring counts and the three digits beside them, less what chance alone would give:

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 16 | 20 | 24 | 32 | 64 and more |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Growth − 1.26541 | +0.0381 | −0.0532 | −0.0008 | −0.0147 | +0.0002 | −0.0001 | +0.0017 | +0.0008 | +0.0011 | +0.0009 | +0.0005 | +0.0002 | 0 | 0 | 0 |
| Dependence (nats) | 0.83 | 0.39 | 0.18 | 0.06 | 0.03 | 0.007 | 0.002 | 4·10⁻⁴ | 1.6·10⁻⁴ | 9·10⁻⁵ | 3·10⁻⁵ | 7·10⁻⁶ | 2·10⁻⁶ | 2·10⁻⁷ | not seen |

The growth differences are measured over 12 steps at about 7 × 10⁷ runs and are uncertain by about 0.0001; for S = 0 to 3 the exact constants are on the [main page](SLIPPED_COUNTS.md). The dependence falls roughly exponentially, by about a quarter for each further place. This explains why the growth constant swings for small slips and then levels off.

### The shuffled constant is an exact number, but not one of ours

**[Theorem, for the k = 1 equations]** Their solution 1.2674851237… is a root of the irreducible polynomial

    18x¹² − 87x¹¹ + 56x¹⁰ + 341x⁹ − 464x⁸ − 928x⁷ + 3652x⁶ − 7712x⁵ + 14208x⁴ − 18816x³ + 14848x² − 6144x + 1024.

*Proof.* Eliminate the unknowns with exact arithmetic: [code/shuffled_constant.py](code/shuffled_constant.py). ∎ Its first coefficient is 18, not 1, so the number is not an algebraic integer. The growth constant of a finite grammar always is one, being an eigenvalue of a matrix of whole numbers. So shuffled counts cannot grow at the rate of any finite grammar like those of the [main page](SLIPPED_COUNTS.md).

## Open

- Prove that for all large S the growth per step stays above some constant larger than 1. That would settle that the two limits differ.
- Prove that far-away counts become independent, and that the model has exactly one solution for each k, and for k → ∞.
- For which S does a finite grammar exist? It is known only for S ≤ 3.

## Reproducing

| Script | What it does | Time |
|---|---|---|
| [code/infinite_slip.py](code/infinite_slip.py) | Parts 1 and 2; `full` for all words of 8 symbols | 15 s; 30 s |
| [code/overhang_growth.cpp](code/overhang_growth.cpp) | The table of part 2 | 1 min |
| [code/slip_blocks.cpp](code/slip_blocks.cpp) | The model | 1 s for k ≤ 5; 1 min for k = 7 |
| [code/slip_dependence.cpp](code/slip_dependence.cpp) | Growth and dependence on circles | seconds per run |
| [code/shuffled_constant.py](code/shuffled_constant.py) | The polynomial | seconds |

CI runs `nc-closure-infinite-slip` and `nc-closure-slip-model` on every push.

[Back to slipped counts](SLIPPED_COUNTS.md) · [Research index](../README.md)
