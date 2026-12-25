# SLS11 — Coarse grading exchange forces the Monster algebra and its full exchange operator

17 December 2026. This checkpoint removes the explicit SLS10 exchange matrix from the hypotheses. Instead impose elementary conditions on an *unknown* orthogonal involution, describing a swap of two parity gradings, together with the existence of a non-spin-factor commutative metric product compatible with the already constructed centralizer. Three small square-Gram comparisons then force the numerical mixed product. The involution is determined up to an exactly classified frame-character gauge. We reconstruct its entire 196884-dimensional action by covariance, independently of the previous Ising operator and previous explicit Hadamard rule, then compare every block.

**Scope:** this is conditional recognition, not an unconditional derivation of the Monster from look-and-say. We still supply the Leech-derived metric state space, compatible centralizer, unit and a coarse parity-interchange consistency condition; existence of a nondegenerate product with that exchange is inherited from the known Griess realization, not proved independently here. The replacement is nevertheless strict: no numerical exchange entries or spectral/fusion axioms occur in the new hypotheses. The proof of triangle-sign rigidity below uses one established Conway pair-transitivity theorem. The earlier project already used Conway generation and established Monster identification. No Monster tables or matrices are numerical inputs to the reconstruction.

## 1. Statement and inputs

Use SLS10 notation W=A+E+R, with A=Sym(H), H=R^24, E the 98280 antipodal shell lines, R=H tensor spin space of 4096 labels. D_j=A_jj, A_jk=(e_j e_k^T+e_k e_j^T)/2. The metric on matrices is 2tr(AB); E_p and R_j,x have squared norm 2; unit u=I/4. Write v for the integer shell representative, alpha=v/sqrt(8), P_v=vv^T/8. The adapted residue is p=(a_p,b_p) in F2^12+F2^12. The extraspecial shifts Q_p=X^a Z^b act on spin labels; on E the conjugation character; on A identically. Denote central parity by z (negative on R), the frame Z subgroup by F={Z_b}, and w=Z_1 (the bit distinguishing odd integer shell vectors in the adapted label coordinates). All data can be built from the greedy code.

Assume an unknown commutative bilinear product m, Frobenius for the metric, with unit u, compatible with the SLS05 lattice lifts and extraspecial group. For at least one shell line suppose E_p^2 is not a scalar matrix I. By earlier representation reductions this anisotropy holds for all. Assume there is an unknown orthogonal product-automorphism J with:
  1. J^2=1.
  2. J fixes each coordinate projector D_j.
  3. J commutes with the frame character subgroup F pointwise.
  4. J z J^{-1}=z w.

The last two say J interchanges the two parity gradings z and zw, fixing w; on each odd character block it exchanges the E and R subspaces; on each even block it preserves parity. On the zero block it can mix A with E. We do NOT specify how it acts within any subspace; not even that a basis vector maps to a basis vector.

**Theorem (using the established rank-four Conway line action).** All such products are
  m = s m_G^eta + (1-s)m_0, s != 0, eta in {+1,-1},
where m_0 is the universal spin factor of SLS10 and m_G^eta is the Griess product or its conjugate by global E sign. For fixed eta the qualifying exchange involutions are exactly the 4096 products Z_b J_0^eta with b any 12-bit character. J_0 is the SLS10 direct exchange (eta=+1) and J_0^- is its global E-sign conjugate. Thus, after the sign gauge, adjoining ANY qualifying exchange to the constructed centralizer generates the same Monster, by SLS10's existing identification and maximality proof. The group does not depend on this residual gauge or nonzero s. The statement is restricted to the metric geometry and fixed D_j, F, w; it does not classify all Monster involutions.

## 2. Normalize without any spectral or idempotence assumption

The representation lemmas SLS05 section 2 imply
  E_v^2=rI+sP_v;
  A E_v=(r tr(A)+s alpha^T A alpha) E_v;
  A R=(a A+b tr(A)I)R;
  E_v R=(cI+dP_v) tensor Q_v applied to R.
Here r=(1-s)/6 by Frobenius and unit. Unit-preserving orthogonal symmetries preserve m_0. Replace m by (m-(1-s)m_0)/s, possible since anisotropy means s!=0. After this normalization r=0, s=1 and all assumptions persist. We will undo normalization at the end.

Frame character x odd: E_{p_i(x)} indexed by the unique distinguished coordinate i, |v_i|=3 and all others 1; there are 24 lines. Both E_x and R_x have dimension 24. The D_j multiplication spectrum on E_x is 9/8 on i=j and 1/8 on the other 23. Its spectrum on R_x is a+b once and b 23 times, unless equal (impossible). J preserves D_j and exchanges the spaces, so
  a=1, b=1/8,
  J E_{p_i(x)}=e_i(x) R_{i,x}, J R_{i,x}=e_i(x) E_{p_i(x)}, e_i(x) in {+1,-1}.
