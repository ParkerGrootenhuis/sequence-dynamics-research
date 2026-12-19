# A width-20 growth certificate and an infinite family of periodic patterns

## What is proved

In the seed-1 sequence write L(t) for the number of digits and R(t) for the number of maximal runs at step t. Put G(N) = (sum of L(t))/(sum of R(t)), with both sums over 0 ≤ t < N. Then

    9/5 ≤ liminf G(N) ≤ limsup G(N) ≤ 87/47.

If L(t)/R(t) converges, its limit lies in the same interval. If L(t)/t converges, its limit lies between 18/25 and 87/94. Neither assertion proves convergence. There is also an exact result for the local frequency model defined in section 5.

## 1. Local evolution

Describe a word by its first digit d and the successive run lengths. The digits alternate between 1 and 2. An existing run with digit d, length u and neighbour length v on the right has next length

    1 + [u = d] + [v = d].

Use v = 0 at the right end. Each run keeps the last digit of its description, retains another copy if its length matches its digit, and can receive a copy from the right. A length-three run emits just one digit. A leftmost run of length 3−d creates a new singleton of the other digit at the left edge. No other births occur. This proves the alphabet is closed and old runs survive.

The earlier four-run graph certificate in verify_bounds.py proves (2t−1)/5 ≤ R(t) ≤ (t+5)/2. In particular, the sum of R(t) is of order N². The same file proves the lower bound 9/5 on the accumulated mean by a telescoping inequality on three consecutive runs.

## 2. Excluding a 20-run word

The length word 22122232211222322131 starting with a run of TWOS never occurs. It is phase 45 (numbering from zero) of the previously proposed 54-run pattern.

The C++ verifier starts with the actual first seed row of width 20. Runs are added one at a time, so this row exists and is unique as a first occurrence. Maintain a set of possible windows, with extra flags for possible prefixes and suffixes. To update an existing window, overlap two current windows by 19 runs. The extra neighbour now fixes the update. A flagged suffix may instead get input zero. A new leftmost window uses a prefix with a birth and the first 19 updated lengths. The program processes both roles of each new window, including flag upgrades, until closed. By induction on t all actual windows are covered. Closure may retain extra windows. Absence is conclusive, presence alone is not.

The enclosure has 6,285,708 words. Two different implementations using binary flags and ternary lengths gave the same count and excluded phases. The archive includes the ternary implementation. It checks the forbidden word explicitly. The Python verifier uses the same argument independently at width 12, projecting to ten runs and also including all initial shorter rows. That gives 6,910 candidate ten-run windows.

## 3. Using the long exclusion in a short calculation

Let F be the oriented 20-run forbidden word. On a ten-run window W, define g(W) as follows, always requiring matching digits as well as lengths.

* Add one if W equals the first ten runs of F.
* For each offset j from 1 to 10, subtract one if the first nine runs match F at offset j but the tenth run differs from the required continuation.

When g is summed over a row, a start of F must fail at some extension. Charge its first failure to the corresponding offset at the window where it fails. Different starts cannot use the same window-offset pair. At most ten starts per row lie too near the end for this argument. Thus sum g ≤ 10 per row. The analogous bound in a stationary distribution on allowed 20-run words is E[g] ≤ 0 by equal marginals at all offsets.

For a ten-run W, let X and Y be its first and last nine runs and Z the updated first nine runs. The tenth run supplies the missing input. For first length u the certificate verifies all 6,910 integer inequalities

    D(87 − 47u + 2g(W)) ≥ S(X) − S(Y) + T(X) − T(Z).

The first line of potential.txt is the positive scale D. Each remaining line is a key followed by two integer potentials S and T. The key uses the starting digit minus one followed by the nine lengths minus one in base three. The potentials were found by linear optimization followed by exact integer correction. The verifier uses no floating-point arithmetic.

