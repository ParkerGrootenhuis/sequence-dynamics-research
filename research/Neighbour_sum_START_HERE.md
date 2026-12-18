# Neighbour-sum look-and-say: exact exponential growth theorem

## Definition and result

Seed S_0=(1). Simultaneously replace each maximal run v^k by (k+w,v), where w is the value of the next run, or 0 at the right end. No other rule. N_t denotes length; r_t denotes maximal run count.

**Theorem:** lim N_t^(1/t)=2. In fact N_t=2^(t-O(sqrt(t))) in the sense that 0 <= t-log_2(N_t) <= O(sqrt(t)). The minimal polynomial over Q of the exponential growth constant is x-2. This is NOT a statement that N_(t+1)=2N_t eventually, nor that N_t/2^t has a positive limit. Pointwise collision-density convergence is still open. This round proves the theorem using exact local identities and a finite probabilistic counting argument (no randomness in the actual system). No extension of the full simulation was necessary.

## 1. Identities and stable contexts

Each old maximal run contributes its old value to the next word. Between any two consecutive old values is one new count; the two old values are unequal, so distinct old identities never merge. Each count distinct from both neighboring old values creates a new run identity. All identities persist, even if their multiplicity changes. Thus r_t is nondecreasing and N_(t+1)=2r_t<=2N_t. At most one birth is associated with the count immediately before an old run; births from distinct such source runs or times have distinct identities.

A stable emitter is a run v with five consecutive complete run values (a,b,v,c,d), all four neighbors >v+1, lengths of b,v,c equal to 1, b!=c+1, and c-d not in {0,1}. Outer multiplicities arbitrary. The local output fragment contains (a,v+1,b,c+1,v,d+1,c). Therefore the new value u=v+1 is a distinct singleton. Following the same v gives the stable parent map

    P(a,b,v,c,d)=(b,c+1,v,d+1,c).

The old a and old c at the extremes of the output may merge with exterior counts, but their values survive. In the new parent context b,c+1,v,d+1 are singleton; the preceding run is u=v+1. Stability is preserved: new b!=new c+1 follows from old c!=d+1; new c-new d=1-(old c-old d) is not 0 or 1. All new neighbor values exceed v+1. This is unconditional for stable contexts.

Call a stable context anchored if a is a singleton and the run e immediately preceding a exists and has value <=v+1 (no requirement on its length). One P step always anchors a stable emitter. In an anchored context the exact output fragment is

    (e,b+1,a,v+1,b,c+1,v,d+1,c).

When the two value groups {a,c} and {b,d} are separated by more than 2 (all values in one group exceed all values in the other by >2), and the four neighbors exceed v+2, the new u=v+1 is itself an anchored stable emitter. Its map is

    C(a,b,v,c,d)=(b+1,a,v+1,b,c+1).

Indeed b+1 cannot merge with e or a, a and b differ from u, and b cannot merge with c+1. The first four runs of the new context are singleton; e survives and remains <=u+1. The two remaining stability inequalities a!=b+1 and b-(c+1) not in {0,1} follow from group separation. All neighbor values exceed u+1. This proof also shows the C map is valid whenever these individual inequalities hold, even when the sufficient separation >2 is not met. Parent and child are distinct identities, and the local statements apply even when different tracked contexts overlap.

## 2. Preparation in O(H) time

Normalize a=c and b=d+1. Put h=d-c, H=max(h,-h-1), g=min(c,d)-v. For normalized stable contexts P preserves normalization, changes h to -h-1, preserves H, and never decreases g. After every two P steps g increases by 1.

Exact simulation from seed to t=14 gives the five complete singleton runs at zero-based run indices 73..77: (8,11,5,8,10). This is stable and normalized with H=2,g=3. Follow P to t=15; the context is (11,9,5,11,8), anchored by the preceding singleton 6, with h=-3,H=2,g=3. This finite calculation is reproduced by verify.py.

For any anchored normalized negative phase h=-H-1 with H>=2,g>=3, write c=d+H+1. The following macro is valid:

    (c,d+1,v,c,d)
    C -> (d+2,c,v+1,d+1,c+1)
    P -> (c,d+2,v+1,c+2,d+1)
    P -> (d+2,c+3,v+1,d+2,c+2).

Check the C step directly from the anchored fragment: d+2 differs from c since H>=2, all four new neighbors exceed v+2 since d>=v+3, and the required inequalities c!=d+2 and (d+1)-(c+1) not in {0,1} hold. The two P steps preserve stability. The endpoint is anchored normalized with positive h=H+1, H increased by 1 and g increased by 1. If starting positive, wait once to make h negative. Each increase of H costs at most 4 generations. Starting at t15, the exact time to reach integer H=K>=3 by this procedure is 15+3+4(K-3)=4K+6; the resulting g>=K+1. Thus both buffers can be made large at linear cost in their required size.

## 3. Binary path counting using exact martingales

Consider the ideal algebraic maps P,C in section 1, applied without checking inequalities. For a normalized starting context take an independent fair choice P or C on each of T steps. This is a method to count the 2^T possible deterministic branches; it is not a change in the system.

At step j let x=a-c, y=b-d. Under P, (x,y) -> (y-1,1); under C, (x,y) -> (1,x-1). Initially (x,y)=(0,1). Conditional means are (y/2,x/2), so the unconditional means are nonnegative at every step. In particular

    E[x_(j+1)^2] = (1/2)E[y_j^2] - E[y_j] + 1 <= (1/2)E[y_j^2]+1,
    E[y_(j+1)^2] <= (1/2)E[x_j^2]+1.

Induction gives both second moments <=2 for all j.

