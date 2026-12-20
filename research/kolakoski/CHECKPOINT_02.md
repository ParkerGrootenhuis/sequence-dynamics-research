# Kolakoski checkpoint 2 — What does leaving the best loop cost?

**Question.** Can departure from the loops with the most ones force a quantitative improvement in the density bound? Yes at each of the tested depths. The unmodified method has a structural weakness. A symmetry can send the best loop to a disjoint loop with nearly the same bias. Treating the two together removes this particular weakness.

**Status.** The symmetry and the loss argument below are mathematical deductions. The numerical checks cover depths 3 through 21, inclusive. The conjecture that the frequency of ones tends to one half remains open here. There is no claim to a new record bound or to priority.

## Model and context

Start with the infinite word 122112122… whose run lengths reproduce it. A level reads a 1 or 2, writes that many copies of its current output symbol, then switches between 1 and 2. The depth-d graph stacks d levels with one phase bit per level. It allows arbitrary input. An edge consumes one input symbol and produces an output of length l containing k ones. The true sequence travels through this graph at every depth.

Let B_d be the largest ratio of ones to length around any directed cycle. Let b_d = 2B_d − 1, the largest excess of ones over twos per output symbol. This normalization is twice the previous checkpoint’s excess over 1/2. The sequence of bounds is nonincreasing because forgetting input-side levels projects closed walks to closed walks. Flipping just the last phase interchanges ones and twos. Cutting off the two ends of a long path costs only bounded error at fixed depth after removing cycles. Hence b_d tending to zero would prove the conjecture.

Chvátal and Rao provide the prior graph-bound context. Rao already reports depth 33 and investigates rates of convergence. Here we study the cost of excursions from the best loops, using their symmetry and smoothness restrictions. A targeted search did not establish whether this specific combination has appeared before.

## A partner loop with exactly the same excess count

**Theorem.** At any depth ≥ 2, flip the final two phase bits. This pairs closed walks while preserving the input labels and the signed output count D = number of ones minus number of twos.

**Proof.** Let u be the word immediately before the final expansion. Its length m is even, since the last phase returns to its initial state. The penultimate phase flip replaces each u_i by 3 − u_i without changing the number of symbols reaching the final level. The last phase flip reverses all signs in the alternating sum giving D. Consequently

    D* = sum_i (−sign_i)(3 − u_i) = D
    L* = 3m − L.

The constant term cancels because the signs alternate over even m. The phase transformation also commutes with every state transition. The two walks can have distinct lengths even though they have the same D. They are cycles of the relaxed graph, not asserted to occur periodically in Kolakoski.

**Finite.** At five depths the minimizing alternative in the departure calculation below is attained by the disjoint partner. The table gives lengths in final output symbols. The final column measures the gain in the penalty per unit of outside output, not an improvement factor in the density bound.

| Depth | Best L | Partner L* | Common D | Gain after pairing |
|---:|---:|---:|---:|---:|
| 11 | 1,234 | 1,238 | 14 | 18.56× |
| 13 | 3,952 | 3,956 | 32 | 100.00× |
| 18 | 61,761 | 61,767 | 189 | 147.34× |
| 19 | 60,555 | 60,567 | 153 | 112.24× |
| 20 | 568,101 | 568,179 | 1,161 | 119.12× |

At the other 14 tested depths, including 21, the partners are themselves maximizing and the gain is exactly one. At depth 18 a closed walk avoiding every maximizing edge retains 61761/61767 of the best bias. Counting departures without measuring their cost can greatly overstate the improvement.

**Theorem.** Put δ = (3m − 2L)/m, the signed bias of u. For a positively biased maximizing cycle δ ≥ 0, because otherwise the partner is shorter. When the partner avoids all maximizing edges, the relative loss on it is 2δ/(3+δ), at most 2b_(d−1)/(3+b_(d−1)). Thus if the bounds converge to balance and such disjoint partners persist, a fixed positive relative penalty for every unpaired departure is impossible.

## Exact cost of departures

