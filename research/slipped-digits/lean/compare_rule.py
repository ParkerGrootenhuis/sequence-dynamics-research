"""Compare Lean's `stepZ` with circle() of the project's slip_rule.py on random circles.
Slips -13 to 12. Run by check.sh."""
import random, subprocess, sys, tempfile, os
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[2])
from slip_rule import circle, runs, turned
random.seed(30); cases = []
while len(cases) < 3000:
    n = random.randint(2, 9); d = [random.randint(1, 3) for _ in range(n)]
    if all(d[i] != d[(i+1) % n] for i in range(n)):
        cases.append((random.randint(-13, 12), [(x, random.randint(1, 3)) for x in d]))
src = 'import AllSlips\nopen Slipped\ndef go (S : Int) (l : List (Nat × Nat)) : IO Unit :=\n  IO.println (String.intercalate " " ((stepZ S (l.map fun p => ⟨p.1, p.2⟩)).map fun r => s!"{r.digit},{r.len}"))\ndef main : IO Unit := do\n'
src += '  for l in (← (← IO.getStdin).getLine).splitOn ";" do\n    let n := (l.trimAscii.toString.splitOn " ").map String.toNat!\n    match n with\n    | s :: t => go ((s : Int) - 13) ((List.range (t.length/2)).map fun i => (t.getD (2*i) 0, t.getD (2*i+1) 0))\n    | [] => pure ()\n'
f = os.path.join(tempfile.mkdtemp(), 'Eval.lean'); open(f, 'w', encoding='utf8').write(src)
line = ';'.join(' '.join(map(str, [s + 13] + [x for r in c for x in r])) for s, c in cases)
out = subprocess.run([sys.argv[1], '--root=' + os.path.dirname(f), '--run', f], input=line + '\n', capture_output=True, text=True)
rows = out.stdout.splitlines(); assert len(rows) == len(cases), out.stdout[:500] + out.stderr[:500]
for (s, c), r in zip(cases, rows):
    mine = [tuple(map(int, x.split(','))) for x in r.split()]
    word = circle([d for d, k in c for _ in range(k)], s)
    # slip_rule may start reading a circle elsewhere, so compare up to rotation, as runs
    assert turned([(d, k) for d, k in mine]) == turned([(d, k) for k, d in runs(word, around=True)]), (s, c)
print('stepZ agrees with slip_rule.py on', len(cases), 'random circles, slips -13 to 12')
