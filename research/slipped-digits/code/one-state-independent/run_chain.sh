#!/bin/sh
# The whole independent chain, from the definition of the rule and the published starting distances only. See README.md here.
# Usage: ./run_chain.sh FOLDER [MARGIN]      about 50 minutes on two cores, 5 GB of memory, 5 GB of disk
set -e
SRC=$(cd "$(dirname "$0")" && pwd); W=${1:?give a work folder}; M=${2:-1.0}; mkdir -p "$W"; cp "$SRC"/*.py "$SRC"/*.cpp "$SRC"/tests/*.py "$W"/; cd "$W"
for p in steady tab; do g++ -O3 -march=native -o $p $p.cpp; done; for p in steady2 links; do g++ -O3 -march=native -fopenmp -o $p $p.cpp; done
echo "1. the computed state, words of up to 15 letters"; ./steady 12 60 k12.bin 2>/dev/null; ./steady2 14 40 k12.bin k14.bin | tail -1; ./steady2 15 40 k14.bin k15.bin | tail -1
echo "2. operators and outputs for lengths 4 to 9"; for k in 4 5 6 7 8; do ./tab $k k14.bin t$k; done; ./tab 9 k15.bin t9
echo "3. worst words and chances, lengths 3 to 15"; ./links k15.bin 3 15 links15.json 2>&1 | tail -1
echo "4. lengths 4 to 7, least-squares split, averages by linear programming"; python3 stage1.py $M
echo "5. sharper tables for lengths 4 to 9"
for k in 4 5 6 7 8; do T=$(python3 -c "K=$k; print(','.join([f'b{n}' for n in range(K,0,-1)]+[f'a{n}' for n in range(K-1,0,-1)]))"); python3 fast2.py $k 1e-3 $T | tail -1; done; python3 k9.py | tail -1
echo "6. closing"; python3 closing.py 456789 $M
