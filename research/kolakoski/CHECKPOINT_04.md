# Kolakoski checkpoint 4 — Does recursive smoothness force symmetry?

**Theorem.** No finite number of circular run-length tests forces the half-turn symmetry of checkpoint 3. At each fixed depth, even arbitrarily close to the highest possible bias, there are closed walks with a nonzero excess after the transformation F. There are also walks arbitrarily close to that same bias with zero excess after F.

**Scope.** These statements allow general closed walks. The number of tests is chosen before constructing the walk. A different walk can be used for each number of tests. No periodic counterexample passes infinitely many tests. We have not settled the density of the actual Kolakoski sequence, a claim about infinite smooth words, or eventual symmetry of exact simple maximizers.

## A small counterexample

Use input 11212212 on a circle. Its successive run-length lists, up to rotation, are 211211, 1212 and 1111. Three tests succeed. The halves 1121 and 2212 differ.

At depth three, initial phases 001 return to themselves, producing 27 digits with 14 ones. The transformed phases 101 also return, producing 27 digits with 13 ones. Neither output is balanced. The example is a closed walk, with no assumption of simplicity. The file examples.csv supplies both balanced and unbalanced transformed examples for each test depth from 1 through 8, all with unequal input halves and positive original excess.

## Model and notation

The Kolakoski sequence 122112122… lists its own run lengths. Each decoder reads a digit x, writes x copies of the current symbol, and switches symbol. Bit 0 means the next symbol is 1, bit 1 means 2. In a stack of n decoders the phase vector forms the state. A move consumes one input digit. We allow arbitrary inputs.

For a nonempty closed walk W let L be final length, D the number of ones minus twos, and r(W)=D/L. Write b_n for the maximum of r. It is attained on a simple cycle by decomposing walks and taking a length-weighted average. The ones fraction is (1+r)/2. These are bounds for a larger class than the one sequence we care about.

Circular smoothness of order h means h successive circular run-length lists exist with entries in {1,2}. A constant circle fails at its next test. For d ≥ 3 set n=d+h. Projecting a closed walk at n onto the last d decoders produces an input passing h tests. Every dropped decoder alternates its runs and returns to its starting phase, so the circular seam is legitimate. Conversely one can prepend h decoders to a passing walk, rotating the origin to align run boundaries. Boundaries at the coarsest level induce boundaries at all finer levels. Each circular list of runs has even size. Thus the underlying labeled walk is recovered up to rotation. The last three phases and final totals are respected.

In particular all constructions below project to walks with the required smoothness. A condition on the lifted walk that is preserved under projection need not be reflected back if the projection forgets state information. The half-turn criterion used here does lift. If the projected walk agrees with its twin after a shift, that shift preserves every input symbol and hence every circular run boundary. It descends to a rotation of the derivative, recursively. The inserted phases are fixed by the shift since the first output symbol of each inserted run determines its starting phase. Thus the lifted walk agrees with its twin as well.

## Ingredients from checkpoint 3

The graph is strongly connected. On the first-bit-zero half, input 2 followed by undoing input 1 induces the next stack's input-1 move P. Two successive ones induce QP, where Q is that stack's input-2 move. Together they generate both moves. These maps are permutations by the decoder recursion, so inverses can be realized with positive powers. Induct from the one-state graph and use one input to exchange halves.

Write the final three phases as a,b,c, with bit addition modulo two. The following operations leave earlier phases unchanged.

* C flips c and complements output.
* T flips b and c. For closed walks D(TW)=D(W), since the final input word has even length and its alternating sum changes sign on complementation while the final starting sign flips too.
* F replaces a,b,c by 1−a,b,c+b. This involution commutes with input moves. Complementing the word of length k leaving level a changes the next length m into 3k−m. Its parity change equals the toggle of b, accounting for the correction to c.
* R reverses a path and complements all phases. Each decoder reproduces its old output backwards since its last used symbol is opposite its terminal phase. R therefore preserves L and D and reverses the order of concatenation.

Define X(W)=D(FW). Direct substitution gives FT=CTF and FR=CRF, so X changes sign under both T and R. The latter holds even for open paths. All counts add along concatenated paths.

A self-twin walk is one whose T image is a cyclic rotation of its labeled state walk. It necessarily has X=0. For simple cycles this rotation is a half-turn. A nonsimple walk may be a repeated period, so use the rotation definition throughout.

## Theorem 1 — Both zero and nonzero X can approach the optimum

First there are positive-bias walks at every n ≥ 3. Choose a path P from s to Ts. Its last decoder consumes an odd number m of digits because its phase flips. The closed walk P followed by TP has length 3m and hence odd, nonzero D. Apply C if needed. Call the positive walk U. Then X(FU)=D(U)>0.

Let W attain b_n. If X(W) is nonzero we are done for the asymmetric case. Otherwise insert a trip from the base of W to the base of FU, one or two laps of FU, and a fixed return path. At least one of these two choices has nonzero X because their difference is D(U). Repeat W arbitrarily many times before that trip. The resulting ratio tends to b_n with X still nonzero. No rotation can identify these walks with their twins.

For zero X take the edge E labeled 1 from all-zero phases to all-one phases. RE=E, so X(E)=0. Choose a path H from all-one to all-zero through an arbitrarily large number of laps of W using fixed connecting paths. RH has the same endpoints as H. The closed walk E H E RH has X exactly zero. Its original bias tends to b_n because R preserves the output counts.

