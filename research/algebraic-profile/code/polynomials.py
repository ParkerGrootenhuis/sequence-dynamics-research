"""The thirteen growth polynomials in this repository, loaded from the projects that establish them.

    python3 polynomials.py              list them
    python3 polynomials.py NAME         print "n" and the coefficients, leading first (for ./roots)

Standard library only. Written for this repository."""
import csv, json, lzma, os, sys
RESEARCH = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

# name: (label, degree, project, source); source is a CSV, or (tag, cyclotomic file) for data/exact
SOURCES = {
    "rebellion": ("Rebellion", 28, "nc-variants", "data/Rebellion.csv"),
    "range": ("NC Range", 73, "nc-variants", "data/Range.csv"),
    "consensus": ("NC Consensus", 127, "nc-variants", "data/Consensus.csv"),
    "nc_median": ("NC Median", 149, "nc-median", "data/NC_Median.csv"),
    "stuttering": ("Stuttering look-and-say", 415, "stuttering-look-and-say", "Stuttering_look_and_say.csv"),
    "blind_max": ("Blind max", 476, "nc-variants", ("blind_max", "cyclotomic_blind_max.json")),
    "difference_and_say": ("Difference-and-say", 489, "difference-and-say", "Difference_and_say.csv"),
    "nc1": ("NC1", 752, "nc1-nc2", "NC1.csv"),
    "nc2": ("NC2", 1533, "nc1-nc2", "NC2.csv"),
    "right_only": ("Right-only", 1757, "slipped-digits", ("right_only", "cyclotomic_right_only.json")),
    "blind_sum": ("Blind sum", 7506, "nc-variants", ("blind_sum", "cyclotomic_blind_sum.json")),
    "nc4": ("NC4", 8031, "nc4", ("nc4", "cyclotomic_nc4.json")),
    "nc4_twice": ("NC4, own length twice", 10895, "nc4", ("nc4_twice", "cyclotomic_nc4_twice.json")),
}


def divide(P, D):
    """P / D over the integers, D monic, leading first; the division must be exact"""
    a, q = P[:], []
    for i in range(len(P) - len(D) + 1):
        c = a[i]; q.append(c)
        if c:
            for j, y in enumerate(D):
                a[i + j] -= c * y
    assert not any(a[len(q):]), "division not exact"
    return q


def cyclotomic(n):
    P = [1] + [0] * (n - 1) + [-1]
    for d in range(1, n):
        if n % d == 0:
            P = divide(P, cyclotomic(d))
    return P


def load(name):
    label, degree, project, src = SOURCES[name]
    base = os.path.join(RESEARCH, project)
    if isinstance(src, str):
        rows = {int(r[0]): int(r[1]) for r in list(csv.reader(open(os.path.join(base, src))))[1:] if r}
        H = [rows.get(i, 0) for i in range(max(rows), -1, -1)]
    else:
        tag, cyc = src
        H = json.loads(lzma.open(os.path.join(base, "data", "exact", f"P_{tag}.json.xz")).read())
        orders = json.load(open(os.path.join(base, "data", cyc)))["cyclotomic_exponents"]
        for n, mult in (orders.items() if isinstance(orders, dict) else [(o, 1) for o in orders]):
            for _ in range(int(mult)):
                H = divide(H, cyclotomic(int(n)))
    assert H[0] == 1 and len(H) - 1 == degree, (name, len(H) - 1)
    return H


if __name__ == "__main__":
    if len(sys.argv) > 1:
        H = load(sys.argv[1]); print(len(H) - 1); print(*H)
    else:
        for k in SOURCES:
            H = load(k); print(f"{k}\tdegree {len(H) - 1}\tconstant term {H[-1]}")
