# Current update — checkpoint 37 (17 December 2026)

Read `one_sided_rg_latest/CHECKPOINT_37.md` first. The one-sided RG upper asymptotic remains OPEN. CP37 proves a strengthened small-edge criterion, a young-green witness lemma, and an alternative weighted reservoir/fusion budget. Sufficient targets are now E2+Es=O(log T) (CP36) OR D+F=O(log T) (CP37). Exact conditional tail diagnostic reaches 10^25; E2=Es=D=F=0 on that finite run. Subjective proof completion: 89% (previous 87%). No all-time endpoint-event bound is claimed. All other project archives and polynomial tables are unchanged. Historical CP36 material follows.

---

# One-sided RG — current proof state, checkpoint 36

**Read first:** `proof_guides/One_Sided_RG_START_HERE.md`, `CONTINUE_RESEARCH.md`, `RG_CHECKPOINTS.md`, then `one_sided_rg_latest/CHECKPOINT_36.md`. Complete history 1–36 is retained. The new restart bundle is `archives/One_Sided_RG_Complete_Restart_Handoff_26_to_36.zip`; extract the inner checkpoint ZIPs separately.

- Exact target: `N(t)=4 sqrt(t/3)+O(log t)`. The full theorem and unconditional exponential growth constant 1 remain open. The lower bound `N(t)>=4 sqrt(t/3)-O(log t)` is established within the inherited proof framework (34), pending independent verification. Alternative single-red seeds a>=3 have an immortal green by the archived theorem; no new R1 immortality claim.
- Checkpoints 26–30: global clean feeding and no trapped G3; protected cuts, quadratic left clock, geometric terminal reset clock, arbitrary-width separated-marker grammar, exact arithmetic domains, and bounded-time large-reservoir capture.
- Checkpoints 31–33: bounded red genealogies, exact green and reservoir ledgers, two-green injection per left-clock cycle, and compensated population accounting. These include computer-assisted finite certificates with claimed domain reductions.
- Checkpoint 34: birth-indexed interlaced deadlines, protected bulk independent of arbitrary binary interface faults, logarithmic bulk deficit, and reduction to a fixed right tail. `N(t)=4 sqrt(t/3)+R(t)+O(log t)`, with R the remaining tail length.
- Checkpoints 35–36: local safe-expiry theorem and forced fusion cancellation. In the fixed tail, define E2(T) as bounded flip blocks with both distinct endpoints expiry-marked and Es(T) as bounded flip blocks with a marked endpoint and b(W)=|W| (rightmost magnitude <=6). The deferred-fusion ledger gives `N(t)=4 sqrt(t/3)+O(log t+E2(t)+Es(t))`. Proving `E2(T)+Es(T)=O(log T)` is the outstanding sufficient target. Synthetic counterexamples prevent simply excluding these events using clean feeding alone.
- Evidence: the earlier full-word accelerated replay to 51,447,727 (16,584 tokens) is retained, as is the conditional reduced map through level 400. Checkpoint 35's **reduced-tail** replay reaches exactly 10^25, conditional on checkpoint 34, with 6,322 internal expiries, zero unsafe expiries and zero positive bounded-interior charges; final tail length 334. Checkpoint 36's separate diagnostic reduced-tail replay reaches 10^12 with zero E2/Es events and 38 promised fusions paid. Neither is a literal full-word run at those horizons or an infinite-time proof.
- Last subjective progress estimate: 87% full proof, 94% rigorous establishment, 98% mechanistic understanding. These are historical assessments, not measured probabilities or independent audit results. All inherited proofs require independent scrutiny.

## Rule (unchanged)

R1 starts `(1,)`. Positive red and negative green. One-neighbor feeding; all requests simultaneous, reject every original candidate sharing a unit donor. Consume accepted requests, delete exhausted red, reproduce surviving original equal-red runs `(k,v)`, flip unfed greens without reproducing them, recursively fuse identical signed tokens into green of summed magnitude. `reference.py`, variant `one_neighbor`, authoritative. Do not conflate RG-F (two neighbors).

## Reading order and proof dependencies

1. Checkpoint 36: forced fusions, corrected charges, deferred-fusion potential, remaining endpoint events.
2. Checkpoints 35 and 34: safe expiry, event-driven simulation, protected-bulk and fixed-tail decomposition.
3. Checkpoints 32 and 31: compensated green ledger, sharp birth counts, red-block autonomy and finite certificate.
4. Checkpoints 29 and 26: terminal clock and clean feeding/no-trapped-G3.
5. Checkpoint 25 and earlier: local first-cut formation, deadline cone, original rule and data. Checkpoints 27–30 and 33 supply additional useful tools.

See `RG_CHECKPOINTS.md` at package root for all archive paths. Extract each ZIP into its own directory. Do not substitute RG-F's two-neighbor rule. The original guide through checkpoint 25 is preserved in `checkpoint_RG25/proof_guides/One_Sided_RG_START_HERE.md`.

## Next attack

Prove an all-time deadline/age invariant or an amortized logarithmic budget for E2 and Es in the fixed tail. Audit proof dependencies and synthetic obstructions before extending conclusions. Prefer exact arithmetic and the archived literal reference for checking new lemmas. Keep finite evidence separate from proof.
