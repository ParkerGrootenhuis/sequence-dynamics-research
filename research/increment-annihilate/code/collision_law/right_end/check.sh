#!/bin/sh
# Section 8 checks: right-end periods, quiet-stretch periods, pure engine, depth histogram (about a minute).
set -eu
here=$(cd "$(dirname "$0")" && pwd);work=$(mktemp -d);trap 'rm -rf "$work"' EXIT
cp "$here"/*.cpp "$here"/../../fast_solver/portable10.cpp "$work";cd "$work"
sed 's/^int main(/int main_unused(/' portable10.cpp > core.h
for f in rightend quiet pure2 depth;do g++ -O3 -march=native -std=c++17 -w $f.cpp -o $f;done
./rightend 10000000 1000000
./quiet
./pure2
./depth 2000000000
