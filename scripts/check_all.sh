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
set -u

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export REPO_ROOT="$root"
# Checks must not write into the checkout; this includes Python bytecode caches.
export PYTHONDONTWRITEBYTECODE=1
manifest="$root/scripts/checks.tsv"
[ -f "$manifest" ] || { echo "missing $manifest" >&2; exit 2; }

if [ "${1:-}" = "--list" ]; then
  printf '%-8s %-32s %s\n' TIER NAME COMMAND
  while IFS=$'\t' read -r tier name dir cmd; do
    case "${tier:-}" in ''|'#'*) continue;; esac
    printf '%-8s %-32s %s\n' "$tier" "$name" "$cmd"
  done < "$manifest"
  exit 0
fi

want_tier="${1:-fast}"
want_name="${2:-}"
[ "$want_tier" = "all" ] && want_tier="fast slow"

passed=0; failed=0; skipped=0
failed_names=""

while IFS=$'\t' read -r tier name dir cmd; do
  case "${tier:-}" in ''|'#'*) continue;; esac
  case " $want_tier " in *" $tier "*) ;; *) continue;; esac
  if [ -n "$want_name" ] && [ "$name" != "$want_name" ]; then continue; fi

  if [ ! -d "$root/$dir" ]; then
    echo "SKIP  $name  (no directory $dir)"
    skipped=$((skipped + 1))
    continue
  fi

  echo "::group::$name"
  echo "--- $name  [$tier]  ($dir)"
  echo "\$ $cmd"
  start=$(date +%s)
  if ( cd "$root/$dir" && bash -o pipefail -c "$cmd" ); then
    echo "PASS  $name  ($(( $(date +%s) - start ))s)"
    passed=$((passed + 1))
  else
    status=$?
    echo "FAIL  $name  (exit $status, $(( $(date +%s) - start ))s)"
    failed=$((failed + 1))
    failed_names="$failed_names $name"
  fi
  echo "::endgroup::"
done < "$manifest"

echo
echo "=============================================="
echo "passed $passed   failed $failed   skipped $skipped"
if [ "$failed" -gt 0 ]; then
  echo "failing:$failed_names"
  exit 1
fi
if [ "$passed" -eq 0 ]; then
  echo "no checks matched tier '$want_tier'${want_name:+ name '$want_name'}" >&2
  exit 2
fi
