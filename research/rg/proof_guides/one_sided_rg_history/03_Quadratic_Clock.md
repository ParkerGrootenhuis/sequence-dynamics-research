# One-sided RG: exact boundary clock and reduction of the square-root coefficient

## Scope and result
Original one-sided rule and R1 seed, unchanged; the included prior 50M handoff gives full definitions and independent checkpoints. No global asymptotic growth theorem for R1 is proved here. This continuation identifies an explicit algebraic mechanism for the candidate C=4/sqrt(3) and reduces the global theorem to a boundary guard and a sparse defect balance. The proof of the protected clock is exact, for all integer a>=20; its hypotheses are not yet established indefinitely along the actual R1 orbit. The earlier fit C≈2.310 was only empirical.

## Exact left-boundary clock
Write G_g=-g and R_g=g. Define the 13-token word
```
P(a) = (-a,1,4,-a,-(3a+9),1,4,-(2a+3),-(4a+5),1,2,-(3a+5),-(5a+9))
```
The actual prefix is P(a) at t(a)=3a^2/4+11a/2+3 for all even a=10,12,...,8160 (4076 checks through generation 49,984,083). The following reservoir is (1,a-7) in all but a=10, when it is (1,2). Fifteen clock times occur during global nonregular episodes, so a regular-state-only census missed those occurrences; `clock_census.cpp` caps jumps at every clock date and verifies them directly. Both complete censuses give identical episode records and the known population 16349 at 50M. No new extension beyond 50M is claimed.

### Protected cycle theorem
For every integer a>=20, provided the cut immediately after P(a) is an uninterrupted two-red reservoir for the first seven transitions, the left prefix evolves as if its right boundary were a terminal inexhaustible reservoir (1,2). A surviving reservoir cut means that the bounding green on the left consumes the unit red, the red singleton of magnitude >=2 survives feeding and reproduces a new unit, and no fusion crosses the cut. The actual reservoir on the right has b=a-7, so it cannot naturally exhaust within those seven steps. The exact 7-step output, when the cut is protected, starts
```
(-4,1,a+1,-10,1,a+1,-5,1,3a+9,-4,-(2a+12),1,4a+2,-14,1,3a,-(5a+21),...)
```
The new cut is after the first eleven tokens, before (1,4a+2). If this new reservoir also renews uninterrupted for the next 3a+7 transitions, one can replace it by the terminal pair (1,2) and discard its exterior. The symbolic program checks three countdowns of a-1,a,a-2 generations with two five-step renewal episodes between them. The resulting protected prefix is exactly P(a+2). Total time is 7+(a-1)+5+a+5+(a-2)=3a+14. The new guard cannot naturally exhaust (4a+2)-(3a+7)=a-5>=15. For an ordinary two-red gap between greens, absence of shared unit donor conflicts for its bounding greens suffices for this uninterrupted renewal until depletion: both feed, the large red singleton decrements by one, and its output renews the gap. This is a local sufficient condition, not an established global invariant.

`verify_symbolic_clock.py` implements the entire seven-step and two five-step calculations using affine integer expressions in a. It checks every sign and equality decision for all integer a>=20 (not just samples) and validates countdown preconditions. The sum t(a+2)-t(a)=3a+14 yields the quadratic clock if the guards continue to hold. The next global task is to show the guards are protected indefinitely for the R1 orbit. A separate exact census `check_conflicts.cpp` through 1M detects zero shared-unit conflicts (G R1 G) and zero nonsingleton surviving red runs after feeding; regular jumps are conflict-free and have only singleton surviving red runs by the jump theorem. This is finite evidence and a possible invariant to prove, not an all-time guarantee.

## Exact population balance on regular states
A regular state has d interior reservoirs and d+1 green clusters, S of them singleton, the remainder double; it has one terminal oscillator token. Define H=2d-S. Then
```
G_internal = H+2, N = 4d+3-S = 2H+S+3.
```
For an isolated interior depletion the earlier four exact rewrite rules change (d,S) by (-1,-2),(0,0),(0,0),(1,3), giving delta H = 0,0,0,-1. The recurring left boundary's three phases, if isolated from other depletions, change (d,S) by (+2,+4),(0,-1),(0,-1), hence delta H = 0,+1,+1. The two +1 phases complete at t(a)+a+11 and t(a)+2a+16. Concurrent exterior episodes can change these charges; the whole-word census measures those corrections exactly.

