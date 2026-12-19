# Synchronization and odd-island identities for the fair bulk transducer

This is a direct analysis of the modified look-and-say rule in which a triple is replaced by one copy of its digit, starting from 1. It continues the earlier stationary-signal theory. The result is an exponential synchronization theorem for every fair bulk stationary law and an exact reformulation of the pulse density. It does not prove uniqueness, convergence from seed 1, or the exact numerical values of the two remaining constants.

## Exact transducer

Use states A=(0,0), B=(0,1), C=(1,0), D=(1,1), with m,h as coordinates. For each input bit x at time t,

    q = (1-m)(1-x)
    m' = m XOR x
    h' = (1-h)(1-q)
    y = h XOR q.

The fair transformation K acts on stationary two-sided input laws: choose m fair conditional on the entire input, evolve m in both directions, and determine h stationarily through its resets. If q is identically zero, a stationary alternating h output suffices. The output marginal law is unique for each input law. K is affine and continuous; it has at least one fixed law, as established before.

## 1. Exact synchronizing word

Whenever input 010 occurs, its two zeros are separated by a single 1. Hence m toggles between those zero positions. Exactly one of the two zeros is therefore a q=1 reset, whatever the initial value of m. The state coordinate h is reset to 0 immediately after this q=1. The input thus forces synchronization of h for both possible phases of m.

This does not make the full four-state machine synchronizing: the m flags of two copies with opposite phase never merge under identical input. That distinction matters for uniqueness.

## 2. Exponential suppression of long reset-free windows

Let A_k denote the event that a word of length k contains no substring 010. For any stationary input law mu, and k>=10, I prove the exact inequality

    (K mu)(A_k) <= (1/2) mu(A_(k-6)).

This is a combinatorial contraction for a particular family of events, not for all cylinder-event differences.

Proof: suppose y[0,...,k-1] contains no 010. Four consecutive zeros of q would force h, and thus y, to alternate for those four positions. Either alternating four-bit word contains 010. Therefore each four-position subwindow of the output window includes a q=1.

In particular, the first q=1 in the window occurs no later than position 3 and the last no earlier than position k-4. Between successive q=1 positions, a gap of three q zeros (or more) would emit 010 (starting just after the h reset). Thus internal q-zero gaps have length at most two.

A q=1 forces m=0 and x=0, so m stays zero. To have a positive gap, the next input x must be 1, switching m to 1. To return to m=0 for the next q=1 requires another x=1. Consequently a gap of length one is impossible, and a gap of length two is exactly the input 11.

It follows that, between the first and last q=1, x is composed of zeros separated by pairs 11. In particular x[3,...,k-4] contains no 010, and every zero in this central window is a q=1. As k>=10, the central window has at least four bits, hence contains at least one q=1, which fixes the phase of m uniquely for the given x window. The other phase cannot give an output avoiding 010. Fair phase choice gives probability at most 1/2. Averaging over x and using time stationarity proves the displayed inequality.

Iterating, for any input law mu and n steps,

    (K^n mu)(A_k) <= 2^(-min(n,floor((k-4)/6)))    for k>=4.

For ANY invariant fair bulk law mu,

    mu(A_k) <= 2^(-floor((k-4)/6)),    k>=4.

Thus the absence of the universal reset word across a long temporal window is exponentially rare, uniformly over all fair fixed laws. For example for k=100 the upper bound is 2^(-16).

This also proves almost sure resets occur repeatedly in both directions of time under every invariant fair law.

## 3. Exponentially controlled finite-memory approximation

Suppose an input law mu is fair-K invariant. To compute any future output block beginning at time 0, choose the exact fair m phase at time -M and process the input starting there with an arbitrary h initial value. Compare to the exact stationary h construction using the same m and input. If the preceding M input bits contain 010, synchronization has occurred by time 0 and the entire subsequent output agrees. Hence for every M>=4, the total variation discrepancy of the entire one-sided output (and in particular any output word) is at most

    2^(-floor((M-4)/6)).

This is much stronger than a polynomial truncation-error guarantee. It gives a rigorously controlled memory representation of the fair bulk transformation on invariant laws. It is not a bound on the error of an iterated Markov fixed-point approximation: a stability or contraction result for the whole operator is still necessary. The proof above contracts the probability of one exceptional event family only.

## 4. Exact odd-island formula

In a two-sided input signal, group consecutive zero blocks joined by even-length runs of ones into an island. Islands are separated by odd-length runs of ones. An island is odd if its total number of zeros is odd. Let c be the density per input bit of the beginnings of odd islands. Let p be the input density of ones.

In a fair invariant law these islands are finite almost surely, because an isolated one (010) separates them and the probability of long windows without 010 decays exponentially. The formulas below also work on periodic inputs with no separating odd run by assigning c=0 to these components.

