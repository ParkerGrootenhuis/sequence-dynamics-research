"""CRT-reconstruct integer connection polynomials from modular "p L c0 ... cL" lines.
Usage: python3 crt.py out1.txt [out2.txt ...]  -> prints stability report; writes P_<tag>.json if asked.
Written for this repository."""
import sys, json
lines = []
args = sys.argv[1:]
if "--write" in args:
    i = args.index("--write"); args = args[:i] + args[i + 2:]
for fn in args:
    lines += [l.split() for l in open(fn) if l.strip()]
degs = {int(f[1]) for f in lines}
assert len(degs) == 1, f"degree differs between primes: {degs}"
L = degs.pop()
coef = [0] * (L + 1); M = 1; history = []
for f in lines:
    p = int(f[0]); c = list(map(int, f[2:])); assert len(c) == L + 1
    inv = pow(M, -1, p)
    coef = [x + M * (((ci - x) * inv) % p) for x, ci in zip(coef, c)]
    M *= p
    sym = [x if x <= M // 2 else x - M for x in coef]
    history.append(sym)
sym = history[-1]
digits = max(len(str(abs(x))) for x in sym)
stable_since = len(history)
for k in range(len(history) - 1, -1, -1):
    if history[k] == sym: stable_since = k + 1
    else: break
print(f"degree {L}; {len(history)} primes; modulus {len(str(M))} digits; max coefficient {digits} digits; "
      f"symmetric representative unchanged since prime {stable_since} ({len(history) - stable_since} confirming primes)")
if "--write" in sys.argv:
    out = sys.argv[sys.argv.index("--write") + 1]
    json.dump(sym, open(out, "w")); print("wrote", out)