Summing over a row cancels S except at the ends. Summing over rows cancels T except at the boundaries, because the old runs survive and at most one new run is inserted. There are O(N) unmatched terms, including the last row. Omitting up to nine lengths per row also costs O(N). All potentials are bounded on the finite table. The upper bound on sum g now gives

    87 sum R(t) − 47 sum L(t) ≥ −O(N).

Dividing by sum R(t) proves the upper bound. The digit-growth bounds follow by dividing the accumulated inequalities by N²/2 and using the earlier bounds on R(t). They do not require separate convergence of R(t)/t.

## 4. A family of exact periodic solutions on the infinite line

All strings in this section are lengths. Start with a run of ones. A power means concatenation, and zero copies means the empty word. Use

    U = 11222322    V = 13122322    W = 13121232
    X = 23121221    Y = 22221221    J = 13121221    H = 222322

Form the infinite periodic repetition of

    P_m = U^m V^m W^m J X^m Y^m H,       m ≥ 0.

All chunks have even length. The local rule applied in this context gives

    U → 32131212    V → 21231212    W → 21222212
    X → 11222322    Y → 13122322    J → 21222322    H → 131212.

The first three chunks have a successor starting with 1, as does H. The others have a successor starting with 2. These are the only external bits required. Concatenate the displayed images. Removing U^m V^m and the next six symbols from the front of P_m and appending them at the end gives exactly that same concatenation. Indeed W = 131212·32, J = 131212·21, X = 231212·21 and Y = 222212·21. For m=0 the same split starts in J. Thus one update rotates the pattern left by 16m+6 runs.

The length and digit totals per displayed period are 40m+14 and 74m+26. The exact mean is

    (74m+26)/(40m+14) = 37/20 + 1/(400m+140).

This limit is for a family of alternative periodic configurations. It is not an estimate for the original sequence. The first two members are excluded from the width-20 enclosure. Member 2 survives. Every m ≥ 3 has all width-20 factors in member 3 or 4. Each repeated section then has length at least 24, so a window of length 20 sees at most one junction between repeated sections, possibly through a fixed connector. Those contexts are already present in member 4. All phases inside a single repeated section also fit within four copies. The verifier checks members 3 and 4.

## 5. What increasing the width can prove

For the model at width 20, impose support in the computed width-20 enclosure and in the ten-run projection from section 2. Require equal length-19 marginals for the prefix, suffix and updated prefix. Equal shorter marginals follow by projection. Every subsequential limit of the actual accumulated frequencies satisfies these conditions by the same boundary cancellation. The earlier lower certificate and the new upper certificate apply.

The lower cyclic pattern 3122122311 rotates by two runs and has mean 9/5. P_2 rotates by 38 and has mean 87/47. Both pass the two support checks. Choosing a uniformly random starting position in either pattern gives a feasible local distribution since shifting or updating only permutes phases. Mixtures give every mean in between. This proves sharpness for this enclosure model, not for the actual orbit.

For a nested hierarchy retain every earlier exclusion when increasing the width. Projection of a feasible distribution to smaller windows is feasible, so the upper bounds decrease weakly and the lower bounds increase weakly. The two need not coincide. In fact, limits of extremizers have a subsequence converging on every fixed finite window by compactness and a diagonal argument. The consistent marginals define shift- and update-invariant distributions by extension. Conversely every such distribution respecting all the exclusions projects to a feasible point at every width. The limiting interval thus collapses exactly when all such distributions have the same mean. A surviving periodic distribution need not describe typical frequencies in the seed orbit.

## Reproduction

Run from the extracted directory with Python 3.10+ and a C++17 compiler. No third-party Python packages are needed. The C++ check requires several hundred MB of memory. Both verifiers are necessary.

    g++ -O3 -std=c++17 enclosure.cpp -o enclosure
    ./enclosure
    python3 verify_bounds.py
    python3 verify.py

The older script prints the older upper bound as well as the lower certificate. The pair of new checks replaces its upper bound.