This local character matching forces a pure signed swap; no swap entry was given.

## 3. Three square Gram comparisons force the mixed coefficients

Put h=c+2d (the mixed diagonal coefficient on the two occupied coordinates of a frame vector). By the Frobenius metric,
  J P_{p_i(x)} = R_{i,x}^2
    = D_i + I/8 + sum_(frame f) (-1)^(b_f.x) [h if i on f else c] E_f.
The A part follows from a,b; E coefficients follow from the mixed form, and character preservation excludes all other terms. There are two frame lines on each coordinate pair. For odd x their phases are opposite. The squared norm of P_v is 32 and that of D_i+I/8 is 13/4.

First compare a square with itself. There are 23 incident coordinate pairs and 253 nonincident pairs, so
  32 = 13/4 + 4(23 h^2+253 c^2)
  23 h^2+253 c^2=115/16.

Second compare odd shell vectors with the same distinguished i=0 and code sign masks differing by an octad O not containing i. Their physical dot product is 2 and their projector inner product 8. The A parts coincide. The sign-product sums over incident and nonincident pairs are 23-2*8=7 and 253-2*8*15=13. Hence
  8=13/4+4(7 h^2+13 c^2)
  7 h^2+13 c^2=19/16.
These two linear equations in h^2,c^2 uniquely give 9/64,1/64.

Third take two different distinguished coordinates at common reference character x=1 (all-plus template, except -3 in the distinguished position). Their physical dot is 2, square inner product 8 again. Their A-component inner product is 5/4, so the loss of inner product from the first norm is 24, of which 2 is the A contribution. The incidence lists differ at 22 pairs of each type; phase factors agree. The loss of E inner product is 4*22*(h-c)^2. Thus (h-c)^2=1/4. Consequently h,c have opposite sign and
  c=eta/8, d=-eta/4, eta=+1 or -1.
Global E sign transport interchanges the two conventions, preserving the prescribed linear group. Hence assume eta=+1 in the rest of the proof.

These are exactly the established mixed Griess constants, forced by square compatibility rather than Ising eigenvalues or fusion. The three witness square comparisons are checked in coarse_exchange.py, which solves the two rational equations and the sign choice, then computes geometric and spin-square Gram matrices in integer units. The first three test projectors have Gram matrix times 64
  [[2048,512,512],[512,2048,128],[512,128,2048]].
No multiplication table was input to these tests.

## 4. Force the zero-character exchange

For each even a, let c(a) be the unique binary Golay mask with c_0=0 corresponding to the frame characters: on a frame minus line (opposite signs) on j,k the phase of a is (-1)^(c_j+c_k). For x odd let c=c(x+1), so the odd-shell vector with distinguished i is represented by
  v_j=(-3 if j=i else 1)(-1)^c_j.
Its frame-minus phase is (-1)^(c_j+c_k), frame-plus the opposite. These relations follow from the adapted labels and code sign geometry and are checked exhaustively on generators and the entire odd shell in the script.

The formula for J P_v from section 3 has A part equal to diag(P_v). For each pair j,k its shell component is (v_j v_k/8)(E_jk^- - E_jk^+). Hence, because the P_v span Sym(H),
  J A_jk=(E_jk^- - E_jk^+)/2, J D_j=D_j.
To justify the span: varying the code mask (mod complement) at a fixed distinguished i, the 276 pair characters of weight two are all distinct nonzero (dual minimum 8). Their Fourier components recover individual nonzero off-diagonal matrices; averaging recovers D_i+I/8, and varying i spans diagonals. J involutive gives its reverse on the difference of E lines.

Let B_jk=E_jk^-+E_jk^+. The remaining zero-character positive parity space after span of A and differences is exactly span of these B. Their simultaneous eigenvalues under multiplication by D_i (2 if incident and 0 otherwise) distinguish each pair. Hence J B_jk=t B_jk, t=+1 or -1. To fix t use the shell squares E_-^2-E_+^2=-8 A_jk, and A_jk B_jk=-2(E_- - E_+). The difference of squares of their images equals -4t(E_- - E_+); applying J to the original difference gives -4(E_- - E_+). Thus t=1. All the matrix/frame action is forced as in SLS10.

## 5. Force shell triangle coefficients and relative odd signs

