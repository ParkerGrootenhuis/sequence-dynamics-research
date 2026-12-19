# Checkpoint 24 — Why five nodes per arm?

[Project and reproduction instructions](README.md) · [Source](code/checkpoint24/) · Run `bash code/reproduce.sh geometry` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

18 December 2026 · A graph completion experiment on the Conway–Simons route

## The short version — Theorem, Finite

Begin with three identical chains meeting at a center. Count the vertices on a longest chain through the center. Keep that maximum fixed. Give every chain of that size a closing vertex that touches its two ends and none of its interior. A chain here is induced, meaning that no two nonconsecutive vertices on it are adjacent. Forbid triangles throughout. Reuse closing vertices whenever possible.

Under these conditions, **five vertices per arm is the largest possible arm length**. Its smallest completion grows from 16 to 19 to 26 vertices. It is unique up to the names of the new vertices. Splitting the final graph into two colors yields 13 points and 13 lines. The verifier assigns actual coordinates over the three-element field and checks every point–line incidence. The order of the plane, its 26 vertices, its degree four, and its 468 longest rings were all measured after completion.

The three-arm family, triangle restriction, preservation of maximum path size, closure condition, preference for the longest feasible arms and smallest completion are choices I introduced. I knew the target when designing the experiment. This is a conditional characterization and a reproducible research result. I have not established historical novelty or an autonomous derivation of the Monster from ordinary look-and-say.

The step to a group uses a separate established theorem. Conway and Simons give a presentation of the Bimonster using the resulting graph and a rule on its 12-cycles. Their alternative extension theorem assumes an upper bound of 26 nodes. My earlier conversational explanation missed that hypothesis. Here the analysis obtains a size bound by a different route, with added graph assumptions. It does not remove a hypothesis from their theorem in the general Coxeter setting.

## 1. Exact question — Heuristic

Let Y(m) be a tree with one center O and three simple arms A, B, C, each having m vertices outside O. Use finite undirected simple graphs. A completion contains this tree as an induced subgraph. Allow edges involving added vertices only. Set L equal to 2m+1, the number of vertices on the longest induced path of the seed. Require

1. No triangle.
2. No induced path on L+1 vertices. Any longer path also contains such a path.
3. Each induced path on L vertices has a closing vertex outside it, adjacent to just its endpoints among the path vertices.

Minimize vertices among completions of each seed. Among seeds that admit a completion, take the largest m. These are two separate optimization choices. No regularity, incidence axioms, field, group, number of closing nodes or degree are supplied. The minimum can equivalently be obtained by keeping one representative for each forced neighborhood type in the successful cases below.

| m | Seed | Completion | Longest path in vertices | Outcome |
|---|---:|---|---:|---|
| 1 | 4 | 4 → 5 | 3 | Complete bipartite graph with sides 2 and 3 |
| 2 | 7 | 7 → 10 | 5 | Petersen graph |
| 3 | 10 | 10 → 13 → 14 | 7 | Incidence graph of the plane of order 2 |
| 4 | 13 | Impossible | 9 | Explicit longer path forced |
| 5 | 16 | 16 → 19 → 26 | 11 | Incidence graph of the plane of order 3 |
| m ≥ 6 | 3m+1 | Impossible | 2m+1 required | Uniform obstruction below |

For m=2 the graph has degree three, girth five and ten vertices. One can identify it as the Petersen graph directly by taking a 5-cycle. Each vertex has one neighbor outside the cycle. Absence of 3- and 4-cycles forces the neighbors to be distinct and joined in the complementary 5-cycle. The exact short-cycle counts are in audit.json.

## 2. The repeated local comparison — Theorem

Take an induced L-path P and a proposed closing vertex w. Together these form an induced cycle of length L+1. Any other vertex v cannot meet that cycle in exactly one neighbor. Otherwise delete one of the two cycle neighbors of the attachment point. The remaining L vertices form an induced path starting at that attachment point. Prepending v gives L+1 vertices, a contradiction.

