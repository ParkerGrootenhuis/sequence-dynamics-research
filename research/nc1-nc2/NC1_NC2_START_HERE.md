# NC1 and NC2 minimal irreducible growth polynomials

Seed (1). For each maximal identical run of value v and length k, emit (k+l,v) for NC1 or (p+k+l,v) for NC2, where p,l are adjacent run lengths, with zero at the exterior.

## Results
The previous closed grammar archive establishes exact reproduction matrices, scalar recurrence polynomials P1 (degree 759) and P2 (degree 1536) for the dominant components, and rational Perron bounds. In this round the original grammar transitions, all boundary certificates, both Perron bounds and both core exact annihilators were rerun successfully.

Exact monic factorizations:
- P1 = (x-1)(x^6+x^5+x^4+x^3+x^2+x+1) H1, degree H1 = 752.
- P2 = (x-1)(x^2+x+1) H2, degree H2 = 1533.

H1 and H2 are irreducible over Q, as certified by modular factor degree intersections. Since the removed factors have only unit-modulus roots and the Perron roots exceed 1, these are the minimal polynomials of the growth constants. Coefficients in descending order are in NC1_minimal_growth_polynomial.csv and NC2_minimal_growth_polynomial.csv (also rem1.json and rem2.json). H1 has 750 nonzero coefficients; H2 has 1532.

Certified refined intervals (width 10^-25):
- NC1 [1.4229287786760532396523537, 1.4229287786760532396523538]
- NC2 [1.4863439643631055840489708, 1.4863439643631055840489709]

## Irreducibility proof
A monic proper rational factor is monic integral by Gauss's lemma. Its degree is preserved modulo every prime. For a squarefree reduction, a rational factor's degree must be a subset sum of the degrees of distinct modular irreducible factors. A proper factorization has a factor of degree <= floor(n/2). For NC1, intersect possible degrees from primes 5,11,13,17,19,23; the intersection is empty. For NC2, primes 2,5,17 suffice. The complete factor-degree lists and intermediate intersections are in irreducibility_certificate.json. Each list was obtained by exact distinct-degree factorization using gcd(f,x^(p^d)-x), stripping discovered factors. The final residual when the loop stops has at most one irreducible factor by the degree bound. No floating-point factorization was used.

## Verification
`python verify.py` checks exact factor multiplication, rational bracket endpoint signs, and the subset-sum degree certificates from the saved modular outputs; `python verify.py --recompute` also recomputes each modular factor-degree list (requires g++ and may take longer than a single tool timeout). `python refine.py` verifies the original interval contains only one root by exact positive derivative bounds and verifies the refined signs. The prior handoff, nested here, contains the complete grammar and exact recurrence verification instructions. The new result does not require factoring the full population recurrence or asserting that algebraic degree uniquely measures complexity. No external peer review has been performed.