The two pairs of outer values swap positions under each operation. Define position-weighted averages U=(a+2c)/3 and V=(2b+d)/3. To follow each original numerical group, exchange the labels U,V at every odd time: label A is U at even times, V at odd times; label B is the other. Denote their trajectories L_A(j), L_B(j).

A group at position (a,c) with difference x has next weighted average (2b'+d')/3. Under P this is c+2/3 and under C it is (2a+c+1)/3. Subtracting its old average (a+2c)/3 and the drift 1/2 gives respectively 1/6-x/3 and x/3-1/6. Likewise, for a group at (b,d), the next average (a'+2c')/3 gives centered increments 1/6-y/3 and y/3-1/6. Therefore

    M_A(j)=L_A(j)-L_A(0)-j/2,
    M_B(j)=L_B(j)-L_B(0)-j/2,

are martingales. Their increments have unconditional second moments <=2/9+1/36=1/4, using the nonnegative difference means. Orthogonality of martingale increments implies E[M_A(T)^2], E[M_B(T)^2]<=T/4. The center v increases by 1 exactly on C; M_v(j)=v_j-v_0-j/2 is another martingale, with E[M_v(T)^2]=T/4.

For any B>0, the standard martingale maximal inequality applied to M^2 gives P(max_{j<=T}|M_j|>B)<=E[M_T^2]/B^2. Equivalently, stop at the first crossing and use the submartingale property of M^2. A union bound for the three martingales and for the two differences at each integer time gives probability of any violation of the five bounds

    |M_A(j)|,|M_B(j)|,|M_v(j)|,|x_j|,|y_j| <= B for all 0<=j<=T

at most (3T/4+4(T+1))/B^2. For integer B>=ceil(4 sqrt(T+1)) this is < 1/2 (indeed <=19/64). Thus at least half of all ideal binary paths obey these bounds throughout. No independence between the five events is assumed.

## 4. Good ideal paths are physically valid

Start from an anchored normalized context with H>=4B+5 and g>=3B+4. The two initial group averages are c and d+2/3. Their separation is at least H+1/3, and both are >=v_0+g. On a good path, each actual member of an ideal group is within B of its group average (weighted averages lie between the two group values), hence within 2B of that group's initial average plus j/2. The central value is within B of v_0+j/2.

Consequently throughout a good ideal path, the two groups are separated by at least H+1/3-4B>2, and all four neighbors exceed the central value by at least g-3B>=4. These are sufficient conditions for both actual guarded P,C transformations. The anchor is preserved at each step by section 1. Inductively the ideal path equals the actual local trajectory of its selected identity, even with unknown exterior and overlapping contexts. Every good path selects a distinct run identity at its endpoint: different choices at the first divergence select a surviving parent versus a fresh distinct child, and later births are distinct because their source identities and birth times uniquely determine the count positions. No old identities can merge. Hence a single prepared emitter yields at least 2^(T-1) distinct runs after T steps.

## 5. Exact asymptotic rate and stronger finite bound

For a desired final generation n, take B=ceil(4 sqrt(n+1)), K=4B+5. Prepare the seed emitter as in section 2, taking t0=4K+6=16B+26 generations, and obtaining H=K, g>=K+1>=3B+4. For all sufficiently large n (or any n with n>=t0), take T=n-t0. Then B>=4 sqrt(T+1), so section 4 gives

    2^(n-16B-27) <= N_n <= 2^n.

Thus log_2 N_n = n-O(sqrt(n)), in the precise sense stated at the start. Taking nth roots proves the exact limit 2; its minimal polynomial over Q is x-2. This bypasses the buffer-renewal problem entirely: preparation for a whole horizon only costs O(sqrt(n)) time. No global atomic decomposition is required.

## 6. Consequences for collisions and limitations

Set q_t=1-r_t/N_t. From N_(t+1)=2N_t(1-q_t), seed length 1, obtain

    log(2^n/N_n) = sum_{t=0}^{n-1} -log(1-q_t) >= sum_{t=0}^{n-1} q_t.

The population lower bound therefore proves sum_{t<n} q_t=O(sqrt(n)) and average collision fraction O(1/sqrt(n)). For any fixed epsilon>0, at most O(sqrt(n)/epsilon) of the first n generations have q_t>=epsilon. In particular the one-step growth ratio tends to 2 in time density, not necessarily pointwise. This does not establish q_t -> 0, a positive limiting N_t/2^t, exact finite-generation recurrence, or a complete collision classification. N_t/2^t is nonincreasing and hence has a limit in [0,1]; whether positive remains open. The earlier suffix certificate shows repeated runs persist at every sufficiently late generation, so x-2 is not an exact eventual first-order population recurrence.

## 7. Reproduction and files

Run `python verify.py` (standard library only). It reconstructs the t14 seed and t15 anchor, checks 13,122 finite anchored parent-child contexts with varied exterior and multiplicities, checks 882 preparation macro parameter choices, and enumerates 65,536 ideal paths at horizon 16, checking the exact moment bounds and good-path safety. These finite checks support but do not replace the general proof above. `path_moments.csv` stores the exact-enumeration averages (decimal output). `prior_Neighbour_sum_phi_handoff.zip` preserves the preceding research, including its nested archives and full simulation through generation 38. No new large population simulation was attempted because it is unnecessary for the theorem.

Next: determine whether collisions vanish pointwise, establish whether N_t/2^t tends to zero, and sharpen the logarithmic deficit t-log_2 N_t. Classify the distribution of local run values and collision mechanisms. Do not equate degree of an asymptotic growth constant with full sequence complexity.
