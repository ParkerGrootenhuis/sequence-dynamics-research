# One-sided RG: forward-only frontier admission certificates

Continuation of the terminal-fault handoff. No new trajectory levels or full-seed simulations. Target N(t)=4 sqrt(t/3)+O(log t) remains open. New results: an algebraic cone allowing variable predecessor charges, a local DS admission certificate, a sufficient newborn-singleton certificate, and a chronological (not retrospective-fitted) replay admission algorithm.

## 1. Variable-charge cone

Use D_m(k), J_m(k), f_m(k) in {0,1}, with the inherited four-branch recurrence

    J_m(k+1)=J_m(k)+f_m(k)
    D_m(k+1)=D_m(k)+J_m(k)+D_(m-1)(k-1)+2+f_m(k).

For m>=2 let A_m(k)=D_(m-1)(k)-D_m(k), B_m(k)=D_m(k)-D_(m-1)(k-1). Set delta(k)=J_m(k)-J_(m-1)(k) and eta(k)=J_m(k)-J_(m-1)(k-1). Direct subtraction gives

    A_m(k+1)-A_m(k)=A_(m-1)(k-1)-delta(k+1)
    B_m(k+1)-B_m(k)=B_(m-1)(k-1)+eta(k+1).

Suppose the predecessor margins both increase at least one per phase from z-1 onwards; both recurrences hold on their indicated domains. At seed z suppose A_m(z)>=5, B_m(z)>=3, A_(m-1)(z-1)-delta(z)>=2, B_(m-1)(z-1)+eta(z)>=2. Each of delta and eta changes by at most one per phase. For k=z+h, the first increment is >=A_(m-1)(z-1)+h-delta(z)-(h+1)>=1, and the second is >=B_(m-1)(z-1)+h+eta(z)-(h+1)>=1. Therefore A_m(z+h)>=5+h and B_m(z+h)>=3+h. This is an infinite algebraic induction for variable charges at every admitted position. It does not assert arbitrary neighboring fault flags are physically realizable. In a coherent physical prefix every nonfrontier parent must in fact perform DS when its admitted child is a singleton. The linear bound here is deliberately weaker than the earlier triangular constant-predecessor bound.

At an own expiry, if the left intercept comes from the preceding DS, a=B_m(k)-1 and b=J_m(k)+D_(m-1)(k-1)+1. The prospective B increment with f_m(k)=0 is at least one, by the same worst-case estimate. Thus b-a>=A_m(k)+1>=6, and b>=8. Own-double magnitude conditions are maintained. The right-hand trace and guard conditions remain separate physical assumptions.

## 2. Local DS admission theorem

Let a certified parent m-1 at time s perform the protected DS swap

    G_a G_b 1 2 G_c -> G_(a+4) 1 b G_2 G_(c+5)

in 3 steps. L and R are the red magnitudes in the exterior (1,L),(1,R) guards at time s. Parent phase p is the phase of the swap, child phase z=p+1. Assume the parent's coherent previous DS intercept and monotone margins, and the inherited local trace hypotheses. The child charge and deadlines are

    D_m(z)=s+R-2; J_m(z)=c-2s+D_m(z)+1
    D_(m-1)(p)=s; D_(m-1)(z)=s+b+1
    J_(m-1)(p)=J_(m-1)(z)=a+b-s.

Hence set

    B=R-2; A=b+1-B; delta=c+B+1-a-b
    X=L-2-delta; Y=a+1+delta.

Here delta(z)=eta(z)=delta because the parent event has zero fault. The parent's own margins at p are L-2 and a+1, the latter using its established left intercept. The four seed inequalities are exactly

    A>=5, B>=3, X>=2, Y>=2.

Equivalently A>=5, B>=3 and A-1<=c<=A+a+L-6. These are observable integer tests on the local input before its DS swap. The child double is born with the correct intercept. In particular no future predecessor history or final site charge is needed to select the seed.

Physical interpretation, conditional on globally protected local compositions: starting from the DS return, the child remains double until its own deadline; a right-hand event using its following gap as a protected exterior guard does not change the child's colony, intercept or deadline. A predecessor event is later by A>=5. At its expiry the child therefore uses one of the four allowed double events, provided the right partner satisfies the corresponding trace conditions. It becomes a singleton, with the renewed gap surviving the predecessor's DS by the next B>=3. The five-generation overlap with terminal D- is covered by the prior handoff. Induction yields alternating child/parent own events, with the parent performing DS and no SD/SS at the child. This is conditional on exterior guard preservation, no unclassified event reaching the site, and the right partner magnitude requirements. It is not a global event separation proof.

