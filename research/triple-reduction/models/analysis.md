# A direct stationary-signal calculation for the triples rule

This note studies the modification of look-and-say that replaces three equal digits with one copy of that digit. The starting row is 1. It gives an exact temporal transducer, an algebraic first-order approximation, a theorem on existence of a fair stationary signal law, and numerical statistical predictions independent of long generation simulations. These predictions are not proved limits or bounds for the deterministic seed.

## 1. Exact two-run transducer

Index runs from the right, which always ends with digit 1. A run of digit d and length u has next length 1 + [u=d] + [right neighbour length=d]. A missing right neighbour contributes zero. Define an outgoing bit that equals one for 11 and 2 and zero otherwise.

Consider a pair consisting of a run of twos and the run of ones on its left. Let x be the input bit from the run of ones on its right, m indicate whether the run of twos has length two, and h indicate whether the run of ones on its left has length one. Align the latter indicator one time step ahead, so its input q comes from the already updated run of twos. Then

    q = (1-m)(1-x)
    m' = m XOR x
    h' = (1-h)(1-q)
    y = h XOR q.

Here q is the signal emitted by the run of twos after its update and y the signal emitted by the run of ones one step later. Time translations do not affect stationary probabilities. Taking A=(0,0), B=(0,1), C=(1,0), D=(1,1), the (next state, output) table is

    state  input 0  input 1
    A      A,1      D,0
    B      A,0      C,1
    C      D,0      B,0
    D      C,1      A,1

The table itself is exact and has no stochastic assumption.

## 2. Conditional exact formula for the mean

For a stationary space-time distribution let p be the probability that a run of ones emits a 1 (has length 2), and r the probability that a run of twos emits a 1 (has length 1). Let a be the probability that a run of ones has length 1 and d the probability that a run of twos has length 2. Equating the mean lengths before and after updating gives

    3a + p + r = 2
    2d + 2r + p = 2.

The two kinds of runs occur equally often, up to a boundary. The mean length gamma is therefore

    gamma = 11/6 + (p-2r)/12.

A fair phase means m is a fair bit independent of the whole input signal. Under this assumption r=(1-p)/2, and consequently

    gamma = 7/4 + p/6.

In a deterministic periodic input with an odd number of pulses in a period, the flag m reverses after that period. Over the doubled period it is exactly fair even conditional on any specified position in the old input word. This is one exact mechanism for fairness. It is not a proof that the expanding seed-1 sequence exhibits this property in its joint space-time averages.

If limiting run and digit frequencies exist, the fraction q_digit of digits that are 2 obeys q_digit=3−9/(2 gamma). Indeed, if there are R runs, B doubles, T triples, and e indicates a leading 1, then L'=2R−T and D'=(R−e)/2+B. Hence 2L'+L=D'+(9R+e)/2. Sum this identity or pass to convergent normalized limits. Under the fair-phase assumption,

    q_digit = (9+6p)/(21+2p).

## 3. A provably solvable first-order model

Treat the input as a stationary two-state Markov chain, with transition probabilities a=P(1|0), b=P(0|1). These new a and b are model parameters, distinct from the run probabilities in section 2. The input pulse density is p=a/(a+b). The previous input and four transducer states give eight states. Use the transition table to split the eight-by-eight stochastic matrix into M0 and M1 according to the output bit. If v is its stationary row distribution, then the output density is v M1 1 and output 01 frequency is v M0 M1 1.

Require these to agree with the corresponding input frequencies. Exact symbolic elimination (algebra.py) gives

    a² − ab − 4a − 3b² + 6b = 0
    a²b − a² + 4ab² − 10ab + 4a − b² + 2b = 0.

Introducing p=a/(a+b) yields, in the nondegenerate domain 0<a,b<1,

    111p³ − 164p² + 72p − 9 = 0.

Only the middle root permits both transition probabilities in (0,1). It is about 0.485735601593570. This predicts gamma=1.8309559336 and q_digit=0.5422674476. It is an exact algebraic result for the order-one approximation. It cannot be an exact invariant law of the transducer: there is no output path emitting four successive zeros, but this first-order Markov process assigns positive probability to 0000.

## 4. Higher-order calculation

For order k, use a stationary Markov law on k-bit contexts. There are at most 4*2^k augmented states. From the input probability vector form matrices M0 and M1 as before, and compute the stationary augmented-state distribution. For any word w of length k+1 its output probability is v M_w1 ... M_w(k+1) 1. Replace the input's (k+1)-word marginals with these values and reconstruct the order-k Markov law. Iterate to a numerical fixed point. bulk.py uses sparse matrices and starts each order at the previous order's law. The stopping criterion is a maximum absolute one-word marginal discrepancy of 1e-12. The finite iteration and tolerance do not bound the approximation error relative to any infinite limit.

The results for a few orders are

    order     pulse p       gamma          digit 2 fraction
      1       .485735602    1.830955934    .542267448
      7       .480539760    1.830089960    .541104482
     11       .480809133    1.830134856    .541164802
     15       .480775061    1.830129177    .541157172
     17       .480773349    1.830128891    .541156789
     18       .480785882    1.830130980    .541159595
     19       .480795569    1.830132595    .541161765

For comparison, the earlier direct seed experiment through four million rows counted 3,147,171,983,847 ones and 3,711,765,936,733 twos, giving the cumulative fraction .5411575348416521. These counts were not supplied to the Markov calculation. Agreement is compelling evidence that the statistical approximation captures part of the mechanism, though its accuracy need not improve monotonically.

