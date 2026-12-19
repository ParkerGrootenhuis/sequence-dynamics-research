# Uniqueness and convergence for the triples look-and-say rule

The rule throughout is that a run of length three is replaced by one copy of its digit; lengths one and two use ordinary look-and-say. The seed is 1. This note continues the earlier stationary-signal analysis. It gives exact obstructions to global uniqueness and finite-word closure, a continuous affine formulation of the fair bulk transformation, and independent exact finite-step calculations for that transformation. It does not establish seed-specific convergence or the exact requested constants.

## 1. Two different transformations

The temporal two-run transducer has states A=(0,0), B=(0,1), C=(1,0), D=(1,1) with coordinates m,h. For input x, define q=(1-m)(1-x), m'=m XOR x, h'=(1-h)(1-q), y=h XOR q. Its table is

| State | Input 0 | Input 1 |
|---|---|---|
| A | A,1 | D,0 |
| B | A,0 | C,1 |
| C | D,0 | B,0 |
| D | C,1 | A,1 |

The bulk transformation K takes a stationary law of the two-sided input signal, chooses m fair independently of the entire input, determines h stationarily, and takes the stationary output law.

The edge transformation F starts the machine in B on a one-sided input z. It discards the first h output bits, through the first output 1 (here h denotes a waiting length, not the state coordinate). This length is 1 for input starting 1, 2 for 00, and 3 for 01. The time until the next leading-11 event is W(z)=h+2, hence either 3,4,5. The edge input from seed 1 is the alternating stream z0=(01)^infinity.

These are different transformations; an invariant distribution of K does not determine the invariant distributions of F.

## 2. Exact obstruction to global edge uniqueness, including dyadic periods

Let a=010001 and b=0101101010001. Both, fed in state B, return to B. Their outputs are 001010 and 0010101101010 respectively. Both input blocks end in 001, and each output is exactly 001 followed by the input block without its last three letters.

Consequently for ANY infinite concatenation z of a,b, the full output is 001z. Thus F(z)=z and W(z)=5. There are uncountably many distinct signals of this form: a and b differ before the shorter block ends, so distinct block sequences give distinct signals. In particular z=(abb)^infinity is an exact fixed point with a period of 32, a power of two.

For another example, let u=(0110100011010101)^infinity and v=(1010101011010001)^infinity. Over the displayed 16-bit period, the machine starting in B returns to B and emits respectively 0011010101011010 and 1011010001101010. Discarding the first 3 and first 1 bits respectively proves F(u)=v and F(v)=u. Their waiting times are 5 and 3, so the mean wait is 4. Both signals also have dyadic periods.

Each fixed point yields an invariant point mass, and the two-cycle yields an invariant two-point measure. Their run growth constants, if the corresponding signals drive the advancing edge, are 2/5 and 1/2. All convex mixtures of the invariant measures are also invariant. No assertion is made that these signals are accessible as limits of the seed-1 orbit. These are counterexamples to *global* uniqueness, even on dyadic-period signals and even when requiring a wait of 3 to be followed by a wait of 5.

Furthermore, F needs at most three additional bits to produce any output prefix. Given any one of these exact periodic examples, any finite number of its waiting times can be reproduced by a finite prefix of that example followed by the alternating stream. Hence uniform convergence on all eventually alternating-tail streams cannot be justified merely from their common eventual tail. This does not disprove convergence from the specific alternating seed.

## 3. The fair bulk transformation is a continuous affine map

For stationary input x indexed by all integer times and an independent fair m_0, define m_t in both directions by m_{t+1}=m_t XOR x_t. This defines a stationary joint process, with m_t a fair bit independent of the entire input for every t. Define q_t=(1-m_t)(1-x_t).

If q contains occurrences of 1 in the past, define the coordinate h_t by the last such occurrence: the rule resets h to 0 immediately after q=1 and toggles it on q=0. For a stationary q process, the event that q contains a 1 somewhere but has a first occurrence has probability zero, by stationarity; thus almost surely either there are infinitely many past occurrences or q is identically zero. On q identically zero, choose the alternating h process with a fair initial phase. The resulting joint process is stationary.

This gives a unique *output marginal law* K(mu): on the reset component h is forced, and on the no-reset component y=h must be a stationary alternating signal, irrespective of any permitted conditional phase correlations. The map is affine because a mixture of input laws induces the corresponding mixture of the output laws by this construction.

To prove weak continuity, fix an output word length k and approximate it by supplying independent fair initial m,h at time -M; process the finite input window through time k-1. The marginal for this truncated output word depends linearly and continuously on a finite input marginal.

Couple this calculation to the exact stationary construction by sharing m and the input. If any q=1 occurs during times -M,...,-1, h has coalesced by time 0. On the event that there is no such past reset but q=1 somewhere in times 0,...,k-1, the total probability is at most k/(M+1): a reset preceded by M zero bits can occur at most once in any M+1 consecutive positions, so its stationary probability is at most 1/(M+1).

