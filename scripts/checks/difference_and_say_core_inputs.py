#!/usr/bin/env python3
"""Check that the matrix files used by the exact recurrence proof are the core of the grammar.

Usage:  python3 difference_and_say_core_inputs.py graph30000.json core_certificate.json \
            core_polynomial.json verify.in core.in bm.in

verify_poly.cpp proves that core_polynomial.json annihilates the matrix in verify.in for every
t, and bm.cpp derives the polynomial from bm.in. Neither archived program checks that those
matrices are the 3,673-state core of the certified grammar graph30000.json. This does: it
rebuilds the core offspring matrix (rows restricted to the core states listed in
core_certificate.json, in that order) with fragment-length weights, and requires each input
file to contain exactly that matrix; for verify.in it also requires the committed polynomial.

Written for this repository, not taken from an archive. Python standard library only.
"""
import json
import sys
from collections import Counter


def parse(path):
    tok = open(path, encoding="utf-8").read().split()
    n, m = int(tok[0]), int(tok[1])
    p, edges = 2, Counter()
    for _ in range(m):
        a, b, c = int(tok[p]), int(tok[p + 1]), int(tok[p + 2])
        edges[(a, b)] += c
        p += 3
    weights = [int(x) for x in tok[p:p + n]]
    return n, m, edges, weights, tok[p + n:]


def main(argv):
    if len(argv) != 6:
        print(__doc__, file=sys.stderr)
        return 2
    graph_path, cert_path, poly_path, *inputs = argv
    graph = json.load(open(graph_path, encoding="utf-8"))
    rows, states = graph["rows"], graph["states"]
    ids = json.load(open(cert_path, encoding="utf-8"))["ids"]
    pos = {s: k for k, s in enumerate(ids)}
    assert len(pos) == len(ids) == 3673, len(ids)

    core = Counter()
    for s in ids:
        for child in rows[s]:
            if child in pos:
                core[(pos[s], pos[child])] += 1
    weights = [sum(k for _, k in states[s][0]) for s in ids]
    print(f"core of graph: {len(ids)} states, {len(core)} distinct edges")
    assert len(core) == 4325

    ok = True
    for path in inputs:
        n, m, edges, w, rest = parse(path)
        same = n == len(ids) and dict(edges) == dict(core) and w == weights
        print(f"{'PASS' if same else 'FAIL'} {path}: matrix and weights equal the graph's core")
        ok &= same
        if path.endswith("verify.in"):
            poly = json.load(open(poly_path, encoding="utf-8"))
            root, degree, coeffs = int(rest[0]), int(rest[1]), [int(x) for x in rest[2:]]
            same = root == 0 and degree == len(poly) - 1 == 1258 and coeffs == poly
            print(f"{'PASS' if same else 'FAIL'} {path}: polynomial equals {poly_path} (degree {degree})")
            ok &= same
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
