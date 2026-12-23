"""Load the NC4 grammar pipeline (research/nc4/code/ncgen2.py) with a chosen seed.

ncgen2.py starts every simulation, grammar check and grammar build from the word (1). Some rules
studied here are degenerate from (1) (a lone run with no neighbours repeats forever), so this module
loads ncgen2.py's source unchanged on disk and replaces those three hard-coded seeds in memory:

    nc = load((1, 2, 1))     # returns the patched module; nc.Rule, nc.run, ... as in ncgen2.py

It also exposes the NC-variants rules (research/nc-variants/code) through variant_rule(name).
"""
import os, sys, types

HERE = os.path.dirname(os.path.abspath(__file__))
NC4 = os.path.normpath(os.path.join(HERE, "..", "..", "nc4", "code"))
VARIANTS = os.path.normpath(os.path.join(HERE, "..", "..", "nc-variants", "code"))


def load(seed):
    src = open(os.path.join(NC4, "ncgen2.py"), encoding="utf-8").read()
    reps = [("a = (1,); t = 0; lens = [1]", "a = SEED; t = 0; lens = [len(SEED)]"),
            ("actual = (1,)", "actual = SEED"),
            ("b'\\x01'", "bytes(SEED)")]
    for old, new in reps:
        if old not in src:
            raise RuntimeError(f"ncgen2.py changed; cannot patch: {old!r}")
        src = src.replace(old, new)
    mod = types.ModuleType("ncgen2_seeded")
    mod.__dict__["SEED"] = tuple(seed)
    exec(compile(src, os.path.join(NC4, "ncgen2.py") + " (seeded)", "exec"), mod.__dict__)
    return mod


def variant_rule(name, nc):
    """A rule from research/nc-variants/code/rules.py, as an ncgen2-style rule on module nc."""
    if VARIANTS not in sys.path:
        sys.path.insert(0, VARIANTS)
    import rules

    class R(nc.Rule):
        def __init__(self):
            self.nm, self.fn = name, rules.RULES[name]
            self.order, self.R, self.w, self.d = "fv", 1, (1, 1, 1), 0
        def name(self):
            return self.nm
        def f(self, ctx):
            return self.fn(*ctx)
    return R()
