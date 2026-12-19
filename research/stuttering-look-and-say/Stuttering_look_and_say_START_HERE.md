# Stuttering look-and-say (Comes, 2022)

**Scope:** base-10 digits, seed `0`, generation zero. This is a literature result and independently regenerated seed-specific certificate, not a newly discovered growth constant.

## Source and rule
Jonathan Comes, *Stuttering look and say sequences and a challenger to Conway's most complicated algebraic number from the silliest source*, arXiv:2206.11991 (2022), Theorems 1–2, Sections 2.2–2.4, Appendices A–C: https://arxiv.org/abs/2206.11991 ; PDF https://arxiv.org/pdf/2206.11991. OEIS A355316: https://oeis.org/A355316.

Replace each maximal run of n copies of digit d by the string `str(n)*n + d`. The decimal convention is essential (e.g., a run of ten emits ten copies of `10` followed by d). Do not treat 10 as an atomic integer symbol. The first terms are 0, 10, 1110, 333110, 333322110, 4444322222110.

A cut after a zero and before a nonzero digit is permanent: every descendant of the left word ends in zero, and every descendant of the right word begins with the nonzero leading decimal digit of a positive run length. Induction proves independent evolution. Splitting at all such cuts yields a closed seed-0 grammar, starting at `10` in generation 1. This is the same finite reproduction-matrix method as Conway's classical look-and-say, but uses decimal zeros as guards rather than the classical splitting theorem.

## Results and independent verification
The literature identifies 714 common elements and the growth constant as the largest real root of an irreducible monic degree-415 polynomial p (Appendix C). Comes also reports the same growth constant for all ten single-decimal-digit seeds; general nonempty decimal seed decomposition is conjectured there, not established here. The characteristic polynomial of the 714-state matrix is x^283 (x-1)(x+1)(x^2+1)(x^4+1)(x^8+1) p(x), as reported in the paper.

The new code independently generates 714 reachable words, maximum word length 45,460, maximum edge multiplicity 1,593. It checks all decays, strong connectivity and graph period 1. Hence the matrix is primitive; positive length weights and the nonzero initial state imply N_n ~ C lambda^n for C>0, including ratio convergence. Modular Berlekamp–Massey followed by CRT recovers a degree-415 monic scalar recurrence polynomial from exact lengths. Exact integer checking yields 1,014 consecutive zero residuals starting in the generation-1 sequence; the 714-state matrix and Cayley–Hamilton imply every future residual vanishes. The residual for the recurrence beginning at generation zero also vanishes. Thus the same polynomial annihilates the full seed-0 length sequence. Primitivity implies its growth constant is a root, and the published irreducibility of p makes the recurrence minimal. The coefficients are independently reconstructed; their leading and trailing terms agree with Appendix C. The root approximation is 1.445330011726338194098604844630982163755680052906889547420079411635917. Irreducibility and the full characteristic polynomial factorization have not been independently rechecked here; they are attributed to the cited work. No full arbitrary-seed theorem is claimed.

## Files and commands
- `reconstruct.py`: standard-library exact grammar and lengths generator.
- `grammar.json`: BFS-indexed words and reproduction multiplicities (indices differ from the paper's abundance ordering).
- `lengths.txt`: exact lengths starting at generation zero, one per line.
- `recover_polynomial.py`: optional modular reconstruction (numpy, sympy). `recurrence.csv` and `Stuttering_look_and_say.csv` contain the same 416 coefficients in descending order.
- `verify_stutter.py`: standard-library exact verifier. Run `python verify_stutter.py` from this directory; `verified.log` records output. The decimal root printed is numerical, not an interval certificate.

## Name ambiguity: a distinct fixed-repeat variant
Brier, Géraud-Stewart, Naccache, Pacco and Troiani, *Stuttering Conway Sequences Are Still Conway Sequences* (2020), https://arxiv.org/abs/2006.06837, consider repeating every output digit twice (or three times), rather than repeating each count n times. Their look-and-say-again variant has Conway's original growth constant (degree 71) by a commuting-map argument; it is not the degree-415 sequence. This handoff's primary entry uses Comes's definition; the fixed-repeat variant is a literature reference only.
