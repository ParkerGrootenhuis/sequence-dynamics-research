# One-sided RG: age invariants and the last alternating reset pattern

Continuation of `One_Sided_RG_Bounded_Mixed_Cycles.zip`. The target
`N(t)=4 sqrt(t/3)+O(log t)` is **open**. All physical theorems below retain the
inherited protected/separated event grammar, coherent labels, frontier schedule,
and fixed-site Fibonacci asymptotics. In particular, a near-collision or broken
cut is not ruled out. The new liveness results are at a *fixed* admitted parent
in a hypothetical infinite nonadmitting tail, not uniform in spatial position.

This continuation also extends the exact **guarded reduced map**, not the full
R1 trajectory, from entry 260 through entry 400. All 140 new transitions pass
existing guard, local return, interface and perturbation checks. The original
archives and outputs are not overwritten.

## 1. Renewal premium and age bounds

For a completed singleton-to-double-to-singleton renewal beginning at s and
expiring as a double at s+w, the second green at double expiry equals

    SD or S+: b=w;
    SS with right singleton magnitude h: b=h+w+2.

This is immediate from the exact local outputs: SD/S+ produce G4 at s+4;
SS produces right green G_(h+5) at s+3; both subsequently gain one per step.
The charge gain is b+1+f (f=0 or 1) and waiting reserve is w. For S- the
gain is h+5 and waiting reserve is 3. Thus each completed renewal contributes
respectively 1+f, h+3+f, or h+2 to the premium Sigma-W. In particular

    Sigma >= W >= 0.

The old ledger J=j+Sigma, D=v+Sigma+W now implies monotonicity of 2J-D
(nondecreasing) and J-D (nonincreasing) at singleton returns.

**D-anchored age lemma.** Suppose a protected double event at time r creates
or converts its immediate right interior colony, which subsequently has no
further event on its left. Its current own-event history can contain arbitrary
protected completed renewals. Whenever it is singleton,

    2J-D >= -3r,    J-D <= -2r+1.                 (1)

Whenever it is double at time x, its first magnitude satisfies

    x-r-1 <= h <= 2(x-r)+2.                     (2)

In singleton mode g=J+2x-D-1<=2(x-r).

Proof: For DD, D+, D- births use j=c-r+alpha, v=r+c+beta,
(alpha,beta)=(1,0),(4,3),(3,8). Then 2j-v=c-3r+2alpha-beta>=-3r by the
trace's magnitude hypotheses, and j-v=-2r+alpha-beta<=-2r+1. For DS, the
right double has inherited charge J0=c+D0-2r+1 and first intercept -r-1.
Its first own D expiry at D0 gives charge J'=J0+f and deadline
D'=D0+J0+r+2+f. Hence 2J'-D'=c-3r-1+f>=-3r and
J'-D'=-D0-r-2<=-2r+1. Monotonicity from the premium proves (1) thereafter.
Before that first expiry of a DS-created double h=x-r-1. Any other double
formed by its own S event at w has h=J_old+x+1, where D_old=w;
(1) yields -r<=J_old<=(w-2r+1), giving (2).

We also use a **regular-anchor lower bound** when the group at time s is
any protected regular singleton or double, not necessarily D-born:
2J-D>=-3s in singleton mode and h>=x-s+1 in double mode at subsequent x.
For an initial singleton with magnitude g and deadline D, the former
follows from 2J-D=2g+D-4s+2. An initial double with magnitudes a,b has
h=a+x-s until its first D expiry D0, after which
2J'-D'=2a+b-3s-1+f>=-3s. The renewal argument then proves the bounds.
No upper charge bound is asserted for this arbitrary regular anchor.

**Consequence for an inserted singleton R.** At its first own event x,
suppose its right partner N has a D anchor at r. N remains interior (has
following gap), so the two possible cases are SD or SS, not terminal S+/-.
If N is D, R's next double expiry is x+h>=2x-r-1. If it completes a double
event, R's new singleton deadline is x+2h+1+f>=3x-2r-1.
If N is S with deadline Q>x, the SS makes R double with deadline Q;
at Q its second magnitude K=J_N+x+1 satisfies

    K >= (Q-3r)/2+x+1 >= 1.5(x-r)+1,
    K <= Q+x-2r+2.

The new singleton deadline after expiry Q is at least
2.5x-1.5r+2; its gain is K+1+f. Further own renewal deadlines increase.
For a regular anchor s, the same lower bounds hold with r replaced by s
(and the weaker lower D bound above is sufficient).

