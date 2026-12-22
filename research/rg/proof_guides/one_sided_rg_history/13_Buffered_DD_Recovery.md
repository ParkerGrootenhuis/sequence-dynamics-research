# One-sided RG: buffered admission and DD recovery drift

Continuation of One_Sided_RG_Frontier_Admission_Continuation. Target N(t)=4 sqrt(t/3)+O(log t) remains open. No new trajectory levels: this is an exact reanalysis of the 15,680-event archived replay, together with local symbolic identities. All physical results inherit protected composition, magnitude, labeling and guard hypotheses.

## 1. One-phase buffered admission

Use the previous DS seed A=b+1-B, B=R-2, delta=c+B+1-a-b, X=L-2-delta, Y=a+1+delta. Parent event at s, next event u=s+b+1, child expiry s+B. Parent current charge q=a+b-s. Its next left-neighbor event w=s+L-2. The child's first double has magnitudes B-1 and c+B+2 at its expiry. Thus a_child>=2, b_child-a_child=c+3>=5, b_child>=7. If the protected four-branch event is legal, its renewed deadline is s+c+2B+3+f for f=0/1. The renewed deadline exceeds u by B1=B+Y+f, which ensures the parent's upcoming DS sees a singleton with its following guard protected. The parent's next event at u therefore has zero fault, second magnitude b'=q+w+1, and renewed deadline u+b'+1. Its difference from the child's renewed deadline is A1=A+X-f. Both are valid independently of the child's fault if A+X-1>=5, B+Y>=3. The parent's first left margin A>=5 protects the child's original renewal, including the D- overlap lemma. The child charge becomes J+f, and its next double has the right intercept from the parent DS. Let P_A,P_B be the parent's next margins. At the child's next phase the two old cone slopes satisfy X1>=P_A-delta-1, Y1>=P_B+delta. Thus sufficient conditions are A>=5,B>=3,A+X-1>=5,B+Y>=3,P_A-delta-1>=2,P_B+delta>=2. Apply the previous variable-charge cone from phase z+1. Unlike the old certificate this permits temporary negative increments. No circular use of the next parent DS: B1 guarantees its singleton and surviving gap before computing A1, and A1>=5 then ensures the next child phase is safe. Exterior partner/guard assumptions remain separate.

### Past-only calculation of P_A,P_B

For parent site n, let the previous event of site n-1 be v=s-a-1. Since that site has DS charge j, its next expiry is w=v+b_left+1=s+L-2. Let h denote the site n-2 event between v and w. It is either the last already observed event there or its next predicted DS deadline from the last event. Its deadline is known from the prior charge-conserving upstream schedule. Site n-1 at w has second magnitude j+h+1, and swaps with the parent singleton. Its next deadline is W=w+j+h+2. Consequently P_A=W-u, P_B=u-w. The scan only tries this when those preceding event records are present and of type DS. It uses no future events. The new buffered site is prevented from seeding another child until its second own event (when its monotone cone is in force).

Replay: 119 sites 2..120, 104 ordinary DS and 15 buffered DS, 19 failed attempts (old DS-only scan: 34). Independently checked 14,343 own and 14,313 parent events, 133 unit faults, no contradictions. The remaining failures are at 13 distinct sites. One of them (site 89 at entry 190) has safe first-step margins but not the sufficient second-phase cone test. No attempt is made to combine the buffered scan with direct newborn admission; direct newborn certificates are used below to diagnose recovery endpoints.

## 2. Exact DD recovery deficit

At an admitted parent DD event at t, write its magnitudes a,b, the right double's first magnitude c, and the left reservoir L. The new child singleton G10 at t+5 has deadline v=t+c. The renewed parent expiry u=t+b+2. Define early-expiry deficit d=u-v=b+2-c, positive if the newborn expires first. The parent next own magnitudes, provided its preceding DS is coherent, are

    a'=b-L+3, b'=a+b+L,

since its next predecessor expiry is w=t+L-2 and its charge increases by one. If a prior parent DS at s gave the child double and the child has not changed before the next parent event u=s+b+1, and d_child-u=-A is enough to protect a DD, the right first magnitude at u is b. The first DD's initial deficit is therefore a+L+1, where a,L are from the prior DS. This is a conditional reset formula, not a claim that every failed admission triggers DD.

### Common SS/SD left intercept

