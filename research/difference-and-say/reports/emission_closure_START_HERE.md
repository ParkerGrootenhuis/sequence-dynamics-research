# Difference-and-say — emitted-fragment closure and exact corridor transfer

## Status
No new decimal upper bound or numerical optimization was sought. Inherited: the degree-489 irreducible core polynomial A, rho in [1.106976476268867506569710894266,1.106976476268867506569710894267], global liminf >= rho and global limsup <= 1.1071. The global equality remains open. The exact actual frontier remains at generation 2187, state 31500; this round certifies the previously explored *abstract* paths, not additional exact population counts. The previous archive is nested unchanged.

## Theorem 1: all 493 previously unclassified emissions are safe
The previous rightmost3_explore.json has 1568 abstract states, of which 1566 are expanded. It contains 493 distinct emitted fragment states that were not literally in the old safe graph. The old safe graph is the previous continuation graph with every state reaching its unique non-inert unexpanded frontier removed. Remaining unexpanded states are inert singleton runs. A state is inert if it has one run, no true left edge, and its entire external signal is contained in the set of its own value and external anchor value. It therefore has one run forever, with length at most 3.

Starting from all 493 emissions, the new exact fragment graph stops at any previously safe or inert state. It has 23,251 distinct new states. The rows contain successor IDs, with -1 meaning a safe/inert terminal; repetitions count with multiplicity. All rows are fully expanded. The independent verifier re-encodes the next word directly from the count/value output (not the construction's anchored length formula), checks every single-child transition, and uses the original guarded/driven cut reference to recheck every multi-child transition. Results:

- 19,506 unsplit and 3,745 split transitions, all verified.
- 135 of the 493 roots are directly safe/inert; 358 are in the new graph.
- All 23,251 SCCs are singletons without self-loops; the new graph is a DAG.
- Maximum new word size 36 runs, maximum temporal preperiod 149, maximum period 36.
- Maximum number of steps along a path to a terminal 170.
- Maximum number of terminal fragments produced from a single initial root (counting branching multiplicity) 429.

For the last two assertions compute d(-1)=0, M(-1)=1 and, in reverse topological order, d(i)=1+max_j d(j), M(i)=sum_j M(j), where j ranges over the full successor multiset. Both maxima are attained by original emission roots. In particular every new state has at most 429 concurrent live-or-terminal fragment lines before those terminal lines are evolved independently; the total integer population in the *not-yet-terminal* part is at most 3*36*429. The bound 429 does not count subsequent reproduction inside the old safe subsystem.

The inherited safe subsystem has only one SCC of spectral radius rho>1, the certified irreducible core, and every other cyclic SCC has spectral radius 1. Thus the finite safe subsystem admits a uniform bound C0*rho^t on descendant population (bound the core powers by its positive Perron vector; convolution with the other finite SCCs contributes a finite geometric-polynomial sum). Inert terminal singletons have at most three integers forever. The new DAG adds only finite transient branching. Hence all 493 emission roots have a uniform C*rho^t upper bound, with C independent of which of these roots was chosen. This result does not assert all future possible frontier emissions are in the newly closed graph.

## Theorem 2: exact temporal transfer through an arbitrary compatible binary corridor
For good pairs G(b)=((1,2-b),(2,2+b)), b in GF(2), consider a corridor G(b_1)...G(b_m). At even generation 2t, suppose its right external anchor is value 1 with signal (X_t,2) in generations 2t,2t+1, where X_t is arbitrary in {1,2}. Let a(t)=[X_t=1]. The previously proved local XOR identities apply also at the right boundary. They give, at pair-level time t,

 b_i(t+1)=b_i(t)+b_(i+1)(t) (i<m),
 b_m(t+1)=b_m(t)+a(t).

There are no insertions in the corridor. In particular, the first anchor emits the waveform (2-b_1(t),2) and thus preserves the compatible (X,2)* signal language for any corridor length and any bits.

Let E be the forward temporal shift on one-sided binary sequences and D=I+E over GF(2). Then D b_i=b_(i+1) and D b_m=a. Therefore the complete input-output relation is

 D^m y=a, y=b_1, with (D^(i-1)y)(0)=b_i(0), i=1,...,m.

This is exact, for arbitrary input, not an overapproximation. The initial m bits determine the unique solution: expansion of D^m has coefficient 1 on E^m, so the recurrence determines all future values after the initial m values. The initial finite differences and the first m ordinary values are related by an invertible triangular binary Pascal matrix. Conversely every solution arises from exactly one choice of corridor bits, so the solution set for fixed input is an affine space of dimension m over GF(2).

If the input is purely power-of-two periodic and has finite difference height h>=1, i.e. D^h a=0 and D^(h-1)a!=0, then D^(h+m)y=0 and D^(h+m-1)y=D^(h-1)a!=0. Thus h(y)=h(a)+m exactly, independent of the initial corridor contents. A nonzero sequence of finite height H has minimum shift period 2^ceil(log2 H): D^(2^k)=I+E^(2^k), and its least period divides any period, hence the smallest power of two that annihilates it is the minimum period. For H>=2 the full generation waveform has minimum period 2*2^ceil(log2 H) (nonconstant variable subsequence and every other output fixed 2). If a=0, height is at most m, with degenerate constant outputs possible. If the input becomes periodic after p pair-level steps, the same theorem applies to the tail from step p onward with no extra preperiod. For a driver (3,2)* with external value 3, the last pair is complemented every pair-level step: the same recurrence applies with constant input a=1 and therefore height exactly m+1. These proofs apply only to compatible driver phases; a (3,1) disturbance can create additional runs, and the incompatible case remains unsolved.

An alternative exact formula (all sums mod 2, binomial coefficients outside their usual nonnegative range taken as zero) is
 b_i(t)=sum_{j=0}^{m-i} binom(t,j)b_(i+j)(0) + sum_{s=0}^{t-1} binom(t-1-s,m-i)a(s).
This follows by iterating the triangular update b(t+1)=(I+S)b(t)+e_m a(t), where S is the upper shift matrix. It can represent a corridor without enumerating its 2^m possible bit patterns. The temporal recurrence retains correlations; replacing each corridor's emitted bit by an independent arbitrary choice would lose information.

The verifier checks the exact boundary/local identities and 992 finite regression examples of the recurrence and initial finite differences. The algebra above, not these tests, proves the infinite-time result.

## Theorem 3: finite abstract exploration is now emission-safe up to its boundary
The six-state permanent-anchor automaton permits all actual future signals but can also admit artificial paths. We independently rechecked all 1566 expanded rows of rightmost3_explore.json using direct run encoding, guarded reference cuts, and every permitted six-state successor. The starting state equals the inherited actual generation-2187 frontier with the permanent 3 removed. Every emitted fragment along these rows is either in the inherited safe set or among the 493 newly certified emissions. There are at most 14 such emissions per expanded abstract transition. No claim is made about emissions after leaving the explored set.

The only two unexpanded abstract states (IDs 1566 and 1567) have exactly the same word, with automaton modes B and C. That word is ((1,2),(3,2),(2,1)) followed by 39 good pairs G(b), ending immediately before the permanent value-3 anchor. The explicit bits are in the archived rightmost3_explore.json. The distinction B/C affects future boundary signals. Both currently emit 3. These two states are not certified safe; they represent the next symbolic coverage problem, not two independently observed actual frontiers.

## Exact remaining proof target (no numerical tightening required)
Let R_t be the run count of the residual unclassified frontier at elapsed time t and e_t the number of newly emitted safe fragments. Suppose one proves a symbolic invariant showing (i) every future emission belongs to the finite certified safe collection, or to a parameterized family with a uniform rho-weighted bound, and (ii) R_t and e_t are subexponential, e.g. polynomial in t. Then, with a uniform constant C for the finite collection, the unresolved population is bounded by

 3 R_t + C sum_{s<=t} e_s rho^(t-s).

Since rho>1, subexponential e_s implies sum_{s>=0} e_s rho^(-s)<infinity, and subexponential R_t is O(rho^t). Combining with the inherited unique-frontier decomposition proves global limsup <= rho. The existing reachable core lower bound proves the limit equals rho, so A is the global minimal polynomial. For a parameterized family the corresponding weighted emission constants must have subexponential total; simply proving each member individually safe would not suffice.

The remaining work is to handle (3,1) disturbances at the right end of arbitrary-length good corridors, or find another exact invariant giving uniform control. The finite abstract graph has NOT closed. The new finite graph proves safety of all previously emitted pieces, not of all future pieces or all arbitrary corridor disturbances. The new recurrence is useful precisely because the remaining 81-run words have a 39-pair binary corridor. Do not claim global equality from these finite certificates alone.

## Reproduction
- prior_permanent_anchor_handoff.zip: previous full nested handoff. Extract at the current root, keeping this new START_HERE under another name. From that archive extract its prior_global_bound11071_handoff.zip at the root (contains continuation/graph.json and the two active frontier JSONs). Its prior_global_bound11073_handoff.zip contains prior_degree489_handoff.zip; that contains prior_local_bounds_handoff.zip. Extract the local-bounds archive into prior/; it contains prior_Difference_and_say_core_handoff.zip, which must be extracted into prior/core/. The result should have prior/core/grammar_reference.py and continuation/graph.json available. See inherited instructions for verification of all earlier results. Alternatively run the new verifiers in the existing prior working directory with the new files copied beside them.
- emission_extension_complete.json: complete 23,251-row proof graph, roots in the order of rightmost3_explore.json. -1 terminal as above.
- verify_emission_closure.py: independent exact verifier (requires networkx). Run python verify_emission_closure.py; compare emission_closure_verified.log.
- verify_symbolic_corridor.py: verifies all 1566 earlier abstract rows and local corridor identities plus finite recurrence tests. Run python verify_symbolic_corridor.py; compare symbolic_corridor_verified.log.
- rightmost3_explore.json and verify_permanent_anchor.py are inherited and included directly for convenience.
- DS_core_minimal_degree489.csv: unchanged core polynomial. Not yet a proved global polynomial.
- explore_emissions*.py and intermediate search logs: construction history only. The final certificate and verifier suffice; intermediate JSONs are not required for verification and are not shipped. Search stopping limits are not proof assumptions.
