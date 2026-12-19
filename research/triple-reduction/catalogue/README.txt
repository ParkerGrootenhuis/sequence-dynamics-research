RUN CATALOGUE

Run python3 dynamic_elements.py 13 exports > summary.txt with NumPy installed to create the 26 tables.
Use Python 3 with NumPy. From this directory, try this example.

    import numpy as np
    from dynamic_elements import label
    t = np.load("exports/runs_2_start_1.npz")
    for i in range(len(t["out"])):
        print(label(2,1,i), t["signal"][i], t["signal_and_length"][i])

Each file fixes the number k of runs and the first digit. A,B,C are runs
of 1 of lengths 1,2,3. D,E,F are runs of 2 of lengths 1,2,3. The zero-based
row index is the k-digit base-three number formed by subtracting one from
each length, leftmost first. All class IDs are local to one file. The HTML
catalogue displays IDs starting at 1, so add 1 to an archive class ID.

out is the signal to the left before a step. next_zero and next_one are
the two successor row indices for an incoming bit from the right. Any
new run outside the block is excluded. signal groups rows by all future
output signals. signal_and_length additionally preserves digit count at
every step. sensitive is true if some input change can affect future
output. first_seen records the earliest step from seed 1 through step 500
or -1 for unobserved. This finite observation cannot establish impossibility.

summary.txt gives totals separately for each width and starting digit.
The delay example responds after exactly k updates to a changed first bit.
Run python dynamic_elements.py 13 new_tables to rebuild the data.
