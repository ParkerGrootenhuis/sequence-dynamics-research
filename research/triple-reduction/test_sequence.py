import csv
import unittest
from itertools import groupby
from pathlib import Path

from sequence import advance, rows

ROOT = Path(__file__).resolve().parent


class TestSequence(unittest.TestCase):
    def test_triples(self):
        self.assertEqual(advance("111222"), "12")
        self.assertEqual(advance("111221"), "12211")

    def test_run_recurrence(self):
        runs = [(1, 1)]
        for n, word in rows(1001):
            self.assertEqual(word, "".join(str(d) * u for d, u in runs), n)
            self.assertEqual(runs[-1][0], 1)
            d, u = runs[0]
            new = [(3-d, 1)] if u == 3-d else []
            lengths = [u for _, u in runs] + [0]
            for i, (d, u) in enumerate(runs):
                self.assertIn(u, (1, 2, 3))
                new.append((d, 1 + (d == u) + (lengths[i+1] == d)))
            runs = new

    def test_digit_counts(self):
        with (ROOT / "digits" / "ratios.csv").open() as stream:
            block = next(csv.DictReader(stream))
        words = [w for n, w in rows(int(block["end_step"]) + 1) if n]
        for digit, field in [("1", "ones_in_block"), ("2", "twos_in_block")]:
            self.assertEqual(sum(w.count(digit) for w in words), int(block[field]))

    def test_sample(self):
        expected = (ROOT / "first20.tsv").read_text().splitlines()
        self.assertEqual(expected, [
            f"{n}\t{w}\t{len(w)}\t{sum(1 for _ in groupby(w))}" for n, w in rows(20)
        ])


if __name__ == "__main__":
    unittest.main()
