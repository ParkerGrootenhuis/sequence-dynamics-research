# One-sided RG — left injection and reduced right-suffix map

## Scope
Continuation of `One_Sided_RG_Fibonacci_Bulk_Handoff.zip`, included byte-for-byte. Exact rule and seed R1 unchanged. The proposed global coefficient is still **unproved**. New results: an all-parameter protected left injection theorem, extension of the profile family to level -1, exact right-interface repair theorem, and a guarded recursion for a small right suffix at geometrically spaced wave-entry dates. The right-suffix recursion has been tested up to level 201, not proved to close indefinitely. Do not identify its late scheduled dates with verified generations of the full R1 trajectory. The full-word accelerated replay was extended only as far as the level-22 entry date 51,447,727, with archived prefix and location censuses through 50M.

## 1. Extended protected left cycle

Set t(a)=3a²/4+11a/2+3 for even a>=100. Let the signed word (negative = green)

```
W(a) = (-a,1,4,-a,-(3a+9),1,4,-(2a+3),-(4a+5),1,2,-(3a+5),-(5a+9),
        1,a-7,-(6a+9),-9,1,9a-20,-(2a+26),1,5a-31,-(5a+34),1,6a-46,
        -(8a+38),1,2a-49,-(11a+40),1,3a-66,-(13a+57)).
```

This has 32 tokens, including 14 green tokens. At t(a) the next complete double with outgoing reservoir is

```
(1,16a-188,-81,-(19a-33),1,13a-228).
```

The double at charge x=a-14 matches the old level-0 profile exactly (W has 14 green tokens to its left). The last gap, of magnitude 13a-228, is the guard. The literal affine certificate `left_real_guard.py` checks all sign/equality decisions uniformly on the integer ray a>=100, with a feeding sentinel of magnitude 100a+1000 on the far side. Across 31 explicit transitions and 7 regular countdown jumps (total 3a+14 generations), the output is

```
W(a+2), 1,16a-156,-81,-(19a+5),1,13a-202,
        -(3a+95),-(22a-19),1,10a-242
```

followed by the sentinel. The old guard remains a two-red reservoir throughout. Its final deadline margin is 10a-244>0. The first new double is exactly the base profile at x=a-12 and t(a+2); the second is the unchanged old base double at x=a-14 after its regular countdown. This is an all-parameter symbolic proof of injection **under exterior protection**. A real external green may gain from the right as well, but the same cut is valid if it remains feeding from the guard without conflicts and nothing crosses the reservoir. Noninterference is not established for arbitrary exterior words. The green count of W is 14; the full protected word without sentinel gains exactly two greens across the cycle, as expected. The archived full-prefix census checks all 4071 even a=20..8160; matches begin at a=26. In the proven parameter range 4031/4031 match, including the first existing base double and guard. Six entire literal finite cycles independently match the symbolic output. The larger startup bridge and simultaneous left/bulk event composition remain to be formalized as part of global induction.

## 2. Profile -1 and complete positional census

The inverse of the earlier profile recurrence gives

```
D_-1(x)=(3x²+100x+477)/4
L_-1(x)=(-3x²-48x-221)/4
R_-1(x)=(-3x²-36x-81)/4.
```

Applying the exact sweep map gives level 0. For admissible odd x>=3,

```
D_0(x+1)-D_-1(x+4)=10x-12>=18,
D_0(x-1)-D_-1(x)=13x+21>3.
```

The usual positive distinct green conditions also hold in this range (P=13x+64, Q=16x+100). At x=a-11, D_-1(x)=t(a)+3a-68, matching one of the new left-prefix transitions. The new level explains 4055 of the previously unmatched 4201 leftward swaps. Across 50286 swaps, 50140 now have exact matching date and all three green magnitudes. The remaining 146 are exclusively near the right endpoint: 127 have neither the full input profile nor matching double; 19 match the double and date but not singleton. Positional replay reconstructs all 74693 islands exactly through 50M; every unmatched swap has at most 53 trailing tokens outside its active interval. Rightward swaps: 8112 in left half within 16 leading tokens; 14 in right half within 14 trailing tokens. Singleton-singleton: 4055 within 30 leading tokens; 17 within 12 trailing tokens. All 16 double-double events in right half within 17 trailing tokens. These are finite observations, not permanent spatial bounds. `locate.py` and `island_locations.cpp` reproduce the census; the profile matching search includes levels -4 through 44, although all additional complete matches are level -1. The 146 right anomalies occur at most 10 per recorded right-clock epoch (25 epochs). There is no proof this bound persists.

## 3. Right entry and the exact repair identity

For each level j define x=j+10 and T_j=D_j(x). The 19 matching-double irregular-singleton events are exactly j=3..21, at these dates. At such a date, the first double has nominal magnitudes a=T_j+L_j(x), b=T_j+R_j(x). Write incoming singleton magnitude c=c_nom+delta, where c_nom=S_j(x-2) at T_j. Its outgoing reservoir deadline is D_(j+1)(x-1)+epsilon. The exact three-step leftward swap theorem from the previous handoff applies for arbitrary c>=2, distinct positive a,b, and protected external guards. It produces the exact nominal singleton S_j(x) on the left, the correct new following deadline D_(j+1)(x+1), and a double on the right whose left magnitude is nominal and whose right magnitude is perturbed by delta. Its outgoing deadline retains epsilon. Thus the perturbation does not travel left with the singleton. This is an all-parameter local identity, not an all-time statement about arrival of right-side singletons. The next bulk swap can proceed with the nominal interface even if a perturbation survives to its right, so long as its guard survives.

