# Birth and annihilation from seed 1

All three rules operate simultaneously on maximal decimal runs. Row 0 is 1. For a run of digit d and length k with replacement u, count max(0, length(u)-k) births and max(0,k-length(u)) losses. Summing over runs gives the exact change of length. An erased run has empty replacement.

## A logarithmic example with infinitely many decreases

Delete every run of 2. For singleton 1 write 11. Copy any other remaining even singleton unchanged. In every remaining case write the decimal count increased by one followed by the digit. The reachable table is

    1 -> 11      11 -> 31
    2 -> empty
    3 -> 23      33 -> 33      333 -> 43
    4 -> 4       44 -> 34

Erase the 2s from a row and rename 3 and 4 to 2 and 3 respectively. This gives exactly the singleton-suppression orbit in the preceding study. To see why, the projected runs are alternating blocks of threes and fours before a final block of ones (before renaming). A transient 2 can only precede the first 3 of a block because it is emitted by a singleton 3. Its left neighbor, if present, is a 4. No 2 splits a projected block. Inductively, a singleton 3 emits 23, a pair emits 33, a triple emits 43. The 4 in 43 joins the preceding 4, if present. Similarly a pair of fours emits 34, adding a 3 to the preceding block of threes or starting one. The old transient 2s vanish simultaneously. The pulses below verify the stated length caps.

The terminal ones alternate and send a 3 every two rows. Each block of threes needs two further arrivals after birth to reach length three. It sends a 4 on the next step and returns to a singleton. Spacing doubles. Each block of fours sends a 3 one step after every arrival except the first. Number the blocks of threes from the right. Block j receives arrivals spaced by P_j=2^j, beginning at B_j. Its neighboring 4 is born at C_j. Thus B_1=2, C_j=B_j+2P_j+1 and B_(j+1)=C_j+2P_j+1. Consequently B_j=3*2^j+2j-6 and C_j=5*2^j+2j-5. Arrivals cannot coincide with a reset since their spacing is at least two. Each alternating pair occupies a bounded number of digits even including the transient 2s. Thus length is Theta(log n).

For an exact proof of reversals, each non-erased input run emits two characters except a singleton 4 which emits one. Let U and V count the projected blocks of threes and fours, and D count double fours. Then L_(n+1)=2+2U_n+V_n+D_n. Each paired 4 at row n comes from an arrival and disappears as a pair next step. Such pairs occur only on odd rows, since all C_j are odd and their periods even. The rightmost 4 is paired on every row n=11+4k for k>=0. At all such rows except possible births of a new 3 at n+1, L_(n+2)<L_(n+1). There are only O(log N) exceptions through N. Hence infinitely many decreases. The transient 2s can be projected away, an important limitation if the goal is a new mechanism.

Run python3 verify.py. Output in verified.txt gives row, string, length, births, losses, increases, decreases and erased runs, with cumulative counts.

## Increment and annihilate

Replace a singleton d by decimal d+1 and erase longer runs. Only 9 creates extra length, since 9 becomes 10. If a row contains a singleton 9 and a repeated run then both processes occur simultaneously. This is a run-based rewriting rule, further from ordinary look-and-say because it discards the count. Its asymptotics are unknown here.

Compile with g++ -std=c++17 -O3 inc.cpp -o inc and run ./inc. Output in inc.txt gives generation, length, peak, births, losses, decreases, increases and a short prefix. The checkpoint comparisons cannot rule out a long cycle.

## A deceptive periodic example

Erase runs with d>=3. Otherwise write k followed by d if k+d<5, and just write k if k+d>=5. The exact first repeated full string is at row 1125095 and previously occurred at 486959. Period 638136, peak 221. Compile with g++ -std=c++17 -O3 cycle.cpp -o cycle and run ./cycle. The program compares complete strings using a hash table, requiring several hundred MB of memory. Output in cycle.txt lists starting index, first repeat, period, peak and repeated word.