The m flag is constant across zeros. It does not change across an even-length run of ones, and toggles across an odd-length run. Thus q=1 precisely on the zeros in alternating islands. Either choice of alternating islands occurs with probability 1/2. This is an exact restatement of phase independence, not an iid assumption on islands.

Each zero gap between consecutive q=1 positions emits an alternating y pattern until the next reset. Let J be the density per time of odd-length zero gaps between consecutive q ones, counting a gap once at its terminal q=1. Within a selected island, all such gaps have even length. Between selected islands, the gap consists of an entire unselected island and the two odd one-runs bordering it. Its parity is therefore the parity of the number of zeros in the unselected island itself. Every odd island gives one odd gap under exactly one of the two fair phase choices. Stationarity preserves the count rate when a marked beginning is associated with its terminal q=1. Consequently

    J = c/2.

For a q zero gap of length d, h toggles starting at 0, so the gap emits floor(d/2) output ones and the subsequent q=1 emits 1-(d mod 2) ones. Taking stationary means gives

    p_out = (1 + r - 3J)/2,

where r is the q pulse density. The same identity follows directly from expectations of h'=(1-h)(1-q), y=h XOR q, with J=E[h q]. Fairness gives r=(1-p)/2. Therefore

    p_out = (3-p-3c)/4.

At a fair stationary fixed point p_out=p, so exactly

    p = 3(1-c)/5,
    gamma = 7/4 + p/6 = 37/20 - c/10.

An odd q zero gap also gives exactly one output zero-run of length at least two: its last alternating bit is 0, the first following q=1 emits 0, and if the following q-positive block has length one the next q-zero bit extends this to 000. A q gap of length one is impossible, so no longer run arises and the resulting long runs from distinct odd gaps are disjoint. All other output zeros are isolated. Thus the density of zero runs of length two or three in the output is exactly c/2, and in a stationary law Pr(100)=c/2. This provides an additional exact identity p=(3-6 Pr(100))/5.

The measured pulse density about .48078 corresponds to c about .1987. The equations do not yet determine c: correlations between the contents of neighboring islands can matter. They give an alternative exact target: find the stationary rate of odd islands rather than the pulse density itself.

## 5. Transfer of reset contraction to seed-1 temporal periodic averages

For the actual one-sided evolution from 1, each fixed finite right suffix evolves autonomously after its birth and eventually periodically. Use the least joint eventual period P_i of all runs in the suffix ending at pair i. The periods are powers of two and P_i divides P_(i+1). When the input signal has an odd number of pulses over P_i, the new m flag reverses over that period, so its joint eventual period doubles; h adds no further factor because an eventual reset fixes it or else it alternates over an even period.

At such a doubling transition, sampling time uniformly over the new joint period makes the new m flag fair conditional on the entire upstream periodic trajectory. Thus the fair contraction in section 2 applies exactly to the periodic time average at that transition. At a nondoubling transition the deterministic implication that an output A_k requires input A_(k-6) still holds, but no factor of 1/2 can be asserted.

If D(i,r) counts the actual period-doubling transitions among the last r pair transitions up to i, and mu_i denotes the eventual periodic time law of its output, then

    mu_i(A_k) <= 2^(-D(i,r)),

for r<=i and r<=floor((k-4)/6). This is an exact way to transfer synchronization to the deterministic orbit, using only its actual period-doubling history. Proving sufficiently frequent doublings is a possible further step, but it is not proved here. Nor would this alone establish full phase fairness on the nondoubling transitions.

The periodic average of a fixed suffix is also not the same as the empirical space-time average of the expanding triangular domain. Selection of the fair stationary law by the actual seed must still be justified.

## 6. Implications for uniqueness and the constants

This result narrows the uniqueness problem: far-back h labels are not a long-memory obstruction in a fair invariant law, because they are exponentially forgotten. The remaining dependence comes from the phase m (it toggles on input pulses and cannot be synchronized by an input word), and from correlations of the input islands.

If a unique fair stationary bulk law can be proved and shown to describe the original seed's limiting bulk, its odd-island density c would give its gamma exactly. A separate seed-selected edge measure must still give its mean waiting time w. Assuming the relevant pointwise limits exist, the three growth constants would be

    beta = 2/w
    gamma = 37/20 - c/10
    alpha = (37-2c)/(10 w).

No numerical exact values of c or w have been proved. The exponentially controlled memory model provides a concrete step toward a contraction proof for K, but does not itself prove convergence or uniqueness. The two invariant edge counterexamples from the previous note continue to rule out global edge uniqueness.

## Verification

Run python3 verify.py. The script checks the reset implication for every binary input of lengths 10 through 15, all four start states, and checks the two exact island identities over both fair phases of every periodic input of lengths 1 through 11. All calculations use integers and rational arithmetic. The finite checks illustrate the all-length proofs rather than replace them.
