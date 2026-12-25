# Stuttering Look-and-Say

Reconstruction of Comes's result. **Status: reconstructed** (degree-415 growth polynomial).

| File | Contents |
|---|---|
| [Stuttering_look_and_say_START_HERE.md](Stuttering_look_and_say_START_HERE.md) | Reconstruction (start here) |
| [Stuttering_look_and_say.csv](Stuttering_look_and_say.csv) | Degree-415 polynomial |
| [code/reconstruct.py](code/reconstruct.py) | Builds the closed 714-state seed-0 grammar and the length sequence (`grammar.json`, `lengths.txt`) |
| [code/verify_stutter.py](code/verify_stutter.py) | Standard-library exact verifier: grammar, strong connectivity and period, 1,014 zero recurrence residuals |
| [code/recover_polynomial.py](code/recover_polynomial.py) | Rediscovers the polynomial from the length sequence by modular Berlekamp–Massey and CRT, strips cyclotomic factors, writes the CSV |
| [data/verified.log](data/verified.log) | Expected output of `verify_stutter.py` |
| [data/SHA256SUMS](data/SHA256SUMS) | Hashes of the regenerated `grammar.json` (1.07 MB), `lengths.txt` and `recurrence.csv`, which are rebuilt rather than committed |
| [Stuttering_look_and_say_reconstruction.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/raw/3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d/research/stuttering-look-and-say/Stuttering_look_and_say_reconstruction.zip) | Working files and literature material (archive, [kept in the git history](../../archive/README.md)) |

## What is and is not checked here

**Checked.** The 714-state grammar is regenerated and must hash to the archived copy. The degree-415 polynomial annihilates the length sequence: 1,014 consecutive zero residuals, with all later ones forced by Cayley–Hamilton. Separately, `recover_polynomial.py` rediscovers the polynomial from the sequence alone and must reproduce `Stuttering_look_and_say.csv` byte for byte.

**Checked elsewhere.** That the polynomial is irreducible, and so is the minimal polynomial of the growth constant, is due to Comes (2022). The checks in this folder do not cover it; [algebraic-profile](../algebraic-profile/) verifies it independently. The decimal root that `verify_stutter.py` prints is a numerical display, not an interval certificate.

**Later work.** Matiychenko, *A universal cyclotomic factor in stuttering look-and-say sequences* ([preprint, December 2026](https://github.com/Mikeblackbelt/stuttering-look-and-say-sequences-in-other-bases)), explains the factor x¹⁶ − 1 beside this polynomial, extends the degrees to base 20, and shows that the Galois group is S_415.

## Checking

The programs are byte-identical to the archive, where they read and wrote files beside themselves. Run from this folder; each runs in a temporary copy and writes nothing into the checkout.

```sh
# exact verification, standard library only, about 3 s
../../scripts/scratch_run.sh -c "code/reconstruct.py code/verify_stutter.py Stuttering_look_and_say.csv data/SHA256SUMS" \
  -r "python3 reconstruct.py >/dev/null && cp Stuttering_look_and_say.csv recurrence.csv && sha256sum --quiet -c SHA256SUMS && python3 verify_stutter.py" \
  -s data/verified.log

# independent rediscovery of the polynomial, needs numpy and sympy, about 2 s
../../scripts/scratch_run.sh -c "code/reconstruct.py code/recover_polynomial.py" \
  -r "python3 reconstruct.py >/dev/null && python3 recover_polynomial.py" \
  -e . -o "Stuttering_look_and_say.csv"
```

`sha256sum` is GNU coreutils; on macOS use `shasum -a 256`. Both run in CI as `stuttering-verify` and `stuttering-rederive` ([checks](../../scripts/checks.tsv)).

Archives (`.zip`) are the original working packages, [kept in the git history](../../archive/README.md). [Back to the research index](../README.md)
