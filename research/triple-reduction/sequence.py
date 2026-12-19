"""Reference implementation. Row zero is the seed 1."""
from argparse import ArgumentParser
from itertools import groupby


def advance(word):
    parts = []
    for digit, group in groupby(word):
        size = sum(1 for _ in group)
        if digit not in "12" or size > 3:
            raise ValueError("Expected binary digits 1,2 and runs of length at most three")
        parts.append(digit if size == 3 else str(size) + digit)
    return "".join(parts)


def rows(count):
    word = "1"
    for n in range(count):
        yield n, word
        word = advance(word)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int, nargs="?", default=20)
    for n, word in rows(parser.parse_args().count):
        print(n, word, len(word), sum(1 for _ in groupby(word)), sep="\t")