## 2. Notation and uniform bound on late reset lifetimes

Assume an infinite unsuccessful protected recovery at a fixed admitted
parent. Use the previous four-word theorem; its late words are DD^r DS^s
with r,s in {1,2}, starting with the missed DD immediately after a missed
DS seed and ending just before the next missed DD. At the missed DS seed
write t,a,b,c,L,B as in the prior handoff, B>b+1. Let phi=(1+sqrt(5))/2.
All limiting statements are along such late seeds and bounded phase shifts:

    a/b -> 1/phi; b_next/b -> phi; L/b -> 0;
    1/phi-o(1) <= c/b <= 2/phi+o(1).

Set beta=B/b, gamma=c/b. Let r denote the child's last own D event before
this DS seed (not the word length). This is indeed D: at the preceding
short-window DD escape the child has SS then D; if there was a second DS,
its one intervening child event is D by positive Y. The next interior group
was converted/born at that event and remains without another left event
until the first inserted right group's own expiry. This remains true after
the parent DS and DD1 (DD1 inserts a group in front of it). Define g=t-r>=0.
Thus its age is anchored by r, not merely by DD1.

At first parent DD t1=t+b+1, the input right double is b,c+b+3, its
right guard B-b+1. Its newborn child expires at v1=t+2b+1; the parent
next at t2=t+a+2b+L+2; d1=a+L+1. The new right group R initially has
r0=t+B, j0=c+B-t-b. At v1 its first magnitude (D) or SS-inherited second
at the child's future expiry (S) is

    K1=c+B+b+2+Sigma_R.

If child first event is SS with inherited R deadline V1>t2, the parent
continues DD2. Its right second magnitude h2 equals

    h2=K1+t2-V1=c+a+3b+L+4-W_R.                (3)

Here Sigma_R=V1-r0-W_R. If the first child event is SD, h2=d1 and its
inherited double deadline is V1=v1+K1. In both cases h2+R2=K1+2, where
R2 is the right guard at DD2. The new R2 group has deadline V1 and
charge K1-t2-1. DD2 child's expiry v2=t2+c2 and parent expiry t3=t2+b2+2
both have (time-t)/b -> 2phi^2; c2/b -> phi^2, d2=o(b).
If DD2 exits via SS and D, its exit lifetime is exactly

    B_exit=w2+K1+c2+Sigma_R2+1+f-d2,             (4)

where w2 is the inherited deadline minus v2. Under the separated escape
hypotheses 0<w2<d2=o(b). Formula (4) follows from the prior short-window
ledger applied to DD2.

The previous bounds on the next missed lifetime from a DS bridge, DD1 exit,
and SD-based DD2 exit are respectively 3-phi, 3/phi, 3-phi in units of
next parent b (limsup). The previously uncovered SS-based DD2 exit is now
bounded using (3) and B_exit<=h2+c2+b2+2:

    limsup B_exit/b_next <= (3+3/phi+2phi^2)/phi^3 = 4-phi.

Consequently for every sufficiently late missed seed

    1 < beta <= 4-phi+o(1) < phi^2.             (5)

Here and below beta>1 is exact from the missed-reset definition.

## 3. The first-DD escape cannot persist for two DS events

Call a DD escape quiet if its inserted right group has not yet reached its
initial own deadline at the newborn's first expiry; call it active if that
group has already expired and must be singleton again inside the escape
window. Collisions are excluded by the standing assumptions.

For DD1, if r0>v1, (5) implies r0<t2 for late seeds. R is quiet singleton,
so the child executes SS, then D at r0<t2, and the next parent is DS.
Its next seed has

    B_exit=c+2B-b-a-L+1+f.

Thus liminf B_exit/b_next>=3/phi^2>1, and the next DS misses immediately.

If r0<v1, R's first event at r0 meets the group anchored at r. If D, its
SD-created double cannot expire before v1: 2r0-r-1>v1 because B>b+1.
If S, R does SS; to be singleton at v1 it must have completed its D
expiry Q in (r0,v1), with second magnitude K0>=1.5(B+g)+1. Its renewed
singleton deadline V1>=2.5r0-1.5r+2>v1, so no second R cycle before v1.
Thus active DD1 escape requires exactly SS then D in R and V1<t2. In
particular

    2.5B+1.5g <= a+2b+L+O(1),
    beta <= 2phi^2/5+o(1) = 1.047213595...+o(1).       (6)

