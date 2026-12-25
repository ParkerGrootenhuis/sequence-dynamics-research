# Checkpoint 17 — Can the descriptions reveal which labels came first?

## Plain-language result

Imagine hiding the record of which descriptions were original and which were added. Could someone recover that record from the relationships alone? I tested a precise, weak version of this question. Require at least one reversible relabeling that preserves the counts and changes which half looks original. Also keep the earlier freedom to change the signs of the underlying generators.

On the measured geometric counts this picks exactly one way to divide the original labels in half. The half that can trade places with new labels carries 24 states per label. This gives 98,304 additional states. It explains the uniform completion rule of checkpoint 16 within the existing sign model. A single exchange also suffices in the earlier small interaction calculation.

There is a catch. Counts allow this process to repeat forever. The earlier requirement that the signs compose consistently across the whole lattice stops the process at exactly one added bit under the hypotheses below. This is a bound on extra central signs in a fixed model. The model still needs a reason to start adding signs.

## 1. Assumptions and the new test

Start with the generated lattice and the cross from checkpoints 13–16. Its binary subspace F has dimension 12. Write H for its dual, the 4,096 labels. For each label x let d(x) count the shortest lines with that character, including the quadratic space at zero. The measured histogram has 852 states at zero, 759 labels with 64 each, 1,288 with zero and 2,048 with 24 each. These sum to 98,580 states. The calculation uses the placement of these counts under binary addition, not just their histogram.

Consider a conservative binary extension by one dimension, D = H plus a new direction y. Keep the old counts. The assumptions are as follows.

1. Keep checkpoint 14 sign covariance. Changing the signs of additive generators by a linear functional on V = lattice modulo twice the lattice preserves the representation up to equivalence. Every functional on F extends to V by extending a basis. On D these changes fix H pointwise and send y to y+h for every h in H. Hence every fresh label has one common positive multiplicity m. This deduction uses existence of a nonempty fresh sector.
2. Require some invertible linear relabeling of D preserving all counts to move H to a different hyperplane. Call this the exchange condition. It says that counts and binary addition cannot uniquely identify the old half. It does not say every old label is interchangeable with every new label. The physical representation need not implement a relabeling just because the counts allow it.

Assumption 2 is a chosen principle. It replaces the explicitly selected odd class, identical triple sizes and universal triple coverage at this stage. It does not follow from sign covariance alone. For example any constant m passes sign covariance at the label level.

The sparse 96-label repair of checkpoint 16 fails already at step 1. Its support is preserved by only the zero translation out of 4,096. The measured result is in small.log.

## 2. Exact criterion for an exchange

For each candidate m let U_m be the span of old labels where d(x) differs from m. An exchange exists if and only if U_m is a proper subspace of H.

Proof. If a relabeling moves H, its image is a different hyperplane. All labels with counts other than m are in H and their set is preserved. They therefore lie in the intersection of H with its image. Conversely choose a hyperplane B of H containing U_m. Take t outside B in H. In D, keep B fixed and swap t and y. All labels outside B have count m, so the swap works. This proves both directions. Any viable m occurs among the old nonzero counts. Two different m cannot work because the complements of two linear hyperplanes in a binary space intersect. In particular this is an exhaustive test over all positive multiplicities and all linear exchanges without enumerating the full linear group.

In each of ten measured frames, five per generated coordinate model, only m=24 works. The exception span has rank 11. Its annihilator has one nonzero vector. After the search this vector agrees with the common cross residue w. Thus the odd-on-w class used in checkpoint 16 can be found from the table. The coordinate basis used to measure the table places w first for ease of verification. The scan tries every possible normal through a nullspace computation and never filters by its index.

The full fresh set has 4,096 × 24 = 98,304 states. For every fresh label b and every x outside U in H, b+x is fresh and all three have equal counts. This proves the earlier universal completion condition at the label level. It does not imply that every actual product is nonzero.

### Why three interchangeable classes appear

Write U for the recovered rank-11 subspace. The quotient D/U has two binary dimensions. It has precisely three nonzero elements, represented by t, y and t+y. Swapping t and y exchanges two of them. The allowed sign change y to y+t exchanges the other pair. Together these generate all six permutations. Each zero-sum triple using all three classes is determined by choosing a representative in each of the first two classes, giving 2,048 squared = 4,194,304 unordered triples. Sign changes y to y+u for u in U and their conjugates under the swap shift t and y independently. This proves transitivity on the triples at the count level. The script checks the full swap and generating sign changes on 8,192 labels, and closes the permutation group on the quotient. The number of triples is computed by the formula.

### Controls and limitations

* A weaker trace comparison admits at least m=23 and m=24. The new sign has trace sum(d) minus 4,096m. A nonzero old sign v has trace sum(d) minus twice the total old count on x(v)=1, because the uniform fresh terms cancel. Equating them admits both answers for different v. The location of the counts matters.
* Raising a single eligible label's count by one destroys the exchange in all ten runs. A separate brute-force test over the 168 invertible three-bit maps per table, with early exit on success, agrees with the criterion on 81 small cases.
* The fresh labels need sign covariance. With only exchange, set the counts on y+U to 24 and on t+y+U to zero. Swapping t and y still works, with half the full fresh population. This example fails the sign change y to y+t.
* All 135 Hamming crosses, six tetracode crosses and 1,701 K12 crosses pass the count exchange with multiplicities 1, 1 and 6 respectively. All 991 ternary Golay crosses fail. The previously supplied global and geometric tests remain important. Local exchange alone cannot select the Leech lattice.

