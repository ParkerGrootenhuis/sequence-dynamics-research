#!/usr/bin/env python3
"""Checks that make growth-constant degrees unconditional: the integer recurrence and its exact verification.

Usage:  python3 scripts/checks/exact_recurrence.py --project nc4|nc-variants|slipped-digits factor|inputs|recurrence|rederive|rebuild

Projects and rules: nc4 (NC4, NC4 own length twice), nc-variants (blind max, blind sum) and
slipped-digits (right-only and run after next, whose grammars use self-consistent cuts).
For each rule, research/<project>/data/exact/ holds the integer recurrence polynomial P (leading
coefficient first, as bm.cpp prints it) and the dominant-component matrix it was verified on.
The programs are research/nc4/code/ (krylov_bm.cpp, crt.py, exact_factor.py, verify_poly.cpp,
strip.py, certify.py); nc-variants builds its grammars with research/nc-variants/code/build.py
on top of them, and slipped-digits with research/slipped-digits/code/build_component.py and slipped_counts.py. The argument:

  1. A modular minimal recurrence never has higher degree than the rational one, and the saved
     bm.cpp results (2n+10 terms, data/bm_*.txt) give the degrees of P (8043 and 10941 for nc4). So the rational
     minimal recurrence has at least that degree.
  2. `recurrence`: P has exactly that degree and annihilates the component's scalar length
     sequence for every t (exact GMP arithmetic and Cayley-Hamilton, verify_poly.cpp). So P is the
     rational minimal recurrence, and the growth constant rho is a root of P.
  3. `factor`: P reduces to every saved modular polynomial, and P equals its cyclotomic part times a
     monic integer H exactly. `inputs` (the same, plus strip.py at nine primes) shows H mod p is
     exactly the polynomial the saved factorisations and irreducibility certificates used. For the second rule H(-1), H(0), H(1) != 0,
     closing the degree-1 case the certificate leaves. So H is irreducible and rho, which is not a
     root of unity, has minimal polynomial H. For nc-variants, `factor` also regenerates the saved
     certificates byte for byte, and `inputs` reruns blind sum's exclusion of the factor degrees
     2 and 18 that its certificate leaves (exclude_small_factors.py, on the true H mod p).

  `rederive` reruns the search that found P (modular Krylov and Berlekamp-Massey at the 40 recorded
  62-bit primes, then CRT) and requires the same P. `rebuild` regenerates the dominant components
  from the grammar code and requires them to match SHA256SUMS.

  Times (nc4 / nc-variants / slipped-digits): factor seconds each; inputs 4 min / 3 min / 1 min;
  recurrence 6.5 min / 1 min / seconds (g++, libgmp-dev); rederive 19 min / 4 min / seconds (g++);
  rebuild 21 min / 4 min / 7 min (numpy, scipy).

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
RESEARCH = os.path.normpath(os.path.join(HERE, "..", "..", "research"))
CODE = os.path.join(RESEARCH, "nc4", "code")          # shared programs
# Per rule: name, file tag, saved modular data, cyclotomic data, strip/certificate tag, degrees (P, H),
# how to rebuild the component (builder, argument, output tag), and the saved certificate (or None).
PROJECTS = {
    "nc4": [
        ("NC4", "nc4", "bm_nc4.txt", "cyclotomic_nc4.json", "nc4", 8043, 8031,
         ("build5.py", ["1,1,1,1,1", "nc4"], "nc4"), None),
        ("NC4, own length twice", "nc4_twice", "bm_nc4_twice.txt", "cyclotomic_nc4_twice.json", "twice", 10941, 10895,
         ("build5.py", ["1,1,2,1,1", "twice"], "twice"), None),
    ],
    "nc-variants": [
        ("Blind max", "blind_max", "bm_blind_max.txt", "cyclotomic_blind_max.json", "blind_max", 489, 476,
         ("build.py", ["blind_max"], "blind_max"), "certificate_blind_max.json"),
        ("Blind sum", "blind_sum", "bm_blind_sum.txt", "cyclotomic_blind_sum.json", "blind_sum", 7513, 7506,
         ("build.py", ["blind_sum"], "blind_sum"), "certificate_blind_sum.json"),
    ],
    "slipped-digits": [
        ("Right-only", "right_only", "bm_right_only.txt", "cyclotomic_right_only.json", "right_only", 1761, 1757,
         ("build_component.py", ["right-only"], "right_only"), "certificate_right_only.json"),
        ("Run after next", "run_after_next", "bm_run_after_next.txt", "cyclotomic_run_after_next.json", "run_after_next", 13701, 13697,
         ("slipped_counts.py", ["2"], "run_after_next"), "certificate_run_after_next.json"),
    ],
}
PROJECT = "nc4"


def DATA():
    return os.path.join(RESEARCH, PROJECT, "data")


def EXACT():
    return os.path.join(DATA(), "exact")


def RULES():
    return PROJECTS[PROJECT]


failures = []


def say(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True)
    if not ok:
        failures.append(msg)


def unpack(name, work):
    path = os.path.join(work, name)
    with open(os.path.join(EXACT(), name + ".xz"), "rb") as fh, open(path, "wb") as out:
        out.write(lzma.decompress(fh.read()))
    want = dict(reversed(l.split()) for l in open(os.path.join(EXACT(), "SHA256SUMS")) if l.strip())
    got = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if got != want[name]:
        say(False, f"{name} does not match SHA256SUMS")
    return path


def compile_cpp(src, out, *libs):
    subprocess.run(["g++", "-O3", "-march=native", "-std=c++17", os.path.join(CODE, src), "-o", out, *libs], check=True)


def factor(work, with_inputs=False):
    sys.path.insert(0, CODE)
    for name, tag, saved, cyc, stag, dP, dH, _, cert in RULES():
        P = json.load(open(unpack(f"P_{tag}.json", work)))
        say(len(P) - 1 == dP and P[0] == 1, f"{name}: P is monic of degree {dP}")
        lines = [l.split() for l in open(os.path.join(DATA(), saved)) if l.strip()]
        ok = all([c % int(f[0]) for c in P] == list(map(int, f[2:])) for f in lines)
        say(ok, f"{name}: P reduces to all {len(lines)} saved modular minimal polynomials (degree {lines[0][1]})")
        Hpath = os.path.join(work, f"H_{tag}.json")
        r = subprocess.run([sys.executable, os.path.join(CODE, "exact_factor.py"), os.path.join(work, f"P_{tag}.json"),
                            os.path.join(DATA(), cyc), Hpath], capture_output=True, text=True)
        say(r.returncode == 0, f"{name}: " + (r.stdout.strip() or r.stderr.strip().splitlines()[-1]))
        if r.returncode:
            continue
        H = json.load(open(Hpath))
        say(len(H) - 1 == dH, f"{name}: H has degree {dH}")
        if cert:
            cdir = os.path.join(work, "cert_" + tag); os.makedirs(cdir)
            pattern = os.path.join(DATA(), "factorisations", f"{stag}_*.log")
            r = subprocess.run([sys.executable, os.path.join(CODE, "certify.py"), stag, pattern],
                               cwd=cdir, capture_output=True, text=True)
            verdict = [l for l in r.stdout.splitlines() if l.startswith("H of degree")]
            same = open(os.path.join(cdir, f"certificate_{stag}.json"), "rb").read() == open(os.path.join(DATA(), cert), "rb").read()
            expected = "remaining candidate degrees (first 20): [18]" if stag == "blind_sum" else ": IRREDUCIBLE"
            ok = r.returncode == 0 and same and bool(verdict) and verdict[0].endswith(expected)
            say(ok, f"{name}: certificate regenerates byte for byte with the expected verdict ({verdict[0] if verdict else 'no verdict'})")
        if not with_inputs:
            pass
        else:
          sdir = os.path.join(work, "strip_" + tag); os.makedirs(sdir)
          subprocess.run([sys.executable, os.path.join(CODE, "strip.py"), os.path.join(DATA(), saved), stag],
                         cwd=sdir, check=True, capture_output=True)
          inputs = sorted(glob.glob(os.path.join(sdir, f"ddf_{stag}_*.in")))
          good = 0
          for fn in inputs:
              nums = list(map(int, open(fn).read().split())); p = nums[0]
              good += nums[1] == dH and [c % p for c in H] == nums[2:][::-1]
          say(good == len(inputs) == len(lines),
              f"{name}: H mod p is exactly the polynomial factored for the certificate, at all {len(inputs)} primes")
          if stag == "blind_sum":
              r = subprocess.run([sys.executable, os.path.join(RESEARCH, "nc-variants", "code", "exclude_small_factors.py")],
                                 cwd=sdir, capture_output=True, text=True)
              last = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[-200:]
              say(r.returncode == 0 and last.startswith("No factor of degree 2 or 18"), f"{name}: {last}")
              say(H[-1] != 0, f"{name}: exact H(0) = {H[-1]} is nonzero")
        if stag == "twice":
            def ev(x):
                v = 0
                for c in H:
                    v = v * x + c
                return v
            say(all(ev(x) != 0 for x in (-1, 0, 1)), f"{name}: H(-1), H(0), H(1) are nonzero, so H has no integer root")


def recurrence(work):
    exe = os.path.join(work, "verify_poly"); compile_cpp("verify_poly.cpp", exe, "-lgmpxx", "-lgmp")
    for name, tag, *_ in RULES():
        comp = open(unpack(f"component_{tag}.in", work)).read().split("\n")
        P = json.load(open(unpack(f"P_{tag}.json", work)))
        # "n m", m edge lines, the weight line, the root line; the primes after it are dropped
        m = int(comp[0].split()[1])
        body = "\n".join(comp[:m + 3]) + "\n"
        inp = body + f"{len(P) - 1}\n" + " ".join(map(str, P)) + "\n"
        r = subprocess.run([exe], input=inp, capture_output=True, text=True)
        out = r.stdout.strip()
        say(r.returncode == 0 and out.endswith("PASS exact recurrence all t by Cayley-Hamilton"),
            f"{name}: P annihilates the dominant component's length sequence for all t ({out.splitlines()[0] if out else 'no output'})")


def rederive(work):
    exe = os.path.join(work, "krylov_bm"); compile_cpp("krylov_bm.cpp", exe)
    primes = open(os.path.join(EXACT(), "crt_primes.txt")).read().split()
    for name, tag, _, _, _, dP, _, _, _ in RULES():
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
    if PROJECT == "nc-variants":
        vcode = os.path.join(RESEARCH, "nc-variants", "code")
        for f in os.listdir(vcode):
            shutil.copy(os.path.join(vcode, f), work)
    subprocess.run(["g++", "-O3", "-std=c++17", "bm.cpp", "-o", "bm"], cwd=work, check=True)
    want = dict(reversed(l.split()) for l in open(os.path.join(EXACT(), "SHA256SUMS")) if l.strip())
    for name, tag, _, _, _, _, _, (builder, bargs, btag), _ in RULES():
        if PROJECT == "slipped-digits":     # its code finds the NC4 pipeline by path, so run it in place
            builder = os.path.join(RESEARCH, "slipped-digits", "code", builder)
        subprocess.run([sys.executable, builder, *bargs], cwd=work, check=True, capture_output=True)
        built = "slip2.in" if builder.endswith("slipped_counts.py") else f"bm_{btag}.in"
        got = hashlib.sha256(open(os.path.join(work, built), "rb").read()).hexdigest()
        say(got == want[f"component_{tag}.in"], f"{name}: rebuilt dominant component matches component_{tag}.in")


def main():
    global PROJECT
    cmds = {"factor": factor, "inputs": lambda w: factor(w, with_inputs=True),
            "recurrence": recurrence, "rederive": rederive, "rebuild": rebuild}
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--project" and args[1] in PROJECTS:
        PROJECT = args[1]; args = args[2:]
    if len(args) != 1 or args[0] not in cmds:
        print(__doc__); return 2
    sys.argv = [sys.argv[0], args[0]]
    print(f"project {PROJECT}: {', '.join(r[0] for r in RULES())}")
    work = tempfile.mkdtemp(prefix="exact-recurrence-")
    try:
        cmds[sys.argv[1]](work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if failures:
        print(f"\n{len(failures)} failure(s)"); return 1
    print(f"\nall {sys.argv[1]} checks pass"); return 0


if __name__ == "__main__":
    sys.exit(main())