Take B_d=p/q. Initially mark every edge lying on a maximizing cycle. For the paired test also mark the partners of those edges. For a closed walk let U be output length on unmarked edges, K its total ones and L its total length. Compute the largest a/b for which

    pL − qK ≥ (a/b) U.

The equivalent relative penalty is ρ = 2a/[b(2p−q)]. Thus D/L ≤ b_d (1 − ρ U/L). This controls a whole closed walk. Individual unmarked edges need not have any local penalty.

**Certificate.** The checker finds integer potentials h on the graph satisfying

    b(qk − p l) + a l [edge unmarked] ≤ h(end) − h(start).

Telescoping proves the inequality. An unmarked edge on a cycle of equality certifies sharpness. First using zero penalty identifies all maximizing edges via strongly connected components of equality edges. The check then runs separately with and without pairing. Arbitrary finite paths have a bounded endpoint correction for fixed depth.

## Forcing departures with run lengths

A valid factor cannot contain three equal digits. Remove singleton runs at either end when forming its run-length description, since only those can be incomplete. Iterate on the retained run lengths. A triple at test number k is impossible for the output of k expansion levels. This is only a necessary test.

**Finite.** In both versions there is at most one marked outgoing edge at each state, verified by the checker. It follows each marked continuation to its first forbidden prefix. It also starts at every unmarked edge and follows its marked continuation. All these exclusions require at most three tests. For each such second block retain the ratio of its first edge’s length to its longest permitted total length. Let F be the minimum. Every cycle lifted through three more levels can be divided at its unmarked edges into such blocks. An all-marked cycle is excluded by the first test on marked continuations. Therefore U/L ≥ F. The computation uses the actual edge lengths, not a conversion from step counts.

## A weaker target than uniform contraction

**Finite.** For each d from 3 through 21 the paired certificates give

    b_(d+3) ≤ b_d (1 − ρ_d F_d) ≤ b_d − b_d²/125.

The last constant is a convenient rounding chosen after inspecting the finite results. The smallest measured ρF/b_d was about 0.008181 at depth 21. The bound is conservative. At depth 18 the certified relative drop from this mechanism is only 0.00607%, whereas direct deeper optimization gives a much larger drop. Pairing helps explain the obstruction but is far from capturing the whole improvement.

**Theorem (conditional implication).** It would suffice to prove a bound b_(d+j) ≤ b_d − c b_d² for any fixed c > 0 on an unbounded set of depths, allowing a finite positive j that can vary with d. Indeed the nonincreasing nonnegative b_d has a limit b. Taking limits along those depths gives b ≤ b − c b², forcing b = 0. No extrapolation from the table justifies that premise.

**Next experiment.** At depth 21 the partner trick adds nothing. Analyze the nearly optimal competing cycles that remain, especially those with long excursions and short forbidden input factors. Test a penalty for entire excursions, including its length in the marked region, rather than multiplying two minima potentially witnessed by unrelated paths. The key open difficulty is to obtain estimates independent of the growing graph.

## Verification

Run `sh code/check.sh` from the [project directory](README.md). See [code/](code/) for the programs and [data/](data/) for the reference tables.

The verifier reconstructs all graphs directly. No optimizer is needed to trust the proposed numbers. The file rates.txt contains d, p, q, then a,b without and with pairing. Results rows contain d, pairing flag, p,q,a,b, numerator and denominator of F, longest allowed marked segment and maximum number of tests. Each twins row gives depth, input period, L, L*, D and the number of partner edges already maximizing. The CSV reports dimensionless ratios, not percentages. The optional search source paired.cpp discovers proposed rates using cycles and potentials. With cycles.txt present it searches paired rates through depth 19 by default. The exact verifier is faster than rediscovery.

## Sources

- [Vašek Chvátal, Notes on the Kolakoski Sequence](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1993/93-84.html)
- [Michaël Rao, Trucs et bidules sur la séquence de Kolakoski, section 1.1](https://www.arthy.org/kola/kola.php)
- [The full Kolakoski shift is topologically transitive](https://arxiv.org/abs/2611.06878)