Thus the existing contacts of v with P determine some entries in the description of w.

| Neighbors of v on P | Required adjacency v–w |
|---|---|
| Zero | Absent |
| One | Present |
| Two or more | Initially undetermined |

If a closer already exists it satisfies these tests. Otherwise enumerate the unknown entries, allowing every assignment. Reject triangles and overlong induced paths. These rejections are permanent because later additions cannot change the edges between vertices already in the candidate. Where a unique pattern remains, every completion must contain a vertex with that pattern. Distinct patterns require distinct vertices. Test whether two representatives could be adjacent by checking the induced graph with that edge. In each successful case with two or more new patterns the edge is impossible. This makes the next graph compulsory inside every completion, up to choice of representative.

The procedure is allowed to report ambiguity. It never guesses an edge or silently splits an ambiguous requirement. If two paths have the same pattern, any one representative closes both. When the compulsory subgraph is itself closed, it is the unique smallest completion. Extra copies are still allowed in larger solutions.

## 3. Proof for all large arms — Theorem

Write A_i, B_i, C_i for the ith vertex from the center on each arm. For m at least two, the three initial tip-to-tip paths require three distinct new vertices X,Y,Z. Their contacts with the original tree are forced by Section 2.

    X touches A_m, B_m, C_1
    Y touches A_m, C_m, B_1
    Z touches B_m, C_m, A_1

Any pair shares a neighbor, so these three are mutually nonadjacent by the triangle restriction. This 3m+4 vertex graph occurs as an induced subgraph of every possible completion. Repeated indices below denote consecutive vertices in the indicated order.

For every m ≥ 6 consider the following chain.

    A_3 ... A_m, X, B_m, Z, A_1, O, B_1 ... B_(m−2)

It has (m−2)+5+(m−2)=2m+1 vertices. The stated contacts show that the chain has no shortcuts. There is no existing closer. A new closer W must touch A_3 and B_(m−2). Outside the chain C_m has just one contact, with Z, so W must touch it too. The only vertices outside the chain having two or more contacts are A_2, B_(m−1), C_1 and Y. Of those, the first two touch the corresponding endpoint and Y touches C_m. Triangles exclude all three. The remaining question is whether W touches C_1.

If it does not, the following is an induced path.

    A_1, A_2, A_3, W, B_(m−2) ... B_1, Y, A_m, X, C_1 ... C_(m−3)

Its size is 4+(m−2)+3+(m−3)=2m+2. The excluded C_1 contact ensures no shortcut at W. The unused A-arm gap separates A_3 and A_m, and neither B_m nor C_m occurs.

If it does, the following is an induced path.

    A_4 ... A_m, Y, B_1 ... B_(m−2), W, C_1 ... C_5

Its size is (m−3)+1+(m−2)+1+5=2m+2. For m ≥ 6 the vertex C_m is absent. The unused A_3 also prevents a shortcut. The full list of contacts given above rules out every other chord in both paths.

Both answers violate the maximum. This covers all m ≥ 6, including arbitrarily large m. The obstruction fails at m=5 because C_5 is then C_m and supplies extra edges. The program contains the two obstruction templates and uses their range of validity to stop the seed search. The general argument above justifies that stopping point. Numerical checks at 6 through 100, 200, 500 and 1,000 supplement the argument.

## 4. The exceptional gap at four — Theorem

For m=4 use the chain

    A_2, A_1, O, B_1, Y, A_4, X, B_4, B_3.

A closer W must touch A_2, B_3 and C_4. Only A_3, B_2, C_1 and Z have undetermined contacts. Triangles forbid the first two and Z. Either answer at C_1 leaves the same induced 10-vertex chain

    O, B_1, Y, A_4, A_3, A_2, W, B_3, B_4, Z.

