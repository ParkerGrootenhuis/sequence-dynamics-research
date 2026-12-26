#!/usr/bin/env bash
# All finite checks for slip 2 with one of the two programs, four jobs at a time:  slip_2.sh PROGRAM NAME
# PROGRAM is the compiled odd_slips.cpp (NAME first) or odd_slips_second.cpp (NAME second). Fails if one job fails.
set -euo pipefail
core=core; [ "$2" = first ] && core=parts
out=$(mktemp -d); trap 'rm -rf "$out"' EXIT
jobs=("$core" "late 20 14 3" "stage 14 16 4 3" "stage 16 18 4 3" "stage 18 22 4 3" "stage 22 27 4 3" "stage 27 35 4 3" "stage 35 45 4 3" "stage 45 55 4 3" "stage 55 70 4 3" "stage 70 90 4 3")
for i in "${!jobs[@]}"; do printf '%02d %s\n' "$i" "${jobs[$i]}"; done | sort -r |
    xargs -P 4 -L 1 bash -c 'p=$0; o=$1; i=$2; shift 2; "$p" 2 "$@" > "$o/$i" 2> /dev/null || { echo "FAILED: $*" >&2; exit 1; }' "$1" "$out"
cat "$out"/*
