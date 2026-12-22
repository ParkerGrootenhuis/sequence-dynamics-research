#!/bin/sh
# Lock-step comparison with the literal rule, then the first 500 checkpoints of the 2-billion-step log.
set -eu
here=$(cd "$(dirname "$0")" && pwd);log="$here/../../data/run_2e9_log.txt"
work=$(mktemp -d);trap 'rm -rf "$work"' EXIT
sed -nE 's/^WIN ([0-9]+) L=[0-9]+ .*pre=([0-9]+) suf=([0-9]+).*/\1 \2 \3/p' "$log" | head -500 > "$work/want"
[ "$(wc -l < "$work/want")" -eq 500 ]
programs=portable10
if grep -q avx512_vbmi2 /proc/cpuinfo 2>/dev/null;then programs="portable10 fast10";else echo 'No AVX-512 VBMI2: skipping fast10';fi
for p in $programs;do
  g++ -O3 -march=native -std=c++17 -w "$here/$p.cpp" -o "$work/$p"
  echo "$p"
  "$work/$p" check 1000000
  "$work/$p" log 500000000 | awk '{print $1,$(NF-1),$NF}' > "$work/got"
  cmp "$work/got" "$work/want" && echo '500 logged checkpoints match'
done
[ "$programs" = portable10 ] || "$work/fast10" control 0
