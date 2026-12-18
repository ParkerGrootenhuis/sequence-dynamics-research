# Continue research

## Primary objective: positive realization of the NC2 population tail
Current upper bound 1869, lower bound 1538. Target characteristic polynomial at dimension 1538 is (x-1)Q(x), where Q is the minimal degree-1537 tail recurrence polynomial. Its trace and fifth trace vanish, so a candidate graph has no loops or closed walks of length five. The candidate passed necessary trace/primitive walk tests through 300; these are not sufficient for existence.

1. Investigate constructive nonnegative integer realization of (x-1)Q(x), with exact initial/output vectors matching the scalar sequence. A spectrum alone does not prove population equivalence.
2. Explore invariant-cone or lattice generators in the reachable/observable space; use exact intertwining identities to certify any reduction. Both sQ(A)=0 and Q(A)w=0 are certified in the latest report.
3. Explore nonnegative trajectory-preserving rewrites A'=A+xv where sA^t x=0. Unlike UV/VU these can alter hidden eigenmodes. Prior four successful rewrites did not remove nonzero eigenvalues. The seven identified redundant directions have factor (x-1)^3(x^2+x+1)^2; removing all gives negative trace. Six-direction searches (900 pivot choices) failed, not an impossibility theorem.
4. Avoid unrestricted UV/VU compression as sole strategy: it preserves nonzero spectrum and has a certified lower bound of 1544 in the previous model. Monitor coefficient growth and sparsity, not just dimension.
5. Secondary objectives: classify truly recurrent ordered types separately from seed transients; improve the 113-variable feedback circuit without dense expansion; investigate global optimality of boundary selection.

## Certification standard
Preserve exact integer/rational certificates, prove all-generation equivalence by matrix identities or finite closed grammar, and label finite tests and heuristic failures separately. Keep the previous best full model (1942 states) as well as the best tail (1869 states). The latest full model would have 1943 states and is not a full-model improvement. No new mathematical results are asserted in this handoff.
