#!/usr/bin/env python3
"""How much does the number of states depend on the cuts chosen? Slip 1, 30 random choices.  [Finite]

Usage (from the repository root): python3 research/slipped-counts/code/cut_choice.py > /tmp/cut_choice.txt
Every choice is verified by slip_verify, so all of them are valid grammars of the same sequence (the line 1).
Needs g++; under a minute. Output: data/slips/cut_choice.txt.
"""
import pathlib
import random
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "slips"


def lines(name):
    return [x.strip() for x in (DATA / name).read_text().splitlines()]


def main():
    small = [x for x in lines("cuts_1_small.txt") if x.isdigit()]
    main_list = [x for x in lines("cuts_1.txt") if x.isdigit()]
    everything = sorted(set(small + main_list + lines("pool_1.txt")))
    frozen = [x for f in ("cuts_1.txt",) for x in lines(f) if x.startswith("frozen")]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for name in ("slip_verify", "graph_degree"):
            subprocess.run(["g++", "-O3", "-std=c++17", "-o", tmp / name, HERE / f"{name}.cpp"], check=True)

        def one(i):
            rng = random.Random(i)
            cuts = list(rng.choice([small, main_list]))
            cuts = list(dict.fromkeys(cuts + rng.sample(everything, rng.choice([0, 5, 20, 60, 200]))))
            rng.shuffle(cuts)
            (tmp / f"c{i}").write_text("listed\n" + "\n".join(cuts + frozen) + "\n")
            subprocess.run([tmp / "slip_verify", "1", tmp / f"c{i}", "-", tmp / f"g{i}"], check=True, stdout=subprocess.DEVNULL)
            r = subprocess.run([tmp / "graph_degree", tmp / f"g{i}", "6000"], check=True, capture_output=True, text=True)
            return f"{len(cuts)} cuts: {r.stdout.strip()}"

        with ThreadPoolExecutor(2) as pool:
            for x in pool.map(one, range(30)):
                print(x, flush=True)


if __name__ == "__main__":
    main()