Its waiting w1=V1-v1>=2.5B+1.5g-2b+O(1), and Sigma_R=K0+1+f0.
The exact short-window exit formula
B_exit=w1+K1+1+f-d1 gives liminf B_exit/b_next>=4/phi^2>1.
Thus active DD1 escape also misses again immediately. In all cases

    3/phi^2-o(1) <= B_exit/b_next <= 3/phi+o(1)<2.     (7)

A DD1 exit can therefore never be followed by a second DS in its word.

## 4. The two possible DD2 escape mechanisms

If DD1 continues to DD2, r0<v1 (otherwise section 3 gives the quiet DD1
exit). The first R history is either unfinished SS or SD at v1, or one
completed SS then D. These are exactly the cases proved in section 3.

### 4a. First child SD (R is double at v1)

Then Sigma_R=0; K1=c+B+b+2; the right group at DD2 has initial deadline

    x=V1=v1+K1=t+3b+c+B+3.

The next group on its right at v1+4 is a protected interior singleton from
SD, hence has the regular anchor s=v1+4. It has no left event until x.
If x<v2, this new inserted R2 cannot regain S in the short escape window:
for a D partner its next D expiry >=2x-s-1>v2; for an S partner its
completed singleton deadline >=2.5x-1.5s+2>t3. These are strict late
inequalities because (x-t)/b>=4+1/phi-o(1), (s-t)/b->2 and
(v2-t)/b,(t3-t)/b->2phi^2. If no completion occurs it is D, not S.
Therefore the DD2 escape must be quiet, x in (v2,t3). Necessarily

    gamma+beta -> 2phi^2-3 = sqrt(5).

By (4) with Sigma_R2=0 and K1/b->2phi, its next seed satisfies

    B_exit/b_next -> (2phi+phi^2)/phi^3 = 3-phi>1.

Again the next DS misses immediately.

### 4b. First child SS (R is singleton at v1)

The first R event history is one SS at r0, D at Q in (r0,v1), with
second magnitude K0>=1.5(B+g)+1 and new deadline x=V1=Q+K0+1+f0>t2.
At DD2, the new right group's next neighbor was created/converted by that
D event at Q; the child SS at v1 consumed R but did not alter that next
group. Thus the latter has the D anchor Q at the first R2 event x.

If x<v2 (active escape), a D partner gives next completed singleton
deadline >=3x-2Q-1>=Q+3K0+O(1)>=t+5.5b+o(b)>t3, so cannot work.
An S partner gives SS, then D at Q2>x, with second K2>=1.5(x-Q)+1
>=1.5K0+O(1). The renewed deadline V2>=Q+2.5K0+O(1)>=t+4.75b+o(b).
If V2<=v2 and another S event occurs, its next partner is now anchored at
Q2, and V2-Q2=K2+1+f2>=2.25b+o(b). A further SD cannot complete
before v2 (next D expiry >=V2+K2+O(1)), and further SS gives singleton
deadline >=V2+1.5K2+O(1)>t3. Terminal S events are excluded at these
first events by the interior D-born neighbor. Consequently an active
DD2 escape requires exactly one R2 SS then D, with V2 in (v2,t3), and

    4.75B+3.75g <= (2phi^2+o(1)) b,
    beta <= 8phi^2/19+o(1) = 1.102330101...+o(1).      (8)

In (4), K1=c+B+b+2+K0+1+f0, Sigma_R2=K2+1+f2. Hence

    liminf B_exit/b_next >= (2phi+23/4)/phi^3 > 2.

(The sum of lower contributions is 1/phi+1+1+1.5+phi^2+2.25.)

If x>v2 and escape occurs, x<t3 and R2 is quiet. Then K0/b>=2phi-o(1)
from x=Q+K0+1+f0, Q<v1. Equation (4) gives

    B_exit/b_next >= (gamma+beta+1+2phi+phi^2)/phi^3-o(1)
                  >=2-o(1).                         (9)

In either case B_exit exceeds the next parent period by a fixed relative
margin, so the next DS misses immediately. This completes the exclusion of
s=2 for every late recurrent word, without assuming immediate misses at the
start of the argument.

## 5. Only an alternating pair of quiet words remains

Since every late word now ends in exactly one DS, the next missed seed
comes directly from a DD escape. The prior c_exit=2b_DD+4-w identity
improves the uniform lower bound gamma>=1-o(1). At a DD2 exit,
gamma_next->2/phi and the age gap t_next-r_child=o(b_next).

