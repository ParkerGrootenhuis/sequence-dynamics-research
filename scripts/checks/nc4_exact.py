#!/usr/bin/env python3
"""Checks that make the NC4 degrees unconditional: the integer recurrence and its exact verification.

Usage:  python3 scripts/checks/nc4_exact.py factor | inputs | recurrence | rederive | rebuild

For each rule (NC4 and "own length twice"), research/nc4/data/exact/ holds the integer recurrence
polynomial P (leading coefficient first, as bm.cpp prints it) and the dominant-component matrix
it was verified on. The argument:

  1. A modular minimal recurrence never has higher degree than the rational one, and the saved
     bm.cpp results (2n+10 terms, data/bm_*.txt) give degrees 8043 and 10941. So the rational
     minimal recurrence has at least that degree.
  2. `recurrence`: P has exactly that degree and annihilates the component's scalar length
     sequence for every t (exact GMP arithmetic and Cayley-Hamilton, verify_poly.cpp). So P is the
     rational minimal recurrence, and the growth constant rho is a root of P.
  3. `factor`: P reduces to every saved modular polynomial, and P equals its cyclotomic part times a
     monic integer H exactly. `inputs` (the same, plus strip.py at nine primes) shows H mod p is
     exactly the polynomial the saved factorisations and irreducibility certificates used. For the second rule H(-1), H(0), H(1) != 0,
     closing the degree-1 case the certificate leaves. So H is irreducible and rho, which is not a
     root of unity, has minimal polynomial H: degrees 8031 and 10895.

  `rederive` reruns the search that found P (modular Krylov and Berlekamp-Massey at the 40 recorded
  62-bit primes, then CRT) and requires the same P. `rebuild` regenerates both dominant components
  from the grammar code (about 16 minutes) and requires them to match SHA256SUMS.

  factor: sympy, a few seconds. inputs: about 3.5 minutes. recurrence: g++ and libgmp-dev, about 6 minutes.
  rederive: g++, about 15 minutes. rebuild: numpy and scipy, about 16 minutes.

Written for this repository. Everything runs in a temporary directory.
"""
import glob
import hashlib
import json
import lzma
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
NC4 = os.path.normpath(os.path.join(HERE, "..", "..", "research", "nc4"))
CODE, DATA = os.path.join(NC4, "code"), os.path.join(NC4, "data")
EXACT = os.path.join(DATA, "exact")
RULES = [  # name, file tag, weights, saved modular data, cyclotomic data, strip tag, degrees (P, H)
    ("NC4", "nc4", "1,1,1,1,1", "bm_nc4.txt", "cyclotomic_nc4.json", "nc4", 8043, 8031),
    ("NC4, own length twice", "nc4_twice", "1,1,2,1,1", "bm_nc4_twice.txt", "cyclotomic_nc4_twice.json", "twice", 10941, 10895),
]
failures = []


def say(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True)
    if not ok:
        failures.append(msg)


def unpack(name, work):
    path = os.path.join(work, name)
    with open(os.path.join(EXACT, name + ".xz"), "rb") as fh, open(path, "wb") as out:
        out.write(lzma.decompress(fh.read()))
    want = dict(reversed(l.split()) for l in open(os.path.join(EXACT, "SHA256SUMS")) if l.strip())
    got = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if got != want[name]:
        say(False, f"{name} does not match SHA256SUMS")
    return path


def compile_cpp(src, out, *libs):
    subprocess.run(["g++", "-O3", "-march=native", "-std=c++17", os.path.join(CODE, src), "-o", out, *libs], check=True)