## 3. Why adding another binary sign fails globally

First run the count rule again. The exception span U remains the same. Every new direction doubles the labels, adding 24 states for each newly created label. With j directions added, the total is 276 + 24 times 2^(12+j). The measured sequence is 98,580, 196,884, 393,492, 786,708, 1,573,140, 3,146,004. There are 2^(j+1) minus one eligible hyperplanes for the next exchange. The pure count rule has no stopping point.

Now require the repeated additions to be independent central binary signs over the SAME original V. More precisely, let the associative group Q map onto the rank-24 binary V with central kernel Z of binary rank k. Require reversible lifts of the shortest residues, invariance of the state representation under all changes of lift by linear maps V to Z, and the repeated table just computed on the preimage of F. These hypotheses generalize checkpoint 14 to k bits. They exclude noncentral extensions and changes of the base V. The proof is for all positive k.

For a lift g of v, its square f(v) in Z is independent of lift. Centrality and exponent two of Z imply that the commutator descends to a bilinear form and that f is a vector of binary quadratic functions without constants. Each coordinate vanishes on all shortest labels by reversibility. The independently rechecked 299-row rank certificate of checkpoint 14 leaves a one-dimensional space among the 300 quadratic coefficients. The lattice norm divided by two modulo two, q, vanishes on the whole shell of norm four and spans this space. Consequently

    f(v) = q(v) b    for one fixed vector b in Z.

The commutator takes values in the same line. Since q vanishes on F, the preimage of F is elementary abelian, as required for the label table.

Suppose a nonzero functional u on Z kills b. This always happens when k is at least two or b is zero. Look just at the states with central character given by u. They factor through Q modulo the kernel of u in Z. In this quotient all squares and commutators vanish, so it is a binary vector space of rank 25. Its real characters diagonalize simultaneously. Sign changes by maps V to Z give every functional on V after composition with u. They therefore permute transitively all full characters with this central character. Their multiplicities must be equal integers.

Each fixed character on the preimage of F with central character u has 2^(24-12) = 4,096 extensions to that quotient. Its multiplicity must be a multiple of 4,096. Repeated count exchange gives exactly 24 for each of these labels, a contradiction. Thus k=1 and b is nonzero. Existence for this remaining case uses the signed representation already constructed in checkpoint 14. The proof gives an upper bound without assuming minimum binary rank. The companion program also checks every b through rank eight.

This argument needs every added bit to sit in the common central kernel over V and the repeated table to apply to every nonzero central character. Merely performing successive extensions of arbitrary groups would not guarantee either condition. The argument does not force a first extension from nothing.

## 4. One swap in the interaction calculation

The count exchange supplies a candidate comparison of one old class with one fresh class. I imposed just the transposition (1 2) on the existing checkpoint 15 two-coordinate patch, keeping the third class fixed. The wrapper changes the permutation list to identity and that transposition and uses the same recursive solver. The restricted patch has a five-dimensional zero part and three two-dimensional parts. This is a separate test of higher interactions. A linear permutation preserving counts does not by itself preserve those interactions.

Both generated coordinate systems gave the following exact results.

| Degree | Pairing patterns | Nonzero swap differences | Changes to equation ideal |
|---|---:|---:|---:|
| 1 | 5 | 2 | 1 |
| 2 | 41 | 20 | 2 |
| 3 | 345 | 194 | 1 |
| 4 | 3,799 | 2,212 | 3 |

The normalized parameters in checkpoint 15 notation satisfy a=t=1 at degree three, with (c+2d)^2=9/64 and k^2=8d^2+1/2. Here k denotes the interaction coefficient, unrelated to the kernel rank above. There is still a continuous freedom. At degree four the ideal is generated by

    a-1, t-1, k^2-1, c-k/8, d+k/4.

The two signs are the known change of basis. The saved seven equations per model were independently reduced again at each degree. This recovers the same normalized solution in the inherited family with one comparison per graph instead of five. The comparison that first supplies one degree-four equation changes from graph 3001 to 3002. Neither graph number was supplied to the search.

The patch, the equivariant product family, the metric, normalization by the nonzero geometry-sensitive coefficient, and the rule of comparing all closed contractions remain supplied. This calculation does not establish a new global automorphism from the table. The identification of the normalized multiplication and its symmetries is inherited from earlier work. The agreement of the two coordinate runs is a reproducibility check on one mathematical model.

## 5. Reproduction and open question

From the cumulative handoff directory with Python, NumPy and SymPy, run the following with assertions enabled.

    python checkpoint17/symmetry.py
    python checkpoint17/symmetry.py --greedy
    python checkpoint17/symmetry.py --small
    python checkpoint17/symmetry.py --companions
    python checkpoint17/repeat.py
    python checkpoint17/obstruction.py
    python checkpoint17/single_exchange.py
    python checkpoint17/single_exchange.py --greedy
    python checkpoint17/verify_exchange.py

All nine runs completed. The scripts reuse the earlier geometry, square certificates and solver. The proof of the hyperplane test and the upper bound are given here directly. No claim of historical priority is made.

The remaining question is when a presentation should be extended at all. A useful test for future proposals is whether they force an exchange without marking the old half as a special object, while still permitting the process to stop. A rule that simply demands ever more exchangeable count tables fails the explicit iteration above.