For distinct shell lines the product can be nonzero only when their label sum is a shell line, equivalently |alpha.beta|=2 (SLS05 section 3.3). The signed coefficient relative to the Pauli cocycle is constant on all such ordered pairs: the compatible lifts act on the unknown product and on the cocycle formula with precisely the same signs. Here use established Conway pair transitivity; no new orbit computation or unsupported transitivity assumption. The Co1 rank-four line action has point-stabilizer suborbits of sizes 1,4600,46575,47104, ATLAS entry for Co1 on 98280 points (link below). These are exactly the four sizes of the geometrically invariant absolute inner-product classes, computed in SLS03, so the class |alpha.beta|=2 is one orbit. The compatible lifts generate all Co0 by the generation theorem used in SLS10. Therefore for an unknown real scalar K,
  E_p E_q=K (-1)^(b_p.a_q) E_(p+q) when |alpha.beta|=2.
Here the cocycle has the required covariance directly from Q_p Q_q=epsilon Q_(p+q), so no product constants are being assumed.

At x=1, the unique connecting frame line between p_i(1),p_j(1) is the minus line f_ij; the cocycle f_ij,p_i is +1. Apply J:
  K e_j(1) R_{j,1} = e_i(1) J(E_f) R_{i,1} = e_i(1) R_{j,1}.
The last equality uses section 3 mixed coefficients and section 4 zero-block exchange. Thus K is ±1, and multiplying the consistency equations around a triangle of distinct i,j,k gives K^3=1; K=+1. This fixes every shell triangle product. In general odd x, the connecting frame line sign is minus if c_i=c_j, plus otherwise, with cocycle +1 in both cases. On R_i,x its J image multiplies to (-1)^(c_i+c_j) R_j,x. Consequently
  e_j(x)=g(x)(-1)^c_j, g(x) in {+1,-1}, c=c(x+1), c_0=0.
Thus all relative signs in the odd swaps are forced. The only apparent freedom is one common sign per odd character.

## 6. The remaining freedom is exactly a 12-bit frame gauge

Fix x,y odd with x+y=a even. Write M_p=(I-2P_v)/8, invertible because its eigenvalues on the orthogonal and parallel directions of v are 1/8 and -7/8. On the character-R spaces the reciprocal mixed equality
  J(E_{p_i(x)} R_{j,y}) = J(E_{p_i(x)}) J(R_{j,y})
determines the block J_a on R_a: the left factor on input e_j is M_{p_i(x)} times phase (-1)^(b_p.y), and the right column is e_i(x)e_j(y) M_{p_j(y)} e_i times phase (-1)^(b_q.x). In other words, invert just a 24x24 rank-one perturbation.

Compare with the existing solution J_0, whose g_0(x)=-1 (existence and comparison from SLS04/10); both use the mixed constants now independently forced. Set h(x)=g(x)/g_0(x). The column equation gives
  J_a|R_a = h(x) h(y) (J_0)_a|R_a.
The left side depends only on a=x+y, not x. Hence h(x)h(x+a) is independent of odd x. On the affine coset 1+V of even V, h(1+v)=h(1)chi(v) for a character chi of V: comparing x=1+u with x=1 for a=v gives multiplicativity chi(u+v)=chi(u)chi(v). Conversely every such affine character has a unique extension x -> (-1)^(b.x) on the entire 12-bit space (including its value at x=1). Exactly 4096 choices.

Normalize by Z_b, which commutes with every frame-preserving J and is a known product automorphism fixing D_j. Its action on E_p and R_i,x multiplies by the same phase at common character, so it removes h. We now have J equal to J_0 on all odd sectors and all R, and on the zero A/frame sector. On each nonzero even character shell block, every octad line z can be represented as the sum residue of two odd lines p_i(x),p_i(y) with same distinguished i outside the octad and x+y=a_z. This follows from taking odd code templates whose signs differ on that octad; varying code mask projects onto all even sign restrictions on that octad (SLS05). For each such p,q, shell product is the already derived epsilon E_z. Thus the equality
  epsilon J(E_z) = e_i(x) e_i(y) (R_i,x R_i,y)
determines its entire image from Frobenius, the mixed coefficient and geometry. In particular it equals J_0(E_z). This also proves no additional octad sign choice. All J equal Z_b J_0 after gauge; direct family conversely satisfies all conditions for known m_G, since J_0 preserves frame characters and Z_b commutes with it. The group generated by the centralizer plus J is identical to that using J_0.

## 7. Conclude product uniqueness