This violates L=9. The obstruction certificate in growth.json gives the rejecting witness for every one of the 16 assignments.

## 5. Five succeeds, and the geometry is checked independently — Finite

At m=5 the initial three longest chains force X,Y,Z. On 19 vertices there are 96 induced paths of length 11 in vertex count, ignoring reversal. Exactly 24 lack closers. Each has two triangle-free candidate contact lists before the overlong-path test. Just one survives for each. They reduce to seven distinct lists. Every possible pairwise edge among the seven representatives is forbidden, either by a triangle or by an overlong path. The resulting graph has no induced 12-vertex path and all 5,616 induced 11-vertex paths close uniquely. There are 5,616/12=468 induced 12-cycles.

The independent verifier uses sets in place of bit masks. It reconstructs each feasible graph, checks the longer-path prohibition, enumerates every closure and checks that edges among new representatives cannot occur. It then two-colors the 26-vertex graph and checks that every pair on either side has exactly one common neighbor. To avoid relying on a classification theorem, it selects four points with no three collinear, assigns projective coordinates, then obtains remaining points and lines by repeated cross products modulo three. It checks that all 13 projective coordinates occur on each side and that all 169 possible point–line pairs satisfy incidence exactly when their dot product vanishes. The same test modulo two recovers the Fano plane on the smaller branch.

### Allowing triangles at the winning seed — Finite

A second audit drops the triangle prohibition for fixed m=5. The original three new contact lists are still forced. The three mutual edges now have eight assignments. For each assignment, two unmet paths conflict when one requires a contact forbidden by the other. A set of mutually conflicting paths certifies a lower bound on additional vertices. The eight lower bounds on total size were 26, 32, 32, 36, 32, 36, 36 and 34, respectively. Only the empty edge assignment can attain 26.

In that branch the compatibility relation partitions the 24 unmet paths into seven mutually incompatible classes. Within a class all requirements can share one contact list. With seven slots every class must use exactly one slot. There are 16 assignments of the remaining old contacts. Comparing each new vertex to the other classes' paths rules out 15. The last leaves nine undecided mutual edges, hence 512 graphs. Exactly 511 have a forbidden longer path. The sole survivor closes and is triangle-free. This proves that triangle-freeness is unnecessary for the minimum at this fixed seed. We still use it in the proof selecting m among all arm lengths. For m=4 the analogous 23-vertex lower bound cannot be attained even allowing triangles. Larger triangle-allowing solutions there were not classified.

### Two counterexamples — Finite

* Duplicate one vertex of the 26-vertex solution, giving the copy exactly the original neighbors and no edge to the original. The verified 27-vertex graph still meets all three requirements. Thus those requirements alone do not specify a unique graph size. The minimum or a rule suppressing redundant copies is essential for this conclusion.
* An attempted binary shortcut represents a new node by the XOR of its path's seed labels, measures adjacency by the original binary adjacency form, and merges equal contact signatures. It reaches 10 and 14 for m=2 and 3. For m=5 its first three rounds give 16 → 19 → 29 → 1,427. The simple parity rule from the other research route does not unify these cases in this form. No long-term divergence claim is made.

## 6. From the graph to a group — Theorem

Use one involution s_i per vertex. For an edge impose (s_i s_j)^3=1, and for a distinct nonedge impose (s_i s_j)^2=1. These are the simply laced Coxeter relations. They are extra mathematical input. On each longest cycle choose a path of eleven vertices and call its letters p_1 through p_11. Require that the closing vertex equal the word

    p_1 p_2 ... p_10 p_11 p_10 ... p_2 p_1.

These letters act as neighboring interchanges of twelve slots. This word exchanges the first and last slots. That claim is checked by literal swaps in verify.py. The chain relations present the symmetric group on those slots. Equating the closing letter with the word therefore gives the ordinary permutation quotient of the cycle, exactly the deflation relation. A different cut of the same ring gives an equivalent condition, since all cuts hold in that permutation model. This establishes that one relation per ring suffices.