## 5. Existence of a fair stationary law (exact)

There is an exact existence theorem for the stationary signal problem, independent of the numerical iteration.

For any k and positive epsilon less than one, consider the convex compact polytope of stationary (k+1)-word marginals with every entry at least epsilon/2^(k+1). Stationarity means the prefix and suffix k-word marginals agree. Each point specifies a strictly positive Markov extension of order k.

Augment this input process by a fair initial m, independent of its entire input, and impose m'=m XOR x in both time directions. This is a stationary joint process. The finite chain of input context and m is irreducible and aperiodic: zeros can flush the context, a single 1 followed by zeros can switch m with context restored, and from a zero context it is possible to reach every context. There is a self-loop on the all-zero context. Occurrences of q=1 recur almost surely in both time directions, so h is uniquely defined by the preceding reset and the ensuing zeros. This makes the joint chain including h have one recurrent class. The stationary joint probability vector varies continuously on the polytope, as follows from uniqueness of the solution of the finite linear stationary equations.

Map the polytope to itself by taking the output (k+1)-word marginal, mixing in uniform word marginals with weight epsilon. The result has the required floor and consistent prefix/suffix probabilities. This is a continuous self-map of a nonempty compact convex polytope. Brouwer's fixed-point theorem supplies a fixed point.

Take k tending to infinity and epsilon tending to zero. Compactness of probability measures on a sequence space over a finite alphabet gives a subsequence of the stationary joint laws converging on every finite word. The local transition identities are preserved in this limit, as is fairness of m conditional on each finite input window. The input and output laws coincide since their word marginal discrepancy is at most epsilon at each fixed width. Thus a stationary fair joint signal law exists. It can also be extended across successive pairs by using the conditional joint law given the input sequence as a transition kernel; the equal input/output marginal yields a stationary chain in pair index.

This theorem does not establish uniqueness of the law or convergence of the seed. It does not establish that the unregularized numerical approximations above converge.

## 6. The moving edge

At the instant a leading 11 emits, the next run (a 2) is born one step later and another leading 1 the step after that. For a signal z beginning just after the pulse, use the four-state machine starting at B=(0,1). The first output 1 occurs after h bits, according to

    z begins with 1:  h=1
    z begins with 00: h=2
    z begins with 01: h=3.

Discard the first h output bits. This transformed infinite stream is the input for the next pair of runs. The waiting time is h+2. The exact seed input for the first such pair is 010101... because the original rightmost run alternates between 1 and 11. This establishes the deterministic recurrence F on infinite signals, with no stochastic assumptions. For an invariant probability law describing its actual visit frequencies,

    beta = 2/(3 Pr(h=1) + 4 Pr(h=2) + 5 Pr(h=3)).

To approximate the edge statistically, retain a prefix of l bits (l at least k), and sample the missing h tail bits using the conditional probabilities from the order-k bulk model. Apply F to give a distribution on new l-bit prefixes. This defines a finite stochastic matrix. For contexts with model mass at most 1e-25, use the longest shorter suffix with mass greater than that threshold. This backoff is a modelling convention, not a property proved for seed 1. edge.cpp constructs only reachable prefix states, starting at the given alternating seed, and iterates the distribution. A finite edge approximation reproduces the exact first l−3t bits of F^t(z) for fixed t, while l−3t≥0, regardless of the random tail extensions. It need not preserve the infinite-time mean. The two limits cannot be interchanged without further justification.

Using order-18 tail probabilities, the results are

    prefix length    beta
    24                .4681819657564
    28                .4682887759364
    30                .4683722257565
    32                .4683905607609
    34                .4684315676026
    35                .4684278281915
    36                .4684209518228

The order-16 calculation at prefix length 34 gives .4684328760484. Compare the earlier seed estimate .46847. These are independent predictions from the transducer and a statistical assumption. Multiplying the order-18 gamma by beta at l=34 predicts alpha=.8572911240, compared with the earlier empirical value of approximately .85737. The l=36 prefix chain has more than six million reachable states. There is no evidence these approximations are exact.

For any sequence of exact stationary prefix laws arising from such approximations as l increases, compactness gives subsequential limits (use any extension of the law beyond the retained prefix). Each limit is F-invariant since F uses at most three extra bits to compute any finite output prefix. Again, the argument does not select the invariant law visited by the alternating seed.

## 7. What remains

To turn the statistical theory into a solution, prove which fair (if fair) stationary signal law is selected by the deterministic, expanding seed. One possible route is to establish mixing or a rate of loss of dependence on the far-right boundary sufficient for taking space-time averages. A second necessary result is identifying the visit measure of the growing edge under F, or proving a relation between that measure and the selected bulk law. The numerical agreement is reason to pursue these specific hypotheses rather than simply enlarging a catalogue of allowable words.

## Reproducibility

Requires Python 3 with NumPy and SciPy, optionally SymPy for the first-order symbolic derivation, and a C++17 compiler. Generate the model arrays and tail files locally with the first three commands below. The larger edge calculations use substantial memory.

    python3 algebra.py
    python3 bulk.py 18
    python3 prepare_tail.py 16 18
    c++ -O3 -std=c++17 edge.cpp -o edge
    ./edge 18 24 28 30 32 34 35 36

The input for the edge program is a little-endian double-precision array of probabilities. The target system used ordinary little-endian IEEE double precision. Exact arithmetic is used in the symbolic derivation but the high-order calculations are floating point. None of the calculated numbers is a certified error bound on the deterministic limit.
