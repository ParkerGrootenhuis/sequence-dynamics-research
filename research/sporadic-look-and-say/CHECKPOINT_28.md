# Checkpoint 28 — Compare a list with its reversal

[Project and reproduction instructions](README.md) · [Source](code/checkpoint28/) · Run `bash code/reproduce.sh geometry` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

## The result — Finite, Heuristic

The shortest program tested here has 93 Python tokens. The classic spider construction takes 99 with the same formatting and shortcuts. Six tokens is a modest, implementation-dependent advantage. The larger reduction from checkpoint 27 comes from writing the direct presentation in a better numbering system. The classic construction benefits from that too.

The more interesting result for emergent complexity is a separate, longer program. It generates a presentation of the Monster by comparing a forward pass and a backward pass. It takes 321 tokens. No spider word, branch count three, exponent five or ten, arm lengths, target group order or twelve-vertex stopping size occurs as a supplied parameter in feedback.py. The rule does supply two layers, how to observe a change, and how to convert the length of a comparison into the final number of vertices. These choices were made knowing the target. The result is a reproducible candidate for a simple growth principle, with no claim of natural inevitability or historical priority.

## The short mathematical description — Theorem

Number 12 places starting at 0. Each place j above zero has parent max(0,j−3). The chains from 0 are (1,4,7,10), (2,5,8,11), (3,6,9). This makes the usual 4,4,3 tree without a separate arm-length table.

Use moves x₁ through x₁₁ and let x₀ mean doing nothing. For each pair i < j require that repeating xᵢ xⱼ⁻¹ three times returns to the start if i is the parent of j, and twice otherwise. In addition set

    F = x₁ x₂ x₃ x₄ x₅ x₆
    R = x₆ x₅ x₄ x₃ x₂ x₁
    (F R⁻¹)⁵ = 1.

Thus the extra instruction is the difference between a list and its reversal repeated five times. R means the same moves in reverse order. Inverting R reverses the order again and inverts each move. Confusing reversal with inversion would change the construction. This is a direct presentation of a single Monster. It needs no subsequent subgroup selection.

The 93-token version uses the same pair rule and replaces the last relation with the shorter checkpoint 27 relation written in the new numbering. In signed notation that is (4, −1, −3, 2, 5, −2, 1, 3, 6) repeated four times. A negative sign means inverse. It wins on written size in this test, while the forward/backward version has a simpler verbal pattern.

## Generating the parameters — Finite, Heuristic

Imagine testing whether two histories can look identical to every local move while leaving a different underlying state. To test all possible starting counters at once, start with the identity matrix. Its columns are test states with one counter set to one and the others zero.

1. Try a center with b identical branches, each two steps deep. Start with b = 1 and increase b by one on failure. List the inner layer first and the outer layer second. The parent is max(0,j−b).
2. A flip at a vertex replaces its value with the sum of neighboring values minus its old value. Its response is the old value minus the value after a flip. Write sᵢ for this flip and xᵢ = sᵢ s₀. Products of matrices act rightmost first.
3. Compare the ordered list of all noncentral x moves to its reversal as above. Repeat this comparison until every flip response on every test state agrees with its initial value. If the counters also reset, try the next width. Stop at the first width where the counters differ.
4. Give the final diagram one vertex for each letter of the single unrepeated comparison, including the inverse letters. Keep the parent formula and use the measured comparison period as the extra relation in the pair rule.

| Branches tried | Noncentral moves | First response return | Counters at that return |
|---:|---:|---:|---|
| 1 | 2 | 2 | Restored |
| 2 | 4 | 3 | Restored |
| 3 | 6 | 5 | Changed |

There are now 6 forward letters and 6 inverse letters. The size convention gives 12 places. The parent rule gives arms 4,4,3. The arithmetic uses integers throughout. No modulus is requested. This exact run terminates. No general termination claim for modified searches is needed.

**Where the freedom remains.** The size convention in step 4 is the least justified part. Counting noncentral moves instead of all places would give 13 places and the 4,4,4 diagram. Its even subgroup is two Monsters in direct product. The one-vertex difference matters. Choosing two layers also matters. A one-layer four-branch star already has a changed-state response return after two comparisons. The later pair rule uses the usual exponents 2 and 3 independently of the measured branch count. The method is an engineered rule for generating a group presentation. It does not yet iterate a single operation from ordinary look-and-say.

## Evidence that the comparison is robust — Finite

* With width three fixed, discovery.py tries prefixes of increasing length. Their first response return periods are 1, 2, 2, 6, 4, 5. Only the sixth prefix leaves a change. Widths one and two reset completely through eleven positions.
* All 36 orderings that keep the inner layer before the outer layer produce an equivalent relation. Of all 720 permutations, 288 produce the target orbit up to sign. The other 432 give period three and a different displacement.
* A broader search on the fixed 12-place diagram removes the forward/backward pattern. Consider connected supports and words in the original reflections. At the first response return, require a nonzero change whose entries have a common factor greater than one. The first successes occur at nine letters. All 384 surviving nine-letter representatives give the same relation up to conjugacy and inversion. The search does not insert the number ten. It measures ten for every winner. This search supplies a different criterion and costs more to specify.