def factor(work, with_inputs=False):
    sys.path.insert(0, CODE)
    for name, tag, _, saved, cyc, stag, dP, dH in RULES:
        P = json.load(open(unpack(f"P_{tag}.json", work)))
        say(len(P) - 1 == dP and P[0] == 1, f"{name}: P is monic of degree {dP}")
        lines = [l.split() for l in open(os.path.join(DATA, saved)) if l.strip()]
        ok = all([c % int(f[0]) for c in P] == list(map(int, f[2:])) for f in lines)
        say(ok, f"{name}: P reduces to all {len(lines)} saved modular minimal polynomials (degree {lines[0][1]})")
        Hpath = os.path.join(work, f"H_{tag}.json")
        r = subprocess.run([sys.executable, os.path.join(CODE, "exact_factor.py"), os.path.join(work, f"P_{tag}.json"),
                            os.path.join(DATA, cyc), Hpath], capture_output=True, text=True)
        say(r.returncode == 0, f"{name}: " + (r.stdout.strip() or r.stderr.strip().splitlines()[-1]))
        if r.returncode:
            continue
        H = json.load(open(Hpath))
        say(len(H) - 1 == dH, f"{name}: H has degree {dH}")
        if not with_inputs:
            pass
        else:
          sdir = os.path.join(work, "strip_" + tag); os.makedirs(sdir)
          subprocess.run([sys.executable, os.path.join(CODE, "strip.py"), os.path.join(DATA, saved), stag],
                         cwd=sdir, check=True, capture_output=True)
          inputs = sorted(glob.glob(os.path.join(sdir, f"ddf_{stag}_*.in")))
          good = 0
          for fn in inputs:
              nums = list(map(int, open(fn).read().split())); p = nums[0]
              good += nums[1] == dH and [c % p for c in H] == nums[2:][::-1]
          say(good == len(inputs) == len(lines),
              f"{name}: H mod p is exactly the polynomial factored for the certificate, at all {len(inputs)} primes")
        if stag == "twice":
            def ev(x):
                v = 0
                for c in H:
                    v = v * x + c
                return v
            say(all(ev(x) != 0 for x in (-1, 0, 1)), f"{name}: H(-1), H(0), H(1) are nonzero, so H has no integer root")


def recurrence(work):
    exe = os.path.join(work, "verify_poly"); compile_cpp("verify_poly.cpp", exe, "-lgmpxx", "-lgmp")
    for name, tag, *_ in RULES:
        comp = open(unpack(f"component_{tag}.in", work)).read().split("\n")
        P = json.load(open(unpack(f"P_{tag}.json", work)))
        # the component file ends with the root line and three prime lines; drop the primes
        body = "\n".join(comp[:-4]) + "\n" if comp[-1] == "" else "\n".join(comp[:-3]) + "\n"
        inp = body + f"{len(P) - 1}\n" + " ".join(map(str, P)) + "\n"
        r = subprocess.run([exe], input=inp, capture_output=True, text=True)
        out = r.stdout.strip()
        say(r.returncode == 0 and out.endswith("PASS exact recurrence all t by Cayley-Hamilton"),
            f"{name}: P annihilates the dominant component's length sequence for all t ({out.splitlines()[0] if out else 'no output'})")


def rederive(work):
    exe = os.path.join(work, "krylov_bm"); compile_cpp("krylov_bm.cpp", exe)
    primes = open(os.path.join(EXACT, "crt_primes.txt")).read().split()
    for name, tag, _, _, _, _, dP, _ in RULES:
        comp = unpack(f"component_{tag}.in", work)
        out = os.path.join(work, f"modular_{tag}.txt")
        with open(comp) as fin, open(out, "w") as fout:
            subprocess.run([exe, str(2 * dP + 20), *primes], stdin=fin, stdout=fout, check=True)
        Pn = os.path.join(work, f"P_{tag}_rederived.json")
        r = subprocess.run([sys.executable, os.path.join(CODE, "crt.py"), out, "--write", Pn], capture_output=True, text=True)
        print("     " + r.stdout.strip().splitlines()[0])
        say(json.load(open(Pn)) == json.load(open(unpack(f"P_{tag}.json", work))),
            f"{name}: CRT over {len(primes)} primes rederives the committed P")


def rebuild(work):
    for f in os.listdir(CODE):
        shutil.copy(os.path.join(CODE, f), work)
    for name, tag, weights, *_ in RULES:
        btag = tag.replace("nc4_", "") if tag != "nc4" else "nc4"
        subprocess.run([sys.executable, "build5.py", weights, btag], cwd=work, check=True, capture_output=True)
        got = hashlib.sha256(open(os.path.join(work, f"bm_{btag}.in"), "rb").read()).hexdigest()
        want = dict(reversed(l.split()) for l in open(os.path.join(EXACT, "SHA256SUMS")) if l.strip())[f"component_{tag}.in"]
        say(got == want, f"{name}: rebuilt dominant component matches component_{tag}.in")


def main():
    cmds = {"factor": factor, "inputs": lambda w: factor(w, with_inputs=True),
            "recurrence": recurrence, "rederive": rederive, "rebuild": rebuild}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        print(__doc__); return 2
    work = tempfile.mkdtemp(prefix="nc4-exact-")
    try:
        cmds[sys.argv[1]](work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if failures:
        print(f"\n{len(failures)} failure(s)"); return 1
    print(f"\nall {sys.argv[1]} checks pass"); return 0


if __name__ == "__main__":
    sys.exit(main())