## 3. Direct newborn-singleton admission

At time t a certified parent at phase p executes DD or terminal D+/D-. The new singleton immediately to its right at the local return has the following following-deadline d and charge j:

    type    f    d            j
    DD      1    t+c          c-t+1
    D+      1    t+c+3        c-t+4
    D-      0    t+c+8        c-t+3

Here c is the original right partner's first green magnitude. These follow by substituting the earlier exact traces (middle G10, G10, G8) into J=sum g-2*time+D+1. The parent is now a singleton, deadline u=t+b+1+f and charge q=a+b-t+f. Its next left-neighbor event is w=t+L-2. By its existing cone u-w>=3. The child is born at phase z=p+2. Put delta0=j-q and define

    A_lower=u+q+w+2-d
    B=d-u
    X_lower=L-1-delta0
    Y=u-w+delta0.

If these four values meet thresholds (5,3,2,2), the child is certified already as a singleton. Indeed its parent phase p+1 has B_parent=u-w and A_parent>=L-1 by monotonicity. The next parent deadline is at least u+q+w+2 (binary correction nonnegative). The child delta(z)<=delta0 and eta(z)=delta0. Thus the four variable-charge cone inequalities hold. B>=3 ensures the child's deadline is after the parent's next own event, and under protected compositions it remains singleton until that event. The parent is then double and DS creates the child's correct double intercept. In that realized DS, the four local inequalities hold as well. The parent's own b>=8 ensures the DD/terminal return has finished by u; the D- overlap with the earlier left-neighbor repair is handled by the existing lemma. No claim that every DD or terminal birth satisfies this test.

## 4. Forward-only archived admission results

verify_admission.py consumes physical_events.csv from the exact prior replay. It begins with the inherited conditional site-1 interface and processes the event list in chronological order. It only tests a child if its parent has already been certified, and never revokes a seed or selects one using future agreement. Independent second passes check subsequent actual states.

DS-only: 14957/15009 local DS inputs pass (including tests without certified parents). Failure counts A=13, B=0, X=23, Y=23, with overlap. Starting at site 1, 119 new sites 2..120 are certified; 93 on the first eligible DS, 26 after 34 total failed attempts (at most 2 failed attempts at a site, max entry delay 6). Minimum admitted seed A,B,X,Y: 2040,222,840,1223. All 14328 subsequent own events at these new sites match exact predicted deadline, charge and intercept; all 14298 subsequent parent events match exact alternation, renewed deadline and singleton charge. 125 own events are unit faults. The minimum observed A,B,dA,dB across actual checks are 2040,222,840,1224. The base site 1 has 257 additional events; it is not independently proved by this scan.

Direct birth diagnostics (not conditioned on parent certification): DD passes 53/143; terminal D+ passes 0/71; terminal D- passes 0/40. The necessary lower margin B>=3 alone passes 57,16,8 respectively. Thus universal immediate birth admission is false for these sufficient tests; in particular terminal births need recovery rather than an unconditional newborn test. The combined forward-only recognizer admits the same 119 sites, 67 via DS and 52 immediately via DD birth. All 52 subsequently reach their predicted first parent DS, with correct child charge/deadline and passing DS inequalities. Then the same 14328 own and 14298 later parent events pass. The last site 120 is admitted at entry 258 rather than 259, and has one checked own event but no later parent event in the archive. Sites 121..123 are not certified by this finite scan.

## 5. Remaining obstruction

Sufficient conditions for safe admission are now local and forward-computable. The remaining liveness problem is to prove every already certified frontier eventually encounters a DS satisfying the magnitude window or a direct newborn singleton satisfying the four lower-bound tests. The 34 observed failed DS attempts show that not every DS suffices; the zero terminal newborn successes show that a universal birth claim would be unsupported. A finite bound of two failures is observational, not an invariant. The next useful step is to derive a drift or finite-return map for the defects A-5, c-(A-1), A+a+L-6-c during the intervening SD/SS/DD/terminal events of the unadmitted suffix. It is also necessary to prove all-time guard/timer separation, right-clock closure, and global startup/injection/sweep compatibility. The conditional asymptotic and unconditional growth constant remain unproved.

Reproduce with Python 3: `python verify_admission.py` in this directory. It writes the five CSV files and prints the verification counts. The inherited terminal continuation ZIP is included unchanged, supplying the replay implementation and its inputs. The physical event census is copied alongside the new code for direct reproducibility.
