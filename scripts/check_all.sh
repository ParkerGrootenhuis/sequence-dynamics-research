#!/usr/bin/env bash
# Run the repository's verification checks.
#
#   scripts/check_all.sh            run the fast tier
#   scripts/check_all.sh slow       run the slow tier
#   scripts/check_all.sh all        run fast and slow
#   scripts/check_all.sh fast NAME  run one check by name
#   scripts/check_all.sh --list     list every check and its tier
#
# Checks are declared in scripts/checks.tsv. Exits non-zero if any check fails;
# every check runs even if an earlier one fails, so one run reports everything.
#
# The fast tier runs several checks at once: one per processor, at most 8. The other
# tiers run one at a time, since some of their checks need a lot of memory. JOBS=N
# sets the number. A line is printed as each check ends, and every check's full
# output follows at the end, in the order of the manifest.
set -u

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export REPO_ROOT="$root"
# Checks must not write into the checkout; this includes Python bytecode caches.
export PYTHONDONTWRITEBYTECODE=1
manifest="$root/scripts/checks.tsv"
[ -f "$manifest" ] || { echo "missing $manifest" >&2; exit 2; }

# The longest checks, started first so that none is left running alone at the end.
# Only the order depends on this list: a check missing from it still runs.
longest="slipped-digits-one-state slipped-digits-bases difference-and-say-core
slipped-digits-reject slipped-digits-grammars slipped-digits-infinite-rank"

if [ "${1:-}" = "--list" ]; then
  printf '%-8s %-32s %s\n' TIER NAME COMMAND
  while IFS=$'\t' read -r tier name dir cmd; do
    case "${tier:-}" in ''|'#'*) continue;; esac
    printf '%-8s %-32s %s\n' "$tier" "$name" "$cmd"
  done < "$manifest"
  exit 0
fi

# Internal: run the check on line $2 of the manifest, leaving its output and result in folder $3.
if [ "${1:-}" = "--line" ]; then
  IFS=$'\t' read -r tier name dir cmd < <(sed -n "$2p" "$manifest")
  start=$(date +%s)
  if [ ! -d "$root/$dir" ]; then
    result=SKIP; verdict="SKIP  $name  (no directory $dir)"
    : > "$3/$2.log"
  else
    ( cd "$root/$dir" && bash -o pipefail -c "$cmd" ) > "$3/$2.log" 2>&1 < /dev/null
    status=$?
    seconds=$(( $(date +%s) - start ))
    if [ "$status" -eq 0 ]; then
      result=PASS; verdict="PASS  $name  (${seconds}s)"
    else
      result=FAIL; verdict="FAIL  $name  (exit $status, ${seconds}s)"
    fi
  fi
  echo "$verdict" >> "$3/$2.log"
  echo "$result" > "$3/$2.result"
  echo "$verdict"
  exit 0
fi

want_tier="${1:-fast}"
want_name="${2:-}"
cores="$( (nproc || getconf _NPROCESSORS_ONLN) 2>/dev/null || echo 1)"
default_jobs=1
[ "$want_tier" = "fast" ] && default_jobs=$(( cores < 8 ? cores : 8 ))
jobs="${JOBS:-$default_jobs}"
case "$jobs" in ''|*[!0-9]*|0) echo "JOBS must be a positive number" >&2; exit 2;; esac
[ "$want_tier" = "all" ] && want_tier="fast slow"

# The line numbers of the wanted checks, in the order of the manifest.
lines=""; first=""; number=0
while IFS=$'\t' read -r tier name dir cmd; do
  number=$((number + 1))
  case "${tier:-}" in ''|'#'*) continue;; esac
  case " $want_tier " in *" $tier "*) ;; *) continue;; esac
  if [ -n "$want_name" ] && [ "$name" != "$want_name" ]; then continue; fi
  lines="$lines $number"
  case " $(echo $longest) " in *" $name "*) first="$first $number";; esac
done < "$manifest"
if [ -z "$lines" ]; then
  echo "no checks matched tier '$want_tier'${want_name:+ name '$want_name'}" >&2
  exit 2
fi

out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
if [ "$jobs" -gt 1 ] && [ "$(echo $lines | wc -w)" -gt 1 ]; then
  # Share the processors: otherwise every numpy process starts a thread for each of them.
  threads=$(( cores / jobs > 1 ? cores / jobs : 1 ))
  export OPENBLAS_NUM_THREADS="${OPENBLAS_NUM_THREADS:-$threads}" OMP_NUM_THREADS="${OMP_NUM_THREADS:-$threads}"
fi
echo "running $(echo $lines | wc -w) checks, $jobs at a time"
# awk drops the second mention of the checks that were moved to the front.
printf '%s\n' $first $lines | awk '!seen[$0]++' |
  xargs -P "$jobs" -I{} bash "$root/scripts/check_all.sh" --line {} "$out"

passed=0; failed=0; skipped=0
failed_names=""
for number in $lines; do
  IFS=$'\t' read -r tier name dir cmd < <(sed -n "${number}p" "$manifest")
  echo "::group::$name"
  echo "--- $name  [$tier]  ($dir)"
  echo "\$ $cmd"
  cat "$out/$number.log" 2>/dev/null
  echo "::endgroup::"
  # A check without a result was interrupted, so it counts as failed.
  case "$(cat "$out/$number.result" 2>/dev/null)" in
    PASS) passed=$((passed + 1));;
    SKIP) skipped=$((skipped + 1));;
    *) failed=$((failed + 1)); failed_names="$failed_names $name";;
  esac
done

echo
echo "=============================================="
echo "passed $passed   failed $failed   skipped $skipped"
if [ "$failed" -gt 0 ]; then
  echo "failing:$failed_names"
  exit 1
fi
if [ "$passed" -eq 0 ]; then
  echo "no check was run" >&2
  exit 2
fi
