#!/usr/bin/env bash
# Pass a check's output through and require a verdict in it.
#
#   some_check | scripts/expect.sh 'REQUIRED REGEX' ['!FORBIDDEN REGEX' ...]
#
# Some checkers print their verdict and exit 0 either way (for example
# "not yet certified"). Piping them through this makes the verdict part of the
# exit status. Patterns are extended regular expressions. A pattern starting
# with '!' must NOT appear. With pipefail (check_all.sh sets it), a crash in the
# checker still fails the check.
set -u
[ "$#" -ge 1 ] || { echo "expect.sh: no patterns given" >&2; exit 2; }
out="$(cat)"
printf '%s\n' "$out"
status=0
for pat in "$@"; do
  case "$pat" in
    '!'*) if printf '%s\n' "$out" | grep -Eq -- "${pat#!}"; then
            echo "expect.sh: forbidden output matched: ${pat#!}" >&2; status=1; fi ;;
    *)    if ! printf '%s\n' "$out" | grep -Eq -- "$pat"; then
            echo "expect.sh: required output missing: $pat" >&2; status=1; fi ;;
  esac
done
exit $status