The entry clock has an exact algebraic recurrence. In translated coordinates y=x-j, prior quantities satisfy Q'=P+Q+K+1, P'=Q-K-1, K'=K+q, with q_j=32F_(j+3). Hence Q_(j+2)=Q_(j+1)+Q_j+q_j. At y=10, T_(j+1)-T_j=Q_j. Consequently

```
T_0=649, T_1=1155, T_2=1937,
T_(j+3)-2T_(j+2)+T_j=32F_(j+3).
```

By the forced Fibonacci recurrence Q_j=Theta((j+1)phi^j) (convolution of two positive Fibonacci sequences) and T_j=Theta((j+1)phi^j). This is a theorem for the **scheduled dates**; the actual occurrence of every future entry needs proof. 199 direct perturbed-interface tests and 198 exact recurrence checks pass. The observed perturbations delta=-(2j+1), epsilon=2j+3 hold at every full checkpoint j=3..22 and throughout the reduced computation j=23..201; they are not proved indefinitely.

## 4. Guarded right-suffix recurrence

Let U_j be the actual suffix starting with the nominal double at x=j+10 and its depleted gap (1,2) at T_j, followed by a singleton and the rest through the oscillator. Define v=D_j(x+2), w=D_j(x+4), end=D_(j+1)(x+1)=T_(j+1). An exact *guarded* finite recursion is:

1. Prepend sentinel G, R1, R_(v-T_j+2) to U_j. Evolve to v with original one-sided RG, using regular jumps as permitted, checking the guard. At v the prefix after the sentinel cut must be the nominal singleton S_j(x) and its nominal following reservoir.
2. Replace the sentinel by the next left bulk double with nominal level-j magnitudes at x+2, preceded by a sentinel and guard of deadline w. Evolve exactly 3 generations. Check the new singleton S_j(x+2), newly renewed gap of deadline D_(j+1)(x+3), and the nominal double at x+1.
3. Discard the old left part; replace S_j(x+2) by a feeding sentinel, keeping the newly renewed gap as the guard. Evolve to end, checking that guard. Remove sentinel and guard. The resulting suffix V must start with the nominal next double, depleted gap, and singleton. If any check fails, the proposed recursion has not closed.

The prior all-level inequalities ensure v+3<=w and end<=D_(j+1)(x+3). This map uses only the right suffix and known neighboring bulk cell; the rest of the large population is not simulated. The construction gives a legitimate local representation when the input matches, the checks succeed, and exterior cuts are certified to remain noninterfering under the bulk schedule. In particular, no conclusion about the actual full trajectory at huge dates follows from an isolated computation without a global glue proof. `suffix_map.py` independently implements this map using literal reference.py and regular countdown jumps, asserting every guard after each jump or literal update; literal replay without jumps verifies six entire small intervals. The initial U_3 is extracted from full-word replay. All 19 transitions j=3->4 through 21->22 reproduce the actual full-word suffixes exactly (including all signed magnitudes). The final full-word checkpoint is at T_22=51,447,727 (16584 total tokens). Thereafter the computation iterates only the reduced map; 179 further transitions succeed through U_201. The scheduled T_201 is 6244919795589328473502296581427988956360235505, suffix length 366. No full simulation to that time is claimed. Max suffix length in this test is 366, max literal updates per map 281, max jumps 92. `suffix_stats.csv` records actual vs reduced scope explicitly. These tests use arbitrary precision integers, not fixed-width magnitudes. A tentative run to level 500 timed out; only the completed level-201 run is retained as evidence.

## 5. Remaining proof targets and sufficient conditions

A major remaining task is to establish all-time closure of the guarded right-suffix recursion, and quantitative control of its size, charge changes, and interactions between entry dates. The new candidate perturbation laws and the growing train to their right are a potential induction target. A linear-in-level bound on right-suffix size and local event count would give O(log n) exceptional spatial complexity and O(log² n) cumulative exceptional events, which is already o(sqrt n); sharper charge estimates would be needed for the O(log n) remainder. Also prove the startup bridge and global compatibility of left injection, ordered interior levels, and right cuts; prove simultaneous active waves do not interfere and control nonregular population excursions. The previous population identity and geometric right-clock bound then imply growth constant 1 and, with subleading singleton and exceptional charge terms, exact coefficient 4/sqrt(3). The stronger O(log n) remainder is a conjecture, not a conclusion of the new map. Neither global asymptotic nor growth polynomial for R1 is asserted proved here.

## Reproduce
Python 3 and SymPy: `python left_real_guard.py`, `python check_clock_prefix.py`, `python verify_interface.py`, `python locate.py`, `python suffix_map.py`. `g++ -O3 -std=c++17 clock_prefix.cpp -o clock_prefix; ./clock_prefix > clock_prefix_50m.txt`; `g++ -O3 -std=c++17 entry_suffix.cpp -o entry_suffix; ./entry_suffix > entry_suffix.txt`; compile `island_locations.cpp` the same way and run with argument 50000000 in this directory to regenerate location records. Full replays use inherited exact acceleration; no full literal replay to 51M. Existing certificates in prior archive unchanged. Logs and exact data included.