Set A(t)=20 + the number of those two scheduled completion dates in (413,t], for even a>=20. Thus A(t)=a at t(a) and A(t)~2 sqrt(t/3). For a regular-to-regular episode [s,e], define the integer residual epsilon=2 delta d-delta S-(A(e)-A(s)). Let E(t) be the cumulative residual starting from regular time 413. At 413, d=16,S=9,H=23. Between episodes, regular countdowns have fixed population and there are no scheduled completion dates in these intervals (verified in finite record; must prove for future). Telescoping gives the exact regular-state identity in the recorded orbit:
```
H(t)=A(t)+3+E(t),
N(t)=2 A(t)+S(t)+9+2 E(t).
```
At 50M, d=4097,S=42,H=8152,A=8161,E=-12,N=16349. The event census contains 74378 regular-to-regular episodes in total; from t=413 there are 74339, with residuals -1:22, 0:74307, +1:10. Thus 32 nonzero residual episodes, net -12. Max regular-return S=43. The complete episode census includes overlapping depletions and accidental equalities as literal exact simulation, not as independent isolated rewrite assumptions. `verify_census.py` checks adjacency consistency, both census outputs, all clock date arithmetic, exact balance and the example below.

### Conditional asymptotic theorem
If the protected clock holds forever, and the orbit keeps returning to regular states with the two scheduled completions occurring inside its depletion episodes, then the same exact telescoping identity holds for all regular return times. Suppose furthermore that S(t)=o(sqrt(t)), E(t)=o(sqrt(t)), and all nonregular excursions differ from the corresponding regular-state population by o(sqrt(t)) (with A changing by at most o(sqrt(t)) during such an excursion). Then N(t)~2 A(t)~4 sqrt(t/3) and the growth polynomial is x-1. In particular, sufficiently strong bounds on the number and charge of exceptional interactions will suffice; their precise enumeration is more useful than additional fits. A weaker bound H=O(sqrt(t)) and subexponential nonregular excursions already implies lim N(t)^(1/t)=1: S<=d+1 implies N<=3H+4 at regular times. Neither all-time condition is proved. The clock by itself does NOT prove the population coefficient, and the empirical small residual count is not an inductive bound.

## Counterexample to a broad normal-form argument
It is not valid to allow arbitrary regular words and assume interior depletion episodes never increase green count. The following finite word (with outer gaps 1000) is regular:
```
-285 1 1000 -658 1 3 -755 -772 1 5 -613 -273 1 5 -968 -589 1 5 -210 1 2 -831 1 5 -935 1 1000 -735
```
Eight literal steps later it is again regular in its interior, but has 13 rather than 12 greens and 31 rather than 28 total tokens. See `verify_census.py` for the exact final word, computed by the inherited independent Python reference. This is not claimed reachable from R1. It rules out an unconditional green-charge monotonicity argument based only on arbitrary reservoir shapes. Reachability constraints, collision control or a stronger potential are needed.

## Reproducibility and next work
- `clock_census.cpp`, `census.cpp`: independent signed-word integer implementations (without identities); use inherited exact regular jumps and otherwise literal original rule. `g++ -O3 -std=c++17 clock_census.cpp -o clock_census` then `./clock_census 50000000` in a clean directory (writes CSV files). `clock50` contains the resulting data. `census50` contains only the redundant original episode record for consistency checking. No full independent literal replay of the 50M trajectory.
- `python verify_symbolic_clock.py` verifies affine protected cycle; `python verify_census.py` checks data arithmetic and independently computes counterexample. `check_conflicts.cpp` instruments one-million-generation run; output in `conflicts1m/conflicts.log`.
- Prove absence (or suitable localization) of shared-unit conflicts, or another guard theorem. Then classify the local collision patterns responsible for E. Unbounded reservoir magnitudes and number of reservoirs preclude a naive finite state enumeration. Seek a symbolic grammar that retains constraints on nearby expiration dates and magnitude equalities. Prove sublinear singleton and residual counts and control nonregular excursions. These are the remaining sufficient conditions for the exact coefficient. Do not infer them from the finite census.