This establishes two equal suprema. It does not say both are attained. The second construction gives reversal symmetry up to rotation, which is different from the twin symmetry.

## Theorem 2 — Exact price of requiring twin symmetry

Let s_n be the supremum of r over self-twin walks. Then

    s_n = max_W 2D(W) / (L(W)+L(TW)).

For a self-twin walk this expression is its own bias. Conversely take W based at s, a path P from s to Ts and H consisting of many laps of W followed by P. The closed walk H TH is its own twin after a half-turn. Its bias approaches the displayed expression. The maximum on the right exists on a simple cycle by additivity and positive denominators.

Let m be the length entering the last decoder and e its signed excess divided by m. Then L=m(3−e)/2 and L+L(TW)=3m. At an ordinary maximizer e ≥ 0, since a shorter twin would strictly improve its positive bias. Also e ≤ b_(n−1) by truncation. Thus

    b_n (1 − b_(n−1)/3) ≤ s_n ≤ b_n.

In particular forcing this symmetry alone cannot drive the bound to zero unless the unrestricted graph bounds already tend to zero. This statement applies to suprema over closed walks. Exact self-twin simple maximizers may be absent even when s_n=b_n, as at depth 3.

## Theorem 3 — A robust version of asymmetry

To rule out the possibility that X is merely a tiny seam effect, define

    j_n = sup_W min(r(W),r(FW)).
    j_n = max_W (D(W)+D(FW)) / (L(W)+L(FW)).

The second formula follows because a weighted average dominates the minimum. Conversely concatenate many laps of W, a connecting path, equally many laps of FW and a return path. Applying F swaps the roles of the long sections. Both ratios approach the same weighted average. The maximum in the second line is attained on a simple cycle. The simultaneous supremum in the first line may require a limit.

Take W maximizing ordinary bias. Replace it by RW if necessary to make X nonnegative. The length leaving level a is common to W and FW. The final two levels each expand length by a factor between one and two, so L(FW) ≤ 4L(W). Hence

    b_n/5 ≤ j_n ≤ b_n.

A sharper lower bound is b_n/(1+K), where K is the product of (3+b_i)/(3−b_i) for i=n−2,n−1. Each expansion factor is (3−e_i)/2 with |e_i| ≤ b_i by truncation and final complementation. This proves the sharper bound. In particular j_n is nonincreasing by dropping the first decoder for n>3, which commutes with F. The two bounds vanish together. A positive fraction of the available bias can survive on both paths at every finite depth. This is a relative guarantee, not an absolute lower bound independent of depth.

## Finite checks

The following percentages refer to the maximum signed excess per digit, not the frequency of ones.

| Depth n | Twin supremum as % of maximum | Joint supremum as % of maximum |
|---:|---:|---:|
| 3 | 100 | 100 |
| 8 | 100 | 50.62 |
| 11 | 99.8382 | 75.34 |
| 13 | 99.9494 | 78.71 |
| 18 | 99.9951 | 73.74 |
| 19 | 99.9901 | 72.95 |
| 20 | 99.9931 | 72.91 |
| 21 | 100 | 72.33 |

At 14 of 19 depths the twin supremum equals the ordinary bound. At 13 of those depths the simple maximizers themselves are self-twins, as checked in checkpoint 3. At depth 3 the two simple maximizers exchange under T. At depth 21, b_21=s_21=35/20877 and j_21=392/323289. At depth 20 the paired bias is 387/189380 versus 387/189367 unrestricted. No trend or universal constant is inferred from these finite observations.

## Reproduction and context

Run `sh code/check_scales.sh` from the [project directory](README.md) with GNU C++17 and Python 3.9+ and assertions enabled. The script builds temporary executables, checks every depth from 3 through 21, and compares four checkpoint 4 tables before running checkpoint 5.

* paired_bound.cpp reads the first three columns of rates.txt from checkpoint 2, certifies the ordinary bound, and tries the paired ratio from an ordinary optimizer. This candidate worked at all tested depths. It is not presumed to work in general.
* joint.cpp optimizes the combined ones fraction of W and FW, then converts it to signed bias. For both programs, a vertex potential bounds each edge's numerator times the candidate denominator minus its denominator times the candidate numerator by the potential increase. Summing proves the upper bound. A cycle of equality edges proves attainment for the additive objective. Removing zero-indegree vertices detects such cycles.
* bounds.csv and joint.csv contain exact fractions. compare.py checks the inequalities with rational arithmetic and writes ratios.csv. witnesses.py directly reconstructs examples.csv independently of the graph optimizers.

For prior graph bounds and the distinction between paths and smooth inputs see [Michael Rao's transducer notes](https://www.arthy.org/kola/kola.php). For the infinite-word context see [Mitchell, Walton and Whittaker](https://arxiv.org/abs/2611.06878). No priority claim is made for these deductions.

## Next question

The constructions use unrestricted connecting paths. The strongest next test is to count how long these connections must be as a function of smoothness depth, and whether the actual self-generating prefix can realize them at the required positions. The proofs here exploit taking arbitrarily long repetitions at each fixed depth. They give no uniform control when the number of smoothness checks grows with the observed prefix length.