Conway and Simons's deflation theorem identifies this presented group as the Bimonster. The separate 26-node recognition theorem is not used to infer the graph search result. The assumption of having no more than 26 distinct extending nodes in the latter theorem would have been an inappropriate shortcut for our question.

The file presentation.json records the 26 vertices, 52 edges, 468 cycles, and ten definitions of new letters by earlier paths. The verifier checks the cycles independently, expands each defined letter as its endpoint swap word, and substitutes back into every relator. Each defining equality follows from the corresponding ring relation. Thus eliminating the ten names preserves the group. The resulting tripod_relators.json has 16 involutory generators and 819 redundant or necessary relations, comprising 26 square relations, 325 pair relations and 468 cycle relations before substitution. Each list means that the product of the indexed generators equals the identity. The 307,592 expanded letters illustrate why a short generative description is valuable. No claim of fewest generators or shortest presentation is made.

To specify a single Monster intrinsically, take the subgroup of even words and retain its elements commuting with the generator at the original center. In the known Bimonster (M × M) ⋊ C2 the even subgroup is M × M. Indeed, parity is a nontrivial homomorphism because all relators have even length, and each nonabelian simple factor has trivial image in C2. Any odd involution is of the form (a,a^−1) times the swap. Its conjugation on the even subgroup sends (x,y) to (aya^−1,a^−1xa). Fixed pairs are precisely (x,a^−1xa), a copy of M. This gives an abstract specification of one Monster. The run does not enumerate that centralizer, solve the group word problem, or produce the explicit 196,884-dimensional actions of CP23.

## 7. Meaning for a repeated rule — Heuristic

In this route there is a common operation on the graph and in the final presentation. A long chain already describes an end-to-end interchange. Name that description, reuse the name where possible, and require it to agree with the old description. The graph experiment explains one way the particular projective geometry can be forced. The theorem on deflation supplies the group identification. A purely graph-theoretic condition does not by itself prove the group identification.

The major remaining freedom is the choice of equal tripods, the extremal rule and the passage from graph closure to group relations. A useful next challenge is to derive these assumptions from a single local description law, especially to see whether a local prohibition on duplicate descriptions can replace global optimization. The 27-vertex control should be retained in any such test. The program encodes research choices, including an analytic stopping argument constructed after inspecting examples. The result is not a blind prediction of the Monster, a shortest-program proof, or a claim that Conway and Simons's original reasoning took this route.

## 8. Reproduction and sources

Run these from checkpoint24 with Python 3.10 or newer, assertions enabled. Only the standard library is used.

    python completion.py
    python obstruction.py
    python verify.py
    python allow_triangles.py
    python parity_control.py
    python illustrate.py

The final command generates Y_to_26.html. Its four stages and 27 chain selections were checked programmatically with simulated drawing calls. The local browser executable could not launch, so the visual layout was not inspected in a live browser. The diagram presents a stored run, while completion.py builds the graph independently. The geometry run regenerates these files in checkpoint24.

* J. H. Conway and C. S. Simons, 26 Implies the Bimonster, Journal of Algebra 235 (2001), 805–814. https://doi.org/10.1006/jabr.2000.8494
* C. S. Simons, Deflating infinite Coxeter groups to finite groups, section 3, Theorems 3.1 and 3.2. The two distinct statements and the node bound are reproduced here. https://www.researchgate.net/publication/2387006_Deflating_infinite_Coxeter_groups_to_finite_groups
* C. S. Simons, An Elementary Approach to the Monster, American Mathematical Monthly 112 (2005), especially section 4. https://users.rowan.edu/~simons/simons_monthly.pdf

The graph lemmas, extremal formulation, certificate searches and numerical counts above are the arguments and experiments of this checkpoint. The cited authors' group results are used as stated. No external review or exhaustive prior-art search has been performed.