The remaining event E is q=0 throughout -M,...,k-1. Conditional on E, the truncated output is a fair alternating k-word. The exact output is also alternating but its conditional phase could be biased. Let E' be the one-time-translated event, q=0 throughout -M+1,...,k. The two events differ only at a reset preceded or followed by M+k zeros, so Pr(E symmetric difference E') <= 2/(M+k+1). Since h_1=1-h_0 on E and the joint process is stationary, the absolute difference between Pr(E,h_0=0) and Pr(E,h_0=1) is at most Pr(E symmetric difference E'). Thus the contribution to the total variation error on E is at most 1/(M+k+1).

Combining the three cases gives a uniform total variation error bound on the k-word law of at most k/(M+1)+1/(M+k+1). It tends uniformly to zero, so K is continuous for the topology of convergence of finite word marginals.

An exact existence proof follows immediately from compactness: take the average of mu,K mu,...,K^(n-1) mu. The difference between applying K to this average and the average itself is (K^n mu-mu)/n, by affinity. Any subsequential weak limit is invariant. If there is only one fair invariant output law, these averages converge from every starting stationary input law. This proves Cesaro convergence CONDITIONAL on uniqueness, not uniqueness itself or unaveraged convergence. It also does not justify replacing deterministic seed phases with random fair phases.

## 4. No closed recursion on any fixed finite correlation depth

Even with a dyadic temporal period, no four consecutive zeros, and no five consecutive ones, the k-word statistics of an arbitrary stationary input law do not determine the output pulse density of K, for ANY k.

Here is an explicit construction. Write B=110, D=10. Choose an even integer a sufficiently large compared with k, with N=6a+4 a power of two. Such a can always be found by taking N=4^j, j>=2. Compare the uniform cyclic laws on

    U = B^a D B^a D
    V = B^(a+1) D B^(a-1) D.

Their lengths are N. Each consists of the same number of B blocks and two D blocks, with identical periodic B backgrounds. Choose a>=2k. A k-window can meet at most one defect D, and every window meeting that defect occurs with identical multiplicity in each word. The other windows are portions of the B background: their counts by the three starting phases agree because the same number of B blocks and identical neighborhoods of the two defects have been used. Thus U,V have exactly the same k-word statistics (and hence all shorter marginals).

For a periodic q of period N with at least one 1, let Q be the number of ones in q and J the number of odd-length zero gaps between successive ones (gaps of length 0 included and even). After any q=1, h resets to 0. In a following zero gap of length d, y has floor(d/2) ones. The next q=1 contributes 1-(d mod 2) ones. Thus the total number of ones in y over a period is

    (N+Q-3J)/2.

For the two possible fair phases of m in an input B^c D B^d D, q has a block of c+1 regularly spaced ones in one phase and d+1 in the other. Consecutive q ones within that group are separated by a distance of 3, giving even zero gaps. The remaining zero gap has length 3d+3 or 3c+3. Therefore over the two phases Q_total=c+d+2 and J_total=2 when c,d are both even, but J_total=0 when both are odd. Under fair averaging,

    p_out = 1/2 + (Q_total-3J_total)/(4N).

U has c,d even, V has c,d odd. So their fair output pulse densities differ by exactly 3/(2N), despite having identical length-k marginals.

For instance k=5, N=64, a=10 gives p_out(U)=9/16 and p_out(V)=75/128. This proves failure of exact **universal finite-word closure**, not the impossibility of a finite hidden-state representation of a particular invariant law, nor nonuniqueness of fair stationary bulk laws. The example laws are not asserted to be seed-selected or invariant.

## 5. Exact iteration of K on periodic laws

Unlike earlier truncated Markov calculations, the calculation in verify.py uses the exact affine map K with rational weights. For each cyclic input word w, double its period if needed so the number of input pulses and period length are both even. For each choice of m at the beginning of the period, process one copy to synchronize h if there is any q reset, then a second copy to obtain the periodic output. If q never resets, either alternating output phase gives the same cyclic law. The two output necklaces have equal weight, so after n steps the distribution is a finite exact mixture with weights integer multiples of 2^(-n).

The results in results.txt and results21.txt are exact rational evaluations of the mean pulse density, not simulated generations of the growing seed and not approximations to K. The measures after a finite number of steps need not be invariant. Agreement from different initial necklaces is evidence for attraction; it does not prove contraction or convergence.

## 6. What would imply the requested constants

For the deterministic edge let nu_n=(1/n) sum of point masses at F^i(z0), i=0,...,n-1. Since F is continuous, every weak subsequential limit is F-invariant. If all such limits agree on the mean waiting time w=integral W dnu, then R_t/t -> beta=2/w. It suffices to prove unique ergodicity on the specific orbit closure, or the weaker equal-mean condition on its subsequential visit measures. Global uniqueness cannot hold by section 2.

For a fair stationary bulk law mu with pulse density p=mu(x_0=1), the earlier balance identities give gamma=7/4+p/6, and q_digit=3-9/(2 gamma). The asserted phase fairness is essential to this formula. Space-time empirical distributions over the growing triangular domain have stationary subsequential limits under both time and pair shifts, because the boundary contains O(t) cells whereas the domain contains order t^2 cells. But their limiting phase fairness and the identification of their input law with the K-invariant law are still unproved. Even establishing convergence of the triangular aggregate gamma does not on its own establish the pointwise limit L_t/R_t without an additional uniformity argument.

If both pointwise limits do exist with fair bulk mu and actual edge mean w, the three constants are exactly

    beta = 2/w
    gamma = 7/4 + p/6
    alpha = beta * gamma = (21+2p)/(6w).

In particular one stationary bulk law is insufficient by itself: the edge measure is another object. Uniqueness of the fair bulk fixed point is still open in this investigation. "Open" refers to this ongoing derivation, not a claim about the mathematical literature. The exact iterations above suggest that using the continuous affine map K rather than a finite-order Markov closure is the more direct route to a proof.

## Reproduce

Run python3 verify.py --verify-only for the finite exact checks. Run python3 verify.py --depth 17 or --depth 21 for exact phase-ensemble iterations. No external Python packages are required. The proof of the all-k statement is algebraic; the finite checks merely illustrate it.