From all exit cases above, every sufficiently late recurrent seed has
beta>=3/phi^2-o(1)=1.145898...-o(1). Both active escape thresholds (6),(8)
are strictly below this bound. Thus **all late escapes are quiet**. In
particular (9) improves to beta_next>=2+(2-phi)/phi^3-o(1)>2 for SS-based
DD2. By (5), the next word is then necessarily quiet DD1. A quiet DD1 exit
has beta_next<2 by (7), hence cannot be followed by quiet DD1.

To exclude the remaining SD-based quiet DD2 word, use its necessary
resonance gamma+beta->sqrt(5). After an SD-based DD2 exit, the new
sum tends to 2/phi+3-phi=phi^2. After SS-based DD2 the new beta>2 and
gamma->2/phi, giving a sum strictly larger than sqrt(5). Any quiet DD1
must itself follow SS-based DD2 (only that exit makes beta>2), and thus
starts with gamma->2/phi. Its exact exit formulas yield

    (gamma+beta)_next=(phi+2+gamma+beta)/phi^2+o(1)
                       >=(3phi+2)/phi^2+o(1)=phi^2+o(1).

Every predecessor type therefore prevents the resonance, since
phi^2>sqrt(5). There can be no sufficiently late SD-based DD2 escape.

**Conditional periodic-word theorem.** The only possible sufficiently
late infinite nonadmitting history at a fixed admitted parent, retaining
all inherited separation/grammar hypotheses, alternates:

  A: quiet DD1 escape, word DD DS;
  C: SS-based DD2 escape, quiet at DD2, word DD DD DS.

It repeats the five parent events DD DD DS DD DS (up to cyclic shift).
Here "quiet" applies only to the inserted right group at the actual escape;
C still requires the active first right SS->D renewal. No conclusion that
the alternating pattern is physically realizable or impossible is claimed.

## 6. Narrower return-map constraint and exclusion of DD at A's child expiry