After global sign and character gauge above, the normalized unknown product and standard m_G both have the full direct exchange J_0 as automorphism. SLS10's rigidity theorem (unit, metric, centralizer and exact exchange) now applies. Their common shell square equals P_v, hence s=1 in that theorem and the product equals m_G. Equivalently use its difference proof: all mixed terms, all shell terms, and all R products already coincide; exchange sends off-diagonal matrices to shell differences, so only a diagonal cubic could remain; sextet mapping trace-zero diagonal (1,1,1,-3) to zero diagonal kills that cubic. Undo normalization and shell sign to get the theorem in section 1. Orthogonal symmetry of every nonzero-s product is the Monster using established identification; the excluded s=0 is the universal spin factor with continuous orthogonal symmetry.

## 8. Independent numerical reconstruction of exchange from covariance

coarse_exchange.py constructs the geometry and emits integer matrices in units of 1/8, with NO input direct triality matrix, Ising axis, spectral polynomial or Griess table. It fixes the residual affine gauge g(x)=-1; choice of gauge does not alter generated group. It uses the derived coefficients and:
- zero block: forced 3x3 exchanges/coordinate diagonal fix;
- odd block: derived signs from the frame-character mask;
- even R: choose input x=1,i=0,y=1 xor a, construct the right-hand covariance matrix above; compute the exact inverse of 64 M=8I-2vv^T as (28I-vv^T)/224; obtain 8 J_a by exact integer division;
- octad E: for each line select a witness pair of odd lines with same distinguished i outside that octad, and use the above shell-product equation. The coefficient of R_i,x R_i,y on any such octad line q is (-1)^(b_q.y)/8 because v_i=0; this follows from the derived c,d and Frobenius, not a stored Hadamard kernel. This reconstructs the entire 64x64 exchange from witness residues.

Only after the recovered-block implementation is defined does audit import the previous direct Triality for exact comparison. It also checks involutive square and weighted symmetry independently. Results in coarse_exchange.log: every entry of 4096 blocks, 12,105,552 entries across 196884 dimensions, agrees. Block sizes 876:1, 48:2048, 88:759, 24:1288. Negative eigenspace dimension 96256 is measured, not supplied. The reconstructed octad transform is precisely the quadratic-sign Hadamard operator from SLS10, although that formula is not used to create it. The independently reconstructed even R operator is exactly the prior diagonal sign rule. This is a derivation of the block actions conditional on reciprocal exchange, not a new independent proof of the existence of such a reciprocity symmetry. The audit compares to prior SLS10 whose identification imports known Griess/FLM and Miyamoto facts, so comparison is not wholly independent mathematical existence evidence.

## 9. Next research target

Continue peeling off input conditions, especially the remaining existential demand of an anisotropic m and a parity-exchanging J. Investigate whether a uniform rule on pairs of descriptions necessarily admits that exchange, perhaps deriving the fixing of D_j (now imposed) from an intrinsic frame incidence characterization and replacing the requirement of a prescribed frame character subgroup by a locally witnessed mutually commuting description algebra. Then attack the supplied direct-sum state space itself: find the rule that generates the geometric projections, shell tokens and spin tokens together, rather than adjoining them after finding the code. A negative uniqueness/existence result for other candidate geometries would be especially informative. Avoid counting a conditional recognition proof as spontaneous emergence; do not assert absolute Kolmogorov minimality.

## Reproduction

From the handoff root:
  python checkpoint11/coarse_exchange.py
  python checkpoint11/coarse_exchange.py --greedy

The second run uses the length-free binary greedy discovery loop SLS08, code-to-shell construction SLS10, and no cyclic relabeling. Exact calculations use Python, NumPy and SymPy. See logs for completed execution. The entire earlier archive stays intact.

References: ATLAS of Finite Group Representations, Co1 on 98280 points, rank 4 and suborbit lengths, https://brauer.maths.qmul.ac.uk/Atlas/v3/permrep/Co1G1-p98280B0 . Conway and Sloane, Sphere Packings, Lattices and Groups, ch. 10 for minimal-vector line action and Conway generation. Prior checkpoint references for Griess/FLM, Miyamoto and Monster maximal 2B centralizer; imported identification not new. 

### Second-coordinate replication (completed)

coarse_exchange_greedy.log records the first rootless balanced perfect extension at computed extended length 24 and distance 8. The raw generated coordinates again recover all 4096 blocks, 12,105,552 entries, and all 196884 dimensions exactly, with no canonical-coordinate isomorphism. In both runs the script checks the three Gram witnesses, the entire odd code-template correspondence, all reciprocal even-R block inversions, and coverage of every octad line by odd-pair witnesses; every block passes exact square and weighted-symmetry tests. Numerical entry comparisons total 24,211,104 across the two runs.