The search discards commuting reorderings by keeping the lexicographically earliest order and prunes identical adjacent letters after commutation. A shorter word obtained by cancellation might lose part of its support. For the search through length nine, the only singular connected supports have sizes seven and eight. Losing a letter entirely would leave a proper finite type subdiagram, which cannot produce a nonzero translation. The counts are for the actual surviving strings, not distinct group elements. The independent rank test checks all connected supports through nine vertices. Invertible supports cannot hide any displacement because A X = A then implies X = I. audit.py uses a 60-round guard and aborts on exhaustion. No case reached the guard. The three eight-node supports are the other possible affine trees with arms 3,3,1. None gives a winner. The audit shares word generation with drift.py and checks the arithmetic separately.

## Why the output is the Monster — Theorem

The proof uses known group theory. The construction programs do not call a Monster package. Here are the links between the calculations and the proof.

1. In the ordinary Coxeter tree on the twelve places use involutions sᵢ. Conjugation by s₀ inverts each xᵢ = sᵢ s₀. The pair relations above present the even subgroup before the extra relation. Indeed, simultaneous generator inversion preserves the relations up to cyclic shift and inversion. Adjoining an involution acting by this automorphism restores the original Coxeter presentation, with sᵢ = xᵢ s₀. This argument proves that the listed even relations suffice.
2. On the first seven places the Cartan matrix A has diagonal 2 and entry −1 on edges. The responses are exactly A times the state matrix. A response return means A X = A. The null vector in layer order is δ = (3,2,2,2,1,1,1)ᵀ. Exact multiplication gives X = I + δ f for the fifth comparison, with f = (−3,6,3,0,−3,−3,−3). Thus X differs from the identity even though every local response has reset.
3. The ordinary affine E₆ representation is faithful. Removing node 6 leaves finite E₆. Its reflections act on the first six entries of the shear row by f ↦ f − fᵢ Cᵢ, with C the finite Cartan matrix. The seventh entry is determined by fδ = 0. The verifier generates the 216-element orbit of the classic spider's shear and checks that the comparison row belongs to this orbit or its negative. Conjugation and inversion preserve the normal closure. Therefore this comparison imposes exactly the classic spider relation, including inside the larger tree.
4. Typically the even subgroup would need both the relator and its conjugate by s₀. The classic spider is an odd word raised to the tenth power. Its odd base commutes with it. The conjugate or inverse of the relator likewise has an odd element centralizing it. Thus every odd conjugation of the relator is achievable by even conjugation, and a single extra relation suffices.
5. The established identification Y₄₄₃ ≅ M × C₂ makes the even subgroup exactly M. The known identification is an external theorem. The program constructs a finite presentation and does not enumerate the Monster or provide efficient multiplication.

The 93-token variant is checked by relabeling the checkpoint 27 direct output, allowing inversion of generator labels whose square is already one, cyclic rotation or inversion of relators, and permutation of the pair list. Its proof depends on checkpoint 27's equality of the local translation kernels. The geometry run copies both JSON inputs from checkpoint 27.

## Costs under the same output contract — Finite

Each file includes the complete generator of a direct presentation, returns the same triple (rank, relators, no further selection), and needs only standard Python. Tokenization follows checkpoint 27. The full source files, including the call and any imports, are charged. No test code, evidence or proof enters those figures. zlib uses level 9. The machine-readable output uses signed generator numbers with each word equated to the identity.

| File | Description | Tokens | Bytes | zlib bytes | Expanded letters |
|---|---|---:|---:|---:|---:|
| standard.py | Published spider, direct conversion | 99 | 167 | 138 | 321 |
| minimal.py | CP27 replacement, direct conversion | 93 | 161 | 136 | 297 |
| order.py | Forward against reverse, supplied sizes | 97 | 181 | 141 | 321 |
| discovery.py | Search prefixes on a given tree | 323 | 827 | 379 | 321 |
| feedback.py | Search widths, use comparison length | 321 | 831 | 386 | 321 |
| drift.py | Broader word search on a given tree | 735 | 1,994 | 798 | 321 |

The old direct program cost 377 tokens for both versions. Most of that overhead was the generic conversion from a tree into an ambient presentation and then a direct presentation. The new programs emit the direct relations immediately. The new six-token advantage is sensitive to how words are written. In the checkpoint 27 encoding of a powered block on the original seven reflections the classic still wins 41 bits to 48. This is a change of language and alphabet, not a universal information bound.

## Reproduction

Use Python 3.10 or newer. Each construction file can be run on its own and leaves its output in result. For example use python -c "from feedback import result; print(result)" from this directory. For the audit, install NumPy if needed and run python audit.py followed by python verify.py with assertions enabled. The search outputs search.json. Verification writes scores.json and monster.json, which is the common result of order.py, discovery.py and feedback.py. The tests use small integer matrices, with Python integer powers to avoid overflow. No claim of historical novelty or global minimality is made.

Sources for the external identification and benchmark are T. Gannon, Monstrous Moonshine — The first twenty-five years, equation 2.2 and following, https://arxiv.org/pdf/math/0402345 and J. N. Bray, Sporadic Monster group M, https://webspace.maths.qmul.ac.uk/j.n.bray/web/Pres/Mnst.html . See checkpoints 26–27 in the cumulative archive for the local representation, lattice proof and direct-presentation derivation.