Index successive A seeds by n. At such a seed beta_n>2, gamma_n->2/phi,
and the preceding child D anchor differs from t by o(b). The next C seed
has t'=t+phi^2 b+o(b), b'=phi^2 b+o(b). Write g_C=(t'-r)/b', with
r=t+B the quiet A child D expiry. The A exact exit equations imply

    gamma_C+beta_C=(3phi+beta_n)/phi^2+o(1),
    beta_C+2g_C=3/phi+o(1).

At C's first right SS event r0'=t'+B', let Q=t'+x_n b' be the right
singleton's deadline inherited by SS. It lies before the first newborn
expiry, so x_n<=2+o(1). Quiet DD2 requires V1=Q+K0+1+f0 with
(V1-t')/b'->2phi^2. The *upper* age bound K0<=Q+r0'-2r+2 gives

    x_n >= x_* -o(1),  x_*=phi^2-3/(2phi)=1.6909830056....

Equation (4) at C's quiet DD2 exit gives the return equation

    beta_(n+1) = [(3phi+beta_n)/phi^2+1+3phi^2-x_n]/phi^3 + o(1).

Its beta coefficient phi^(-5)<1. The bounded sequence from (5) thus obeys

    beta_min <= liminf beta_n <= limsup beta_n <= beta_max,
    beta_min=(3/phi+3phi^2-1)/(phi^3-phi^(-2))
             =2.2594638151...,
    beta_max=(3/phi+1+3phi^2-x_*)/(phi^3-phi^(-2))
             =2.3396425434....                       (10)

Proof: take liminf/limsup in the affine recurrence using x bounds and
solve the two linear inequalities. Exact constant inequalities used below:

    beta_min > sqrt(5),
    (7/2)beta_min > 3phi^2,
    3beta_max < phi^2(1+x_*),
    4beta_min > 3phi^2.

Suppose at quiet A's child D expiry r=t+B the child meets a double N,
so executes DD. N was anchored by the preceding C child D event at
t+o(b), hence its first green lies between beta_n b+o(b) and 2beta_n b+o(b)
by (2). The new immediate right singleton N0 has deadline q0=r+c_N,
so (q0-t)/b lies in [2beta_n-o(1),3beta_n+o(1)]. N0 must be singleton
at the following C's first R expiry r0', with deadline Q in (r0',v1'),
where

    (r0'-t)/b = sqrt(5)+2beta_n+o(1),
    (Q-t)/b >= phi^2(1+x_*)-o(1),
    (v1'-t)/b = 3phi^2+o(1).

If N0 is quiet until r0', Q=q0<=t+(3beta_max+o(1))b, contradiction.
If N0 has expired, its own right partner was created in the same DD at r
and has a regular anchor s=r+5. It remains interior. If that partner is
D at q0, N0's first double expiry >=2q0-s+O(1)>=t+(3beta_n-o(1))b>r0'
by beta_min>sqrt(5). If S, the first renewed singleton deadline is
>=2.5q0-1.5s+O(1)>=t+((7/2)beta_n-o(1))b>v1', so N0 cannot provide Q
in the needed window. This exhausts the active possibilities (further
renewals only increase deadlines). Thus the child D event at quiet A
cannot be DD. Nor can it be terminal, because N is the interior group
formed/converted at the preceding C child D and has retained its own gap.
**It must be DS.**

At that DS at r, denote the original right singleton charge and deadline
by J,P, respectively. It becomes double, then must expire at P before
r0' to be singleton there. Its first renewed singleton deadline is
Q1=P+J+r+2+f_N. By the age lower bound relative to the preceding C anchor,
Q1-t >=1.5(P-t)+(r-t)+o(b), and P>r. If Q1<r0' and another S renewal
occurs, the next neighbor was D-anchored at P. With D partner its next
D expiry >=2Q1-P-1>=t+4beta_n b+o(b)>v1'; with S partner its renewed
singleton deadline >=2.5Q1-1.5P+2>=t+4.75beta_n b+o(b)>v1'. Hence no
additional renewal can yield the required Q in the window. Exactly one
own D expiry at P intervenes, Q=Q1. The SS-inherited second magnitude
at the later R D event Q is K0=J+f_N+r0'+1, so the quiet DD2 timer must obey

    V1=P+2J+r+r0'+4+2f_N+f_R.

Since (V1-t)/b->phi^2+2phi^4, this gives the precise remaining resonance

    [(P-t)+2(J+t)]/b = 5phi+6-3beta_n+o(1).       (11)

The residual candidate uses an anchored right singleton at every quiet A
child DS, followed by exactly one own D event of that neighbor, with
(11) governing the next C escape. No proof excluding these simultaneous
constraints on the right suffix is presently available. In particular a
bounded scalar return map does not itself contradict (10) or (11).

## 7. New finite verification and scope

`extend_reset_replay.py` continues the exact inherited guarded suffix map
from U_260 to U_400, checking every local episode and both entry deviations
(delta=-(2j+1), epsilon=2j+3). 140 new transitions; 20,652 new physical
events (DS 20,273; DD 78; SD 71; SS 63; terminal 167); max episode duration
7; no guard or interface failure. The combined census has 36,332 events.
The suffix length at U_400 is 724 tokens. These are scheduled reduced-map
entries, not independently simulated full-seed generations.

The unchanged past-only multi-buffer recognizer on the combined census
certifies sites 2..191 (190 new-site certificates, 171 horizon zero, 18
horizon one, one horizon two); 34,266 own-event checks and 34,215 parent
checks, 209 faults, no contradictions. There are 25 failed DS attempts
(total, vs 18 before); site 141 has three, showing the earlier empirical
"at most two attempts" observation did not persist. The new missed reset
is at parent 140; all twelve recorded missed-reset chains still continue
DD1, DD2, DD3 and satisfy the separated DD3 birth condition. None of the
12 parents experiences a repeated missed reset in the combined census.
The extended verification checks 34,472 joint-charge bridges, 222 birth
bridges, 96 right-neighbor bridges, and all inherited literal/ledger
checks. There are six recorded short-window DS exits, but none is a
recurrent late alternating word, so the new infinite-word and return-map
results are symbolic implications, not fitted trajectories.

`extended/verify_age_reduction.py` checks the premium per completed cycle
and total in all 318 birth/right-neighbor bridges. It independently checks
24 anchored right-neighbor states and all 12 exact second-green inheritance
identities (7 SS, 5 SD). `verify_age_constants.py` verifies strict limiting
constant comparisons with exact arithmetic in Q(sqrt(5)). The earlier
replay's hard-coded print label for the second-green floor was corrected
in the extended copy; the actual loop checks all 12. The first attempt
to run the extended scripts used an incorrect relative PYTHONPATH; rerun
with the absolute working-directory path, all checks pass. Original
archive retained unchanged.

Remaining: exclude the alternating residual cycle and resonance (11),
prove near-collision/exceptional-event and global guard closure, complete
startup/injection/sweep gluing, and establish uniform-in-site counting
bounds. No unconditional frontier advancement, growth constant, or
asymptotic formula is claimed.
