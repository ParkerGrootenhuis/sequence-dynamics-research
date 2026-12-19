# Look-and-say with triples reduced to one digit

Start with row zero equal to `1`. Read each maximal run from left to right. Write its count followed by its digit for lengths one and two. For length three write only the digit. For example, `111 22 1` gives `1 22 11`, so the first departure from ordinary look-and-say occurs at row five.

| Row | Word | Digits | Runs |
|---:|---|---:|---:|
| 0 | `1` | 1 | 1 |
| 1 | `11` | 2 | 1 |
| 2 | `21` | 2 | 2 |
| 3 | `1211` | 4 | 3 |
| 4 | `111221` | 6 | 3 |
| 5 | `12211` | 5 | 3 |

Run these commands from this directory with Python 3.10 or newer. The [sample](first20.tsv) gives the row index, word, digit count and run count.

```sh
python3 sequence.py 20
python3 -m unittest -v test_sequence
python3 growth/verify_bounds.py
python3 stationarity/verify.py --verify-only
python3 resets/verify.py
```

## What grows linearly?

Write $L_n$ for the digit count and $R_n$ for the run count. A run of digit $d$ and length $u$ with right neighbor length $v$ has next length

$$1+[u=d]+[v=d].$$

Set $v=0$ at the right end. Each old run leaves its final digit, possibly retains a matching count and can receive a matching count from the right. A mismatched count at the left end starts a new singleton. Induction restricts all runs to `1`, `11`, `111`, `2`, `22`, `222`. Their neighbors influence their evolution.

The [growth certificates](growth/proof.md) give $(2n-1)/5 \le R_n \le (n+5)/2$. Since $R_n \le L_n \le 3R_n$, both counts grow linearly in order. For $G_N=\sum_{n<N}L_n/\sum_{n<N}R_n$, the stronger bound is

$$\frac95\le\liminf G_N\le\limsup G_N\le\frac{87}{47}.$$

The upper bound requires the C++ enclosure and both Python checks in the growth note. The shorter Python check alone gives the weaker upper bound $13/7$.

## Measurements and unresolved limits

| Candidate limit | Approximate value from finite experiments |
|---|---:|
| $\alpha=\lim L_n/n$ | 0.85737 |
| $\beta=\lim R_n/n$ | 0.46847 |
| $\gamma=\lim L_n/R_n$ | 1.83013 |

The existence of these limits remains unproved here. If they exist, $\alpha=\beta\gamma$. The [digit counts](digits/ratios.csv) sum to 3,147,171,983,847 ones and 3,711,765,936,733 twos over rows 1 through 4,000,000. The cumulative fraction of twos is about 0.541157535. The proposed 17:20 ratio would give $20/37$ or about 0.540540541. The [balance equations](digits/ratio_proof.md) explain why a local conservation argument encounters an obstruction. The finite discrepancy alone cannot exclude the proposed limit.

## How the research fits together

1. The [run catalogue](catalogue/README.txt) groups finite blocks by their responses to input from the right. The [entropy analysis](entropy/proof.md) bounds growth of the number of distinct blocks. Whether the seed has positive run entropy remains unresolved here.
2. The [four-state machine](models/analysis.md) tracks two neighboring runs over time. It yields an exact recurrence for successive leading `11` events, separated by 3, 4 or 5 steps. Each event adds a pair of runs over the next two steps. If the mean wait is $w$, then $\beta=2/w$. The [waiting-time checks](waiting_proof.cpp) test finite substitution and repeated-context obstructions. Compile with C++17 and optimization in a separate build directory.
3. The [stationary-law analysis](stationarity/proof.md) proves existence for a model with an independent fair binary phase. It also constructs distinct edge laws with mean waits of 4 and 5. Neither example establishes the long-term behavior of seed 1. The cubic in the first-order Markov calculation applies only to that approximation.
4. The [reset argument](resets/proof.md) proves exponential forgetting of one auxiliary state in a fair stationary law. It leaves the other binary phase unresolved. If the seed selects a fair bulk law and the pointwise mean converges to its mean, the density $c$ of odd islands gives $\gamma=37/20-c/10$. Establishing phase fairness, identifying $c$ and determining the seed's mean wait are separate problems.
5. The [variants](variants/README.md) apply say, digit-only, count-only or erasure to each run length 1–4. Only digit-only triples give linear growth; erasing triples gives a 6-cycle from `1` and apparently quadratic growth from some other seeds. These are finite computations.

## Reproduction notes

Run each linked note's commands inside its own directory. Python's standard library suffices for the quick checks above. NumPy, SciPy and SymPy are optional dependencies for the catalogue, entropy and statistical calculations. Use a C++17 compiler for the larger certificates and simulations. Keep assertions enabled. The large model arrays and generated catalogue tables can be regenerated locally. Saved text outputs document previous runs. The finite verification scripts complement the proofs and do not establish convergence by sampling.
