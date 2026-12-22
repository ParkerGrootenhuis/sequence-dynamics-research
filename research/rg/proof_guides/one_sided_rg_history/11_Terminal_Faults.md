# One-sided RG: terminal unit faults and exact archived event histories

Continuation of One_Sided_RG_Deadline_Cone_Fault_Tolerance_Handoff. No additional trajectory levels; all 257 reduced-map transitions 3->4 through 259->260 replayed from existing inputs. The target N(t)=4 sqrt(t/3)+O(log t) remains open.

## 1. Terminal double trace

At absolute time t use positive magnitudes and denote a green by G. Let the terminal input be G_a G_b 1 2 G_c p, where p is the signed oscillator ±2. Assume a>=2, b>=3, c>=2, a!=b. For p=-2 require additionally b>=6 and c>=3. A left guard protected over the trace is understood; its bounding green feeds normally. For p=+2 the central trace is exactly:

    1: G_(a+1) G_(b+1) G_2 G_(c+2) G_2
    2: G_(a+2) (b+1) 2 (c+2) 2
    3: G_(a+4) 1 b 1 2 1 (c+2) 1 2
    4: G_(a+6) 1 b G_3 2 G_3 (c+2) G_3 2
    5: G_(a+8) 1 (b-1) G_10 1 c G_5 G_2

For p=-2 the trace is:

    1: G_(a+1) G_(b+1) G_2 G_(c+1) 2
    2: G_(a+2) (b+1) 2 G_(c+2) G_2
    3: G_(a+4) 1 b G_2 G_(c+3) 2
    4: G_(a+6) 1 (b-1) G_3 G_(c+4) G_2
    5: G_(a+8) 1 (b-2) G_4 (c+4) 2
    6: G_(a+10) 1 (b-3) G_6 1 (c+3) 1 2
    7: G_(a+12) 1 (b-4) G_8 1 (c+3) G_3 2

The inequalities ensure adjacent green magnitudes never accidentally agree, surviving adjacent reds in step 2 of D+ are distinct, and the final surviving reservoir magnitudes are >=2. In D+, step 5 consumes central red 2 and two units of c+2, and fuses two G5 into G10. The last G2 is the oscillator. In D-, the two final green magnitudes G3 and oscillator +2 have distinct signs. Each line follows by simultaneous feeding, unfed sign reversal, red run reproduction, and repeated fusion. The left bounding green consumes its guard at every step. These direct traces use weaker inequalities than the previous general sufficient tail theorem.

At the expiring left site J=a+b-t. At local return a singleton has charge J'=g-2(t+L)+D'+1. Hence:

    event       return L     g        renewed D'    J'-J
    DS              3        a+4       t+b+1           0
    DD              5        a+8       t+b+2           1
    terminal D+     5        a+8       t+b+2           1
    terminal D-     7        a+12      t+b+1           0

Thus terminal D+ is a unit fault; terminal D- is a zero fault. This is a theorem for the specified protected words, not a claim of terminal reachability forever.

## 2. Extended frontier theorem (same five-generation margin)

Retain every hypothesis of the previous robust left-interface lemma except that a frontier double may now meet a terminal oscillator singleton as well as an ordinary singleton or double. Require the stated terminal magnitude conditions for that branch and the other prior guard/no-relabeling assumptions. Set f=1 for DD or terminal D+, f=0 for DS or terminal D-. The same recurrences hold:

    J*(k+1)=J*(k)+f_k
    D*(k+1)=D*(k)+J*(k)+D_prev(k-1)+2+f_k.

For initial equality with the constant-charge cone at z, at k=z+h the charge and deadline errors are C=sum f_r and E=sum (k-r) f_r, respectively. Thus E<=h(h+1)/2 and the actual left deadline margin is at least 5. The actual own double has b-a>=6 and a>=2 by the prior cone proof, so b>=8 suffices for both terminal branches. The right magnitude conditions and permitted event types are still hypotheses.

For D+ the local map is complete before the predecessor is due. For D- there is an additional issue: the predecessor may be due at t+5 or t+6, while the full terminal renewal finishes at t+7. However at t+3 the first renewed gap is already (1,b) between the outgoing singleton G_(a+4) and G2. Both boundary greens feed from it in every subsequent local trace step. Its deadline is t+b+1 and its countdown matches DS. At the predecessor's due time A>=5 its remaining deadline margin is B_m(k+1)+E(k+1)>=3, so the predecessor DS consumes the singleton while preserving the renewed gap for all three steps. The right-hand subtrace is unchanged, since the cut remains (1,B), B>=2, and both endpoints keep feeding; it never sees the left magnitude. The predecessor left guard and other normal assumptions are unchanged. This supplies the same five-generation margin without requiring the entire terminal episode to finish before the upstream swap. Thus the previous chronological induction, intercept reconstruction and immunity to arbitrary binary faults extend to these four event types. It does not prove that all frontier events are in this class or that newly born sites become admissible.

## 3. Replay

replay_events.py instruments the inherited suffix map and compares every resulting signed word against the next saved entry. All 15,680 episodes begin with exactly one expiring reservoir, max duration 7; all inactive gaps have initial B >= L+14 (minimum B-L-2=12). Literal steps check shared-unit conflict, the sentinel guard is checked throughout, and DD and terminal double outputs are checked against the local identities. Counts DS=15009, DD=143, SD=79, SS=139, right=310 (S+=88, S-=111, D+=71, D-=40). All 257 green population ledgers H_next-H=1+positive_right-DD pass. The extra terminal unit fault does not change the existing green population ledger, because D+ has zero green-count change.

For all 7890 distinct archived fault-compatible intervals, count DD and D+ at the same site and entry interval: exactly 7765 contain zero, and 125 contain one (118 DD, 7 D+). For each nonzero interval verify the event time equals the initial recorded deadline, event charge equals the initial recorded charge, the final recorded deadline equals t+b+2, phase increment=1 and charge increment=1. All pass. The seven terminal matches are (site,entry)=(33,73),(47,102),(50,108),(55,116),(56,118),(64,132),(93,195). The initial attempted DD-only match missed these seven; terminal classification resolves them. The fault_compatible_intervals.csv is inherited unchanged. These selected intervals are not a census of all faults (214 DD or D+ events overall), nor an independent proof that labels remain coherent beyond the data.

## 4. Next obstruction

Use the four-branch frontier lemma as the induction target, not constant charge and not DS/DD alone. Prove that every future frontier event stays in these four branches, and that a new right-hand site becomes admissible before any SD/SS event can invalidate its predecessor. Prove all-time protected cuts, timer separation, right-clock conditions and global startup/injection/sweep composition. The observed minimum guard slack is not an invariant. The full asymptotic and unconditional growth constant 1 are not established.

## Reproduce

Python 3 standard library. Run `python replay_events.py` to regenerate physical_events.csv and matched_faults.csv; `python verify_terminal_fault.py` checks the two trace families and 1200 upstream repair comparisons including overlap at A=5,6. Inputs and inherited reference implementations included. No new full-word simulation or reduced level beyond 260.
