#!/usr/bin/env python3
"""Print the starting words used with slip_verify, one per line as it reads them.

Usage: slip_starts.py all     every word of data/slips/words.txt, on a line and on a circle   (S = 0, 1, 2)
       slip_starts.py slip3   every word on a circle, but only the first 60 on a line         (S = 3)
Both begin with the main start, the line 1, and add the padded lines in which the degrees were first proved.
"""
import pathlib
import sys

words = (pathlib.Path(__file__).resolve().parent.parent / "data" / "slips" / "words.txt").read_text().split()
mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode not in ("all", "slip3"):
    sys.exit(__doc__)
print("line 1", "padded 010", "padded 0100201", sep="\n")
for i, w in enumerate(words):
    line = (mode == "all" or i < 60) and w != "1"      # the line 1 is there already
    print("both" if line else "circle", w)
