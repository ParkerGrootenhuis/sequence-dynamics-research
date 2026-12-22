#!/usr/bin/env bash
# Run a checker in a scratch copy, then compare what it regenerates with the
# committed files.
#
#   scripts/scratch_run.sh -c "code/a.py code/b.py data/input.csv" \
#                          -r "python3 b.py" \
#                          -e data -o "out1.csv out2.json" [-s data/stdout.txt]
#
#   -c  files to copy (relative to the current directory) into a fresh temporary
#       directory, flattened, so archived code that expects its inputs beside it
#       runs unmodified
#   -r  command to run inside the temporary directory
#   -e  directory holding the committed copies of the regenerated files
#   -o  files the command writes, each compared byte for byte with -e/<file>
#   -s  optional file the command's stdout must equal exactly
#
# The archived programs stay byte-identical to their release archives, and the
# checkout is never written to. The temporary directory is removed on exit.
set -euo pipefail
copy=""; run=""; expect=""; outputs=""; stdout_ref=""
while getopts "c:r:e:o:s:" opt; do
  case "$opt" in
    c) copy="$OPTARG";; r) run="$OPTARG";; e) expect="$OPTARG";;
    o) outputs="$OPTARG";; s) stdout_ref="$OPTARG";;
    *) echo "usage: see header of $0" >&2; exit 2;;
  esac
done
[ -n "$copy" ] && [ -n "$run" ] || { echo "scratch_run.sh: -c and -r are required" >&2; exit 2; }

here="$PWD"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
for f in $copy; do cp "$here/$f" "$work/"; done

run_status=0
( cd "$work" && bash -o pipefail -c "$run" ) > "$work/.stdout" || run_status=$?
cat "$work/.stdout"
if [ "$run_status" -ne 0 ]; then
  echo "scratch_run: command failed with exit $run_status" >&2
  exit "$run_status"
fi

# Say where two files first differ, briefly enough for a CI log even when lines are long.
describe_difference() {
  python3 - "$1" "$2" <<'PYEOF'
import sys
a, b = (open(p, "rb").read() for p in sys.argv[1:3])
print(f"  committed {len(a)} bytes, regenerated {len(b)} bytes")
i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
line = a.count(b"\n", 0, i) + 1
start = a.rfind(b"\n", 0, i) + 1
ta, tb = a[start:].split(b"\n", 1)[0].split(), b[start:].split(b"\n", 1)[0].split()
tok = next((k for k in range(min(len(ta), len(tb))) if ta[k] != tb[k]), min(len(ta), len(tb)))
print(f"  first difference at byte {i}, line {line}, token {tok}")
print(f"  committed line: {len(ta)} tokens, starts {b' '.join(ta[:3]).decode(errors='replace')}")
print(f"  regenerated line: {len(tb)} tokens, starts {b' '.join(tb[:3]).decode(errors='replace')}")
lo = max(0, tok - 3)
print(f"  committed tokens {lo}..: {b' '.join(ta[lo:tok + 4]).decode(errors='replace')}")
print(f"  regenerated tokens {lo}..: {b' '.join(tb[lo:tok + 4]).decode(errors='replace')}")
PYEOF
}

status=0
if [ -n "$stdout_ref" ]; then
  if cmp -s "$work/.stdout" "$here/$stdout_ref"; then
    echo "scratch_run: stdout matches $stdout_ref"
  else
    echo "scratch_run: stdout DIFFERS from $stdout_ref" >&2
    diff "$here/$stdout_ref" "$work/.stdout" | head -20 >&2 || true
    status=1
  fi
fi
for f in $outputs; do
  if [ ! -f "$work/$f" ]; then
    echo "scratch_run: expected output $f was not written" >&2; status=1
  elif cmp -s "$work/$f" "$here/$expect/$f"; then
    echo "scratch_run: regenerated $f is identical to $expect/$f"
  else
    echo "scratch_run: regenerated $f DIFFERS from $expect/$f" >&2; status=1
    describe_difference "$here/$expect/$f" "$work/$f" >&2
  fi
done
exit $status