For protected SS with g,h>=2 and g!=h, exact central trace:

    G_g 1 2 G_h
    G_(g+2) G_2 G_(h+2)
    G_(g+3) 2 G_(h+3)
    G_(g+5) G_(h+5).

For protected SD with g>=2,h>=4,i>=2,h!=i, exact central trace:

    G_g 1 2 G_h G_i
    G_(g+2) G_2 G_(h+1) G_(i+1)
    G_(g+3) 2 (h+1) G_(i+2)
    G_(g+5) G_3 h G_(i+4)
    G_(g+6) G_4 1 (h-2) G_(i+6).

At each step both exterior bounding greens consume their respective guards; assume at least the trace duration of protection and no other event interfering with central word. SS creates a double with first magnitude g+5 after 3 steps; SD creates a double with first magnitude g+6 after 4 steps. Both leave first-magnitude minus absolute time equal to g-v+2 if the event begins at v.

Suppose the DD-born singleton expires first and undergoes exactly one of these protected events before the next parent expiry, and the resulting child double is unchanged except ordinary growth until that parent expiry. At v=t+c the singleton magnitude is exactly 2c. Therefore the right first magnitude at u=t+b+2 is

    c'=2c+(u-v)+2=b+c+4.

If the next parent event is again legal DD, its new deficit d'=b'+2-c' obeys

    d-d'=b-a-L+4=(a'-a)+1
         = (B_parent(next)-B_parent(now))+1 >=2.

Telescoping across r such cycles gives d_r=d_0-[B_parent(r)-B_parent(0)]-r <=d_0-2r. Thus under the single-renewal grammar and safe separation hypothesis, a positive-deficit DD chain cannot continue indefinitely. This is not a universal constant bound of 3 DD events.

### Crossing automatically meets direct newborn admission

For DD, the previous direct newborn certificate reduces exactly to

    B=-d,
    X_lower=a+L+d-3,
    Y=b-a-L+6-d,
    A_lower=a+b+L+1+d.

For any actual legal reset transition, L'>=L+1 by the parent's expanding A margin. Substituting the reset gives

    a'+L'+d' = a+L+d+(L'-L-1) >= a+L+d.

Thus a+L+d stays >=5 from a positive-deficit start. At the first negative deficit d<=-3, B>=3, X_lower>=2, A_lower>=b+6, and Y=Delta B_parent+3-d>=2 (here parent event is DD and Delta B_parent>=1). All four newborn inequalities follow automatically. If the single-renewal grammar persists and small near-collision deficits are excluded by a guard theorem, the DD recovery chain necessarily terminates in an admissible singleton. The proof is conditional: proving single renewal, absence of interfering right events and exclusion of small deficits is the outstanding liveness/closure step.

## 3. Exact archived DD-chain checks

Of 19 remaining failures (13 sites), 17 failed attempts at 11 sites lead to a three-DD recovery chain before the next successful DS. The sites are 8,11,14,22,26,43,69,87,99,109,117. Every chain begins with a failed negative-A DS seed, follows the initial deficit formula, has two positive-deficit recovery transitions and exits with negative deficit <=-3 and a passing direct newborn certificate. All 22 transitions match c'=b+c+4 and d-d'=Delta B_parent+1, including 10 SS and 12 SD events. Every third DD satisfies the direct newborn inequalities; it is not necessary to wait for the next DS to admit its child. The two other sites are 59 (additional child events including SS after DD), and 89 (first-step timing safe but later cone test fails). The exact one-renewal DD theorem does not resolve these two paths. 4,000 literal SS/SD tests pass with large random distinct magnitudes. These tests supplement the explicit traces, not a proof of the physical hypotheses forever.

## 4. Remaining obligations

The admission safety test now tolerates an initial nonmonotone phase; a broad DD recovery class has a strictly decreasing integer potential and a proved admission condition at its exit. No theorem yet shows that every unadmitted suffix follows that class, or excludes near-collision deficits, multiple local renewals, or terminal-birth failure. Global guard separation, injection and right-clock closure, and quantitative population bounds remain open. No new reduced-map levels or full-seed simulation were produced. No unconditional growth constant or asymptotic formula is claimed.

Reproduction: Python 3 standard library. Run verify_buffered.py then verify_dd_recovery.py in this directory. Both use physical_events.csv and inherited direct_birth_diagnostics.csv. The previous frontier-admission archive is included unchanged with underlying replay and prior proof history.
