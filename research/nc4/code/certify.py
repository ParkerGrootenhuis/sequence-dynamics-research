"""
Subset-sum irreducibility certificate (as used for NC1/NC2 in the repository).
If H (monic, integer, degree n) factored over Q, it would have a monic integer factor of degree
d with 1 <= d <= n/2 (Gauss's lemma), and for every prime p with H mod p squarefree, d would be a
subset sum of the degrees of the irreducible factors of H mod p. If the intersection over primes
of these subset-sum sets (restricted to 1..n/2) is empty, H is irreducible over Q.
Usage: python3 certify.py tag [log-glob]   (default glob: ddf_<tag>_*.log)
"""
import sys, glob, re, json
tag = sys.argv[1]
results = {}
pattern = sys.argv[2] if len(sys.argv) > 2 else f'ddf_{tag}_*.log'
for fn in sorted(glob.glob(pattern)):
    txt = open(fn).read()
    m = re.search(r'FACTOR DEGREES p=(\d+):([\d ]+)', txt)
    if 'NOT squarefree' in txt:
        print(fn, 'not squarefree, skipped'); continue
    if m:
        results[int(m.group(1))] = list(map(int, m.group(2).split()))
if not results:
    print('no completed factorisations yet'); sys.exit()
n = sum(next(iter(results.values())))
assert all(sum(v) == n for v in results.values()), 'degree mismatch between primes'
half = n // 2
possible = None
steps = []
for p, degs in sorted(results.items()):
    bits = 1
    for d in degs:
        bits |= bits << d
    mask = (1 << (half + 1)) - 2          # degrees 1..half
    s = bits & mask
    possible = s if possible is None else possible & s
    cnt = bin(possible).count('1')
    steps.append({'prime': p, 'factor_degrees': sorted(degs), 'possible_proper_factor_degrees_remaining': cnt})
    print(f"p={p}: {len(degs)} factors, degrees {sorted(degs)}; possible proper-factor degrees left: {cnt}")
    if cnt == 0:
        break
verdict = 'IRREDUCIBLE' if possible == 0 else 'not yet certified'
left = [d for d in range(1, half + 1) if possible >> d & 1][:20]
print(f"\nH of degree {n}: {verdict}" + ('' if possible == 0 else f"; remaining candidate degrees (first 20): {left}"))
json.dump({'degree': n, 'verdict': verdict, 'steps': steps}, open(f'certificate_{tag}.json', 'w'), indent=1)
