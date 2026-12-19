# Testing the 17 to 20 hypothesis

Start at row 0 with 1. A triple is written as one copy. All other runs are written as count followed by digit. The alphabet is {1,2} and the maximum run length is three. In the output each run leaves one digit of its own, may retain a matching count and may receive one digit from the next run. The rightmost digit always remains 1.

Write O and D for the numbers of ones and twos, L for their sum, R for the run count, and S, B and T for counts of singletons, doubles and triples. Put e = R mod 2. A prime indicates the next row.

* There are (R−e)/2 runs of twos. Each contributes one 2, and each double adds one more 2. Thus D' = (R−e)/2 + B.
* L' = 2R − T and L'−L = S − 2T.
* With I = 17D − 20O = 37D − 20L, substitution gives the exact balance equation

      2I' = 31R − 182T − 74(L'−L) − 37e.

Summing over rows makes the length difference telescope. The total parity term is at most the number of rows. The growth of R is linear, so the total run count grows quadratically. Thus an aggregate digit ratio of 17 to 20 is equivalent to an aggregate triple fraction 31/182. The recurrence does not force this fraction.

## A pointwise equivalence

Let U(t) = T(t) − (31/182)R(t). Subtracting consecutive equations for L and substituting gives, for t at least 1,

    2 I(t+1) = −108 U(t) − 74 U(t−1)
               −74(2−31/182)(R(t)−R(t−1)) − 37 e(t).

The last two terms are bounded since the run count changes by zero or one. The run counts increase without bound. One elementary check is to follow the leading four runs. After a leading 11 creates a leading 2, the latter creates a leading 1. The finite prefix check in edge_check.py verifies that four successive steps without any new run are impossible even with either external contribution. Thus R grows linearly, and L is between R and 3R.

If U(t)/R(t) tends to zero then I(t)/L(t) does too. Conversely solve for U(t), divide by R(t) and take absolute values. The coefficient multiplying the previous normalized error is at most 74/108 < 1. If I(t)/L(t) tends to zero, a limsup argument gives U(t)/R(t) tending to zero. So convergence to the proposed digit fraction and convergence to the proposed triple fraction are equivalent even without assuming the other growth constants exist.

## Why a universal local cancellation cannot prove the ratio

On a ring, with rotations identified, 112 → 1122 → 1222 → 112. The three states contain five ones and six twos in total. The sum of I is 2. Any identity that writes I as the change of a rotation-invariant potential plus a spatial flux difference on every periodic configuration would give zero over this closed cycle. This disproves that class of identities. It does not rule out a seed-specific result.

## Reproduction

Compile with c++ -std=c++17 -O3 -march=native ratio.cpp -o ratio and run ./ratio. Do not disable assertions. For the prefix check run python3 edge_check.py. In ratios.csv each block starts just after the previous endpoint, beginning with row 1. Digit counts are summed before dividing. The excess column is 17 times the number of twos minus 20 times the number of ones. A limit for individual rows would also have to be the limit of these disjoint block fractions, since they are weighted averages. The finite measurements establish no limiting value.
