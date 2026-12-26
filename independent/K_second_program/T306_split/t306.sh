#!/usr/bin/env bash
# bash t306.sh [niti]   Ponovni zagon nadaljuje, kjer je ostalo.
set -euo pipefail
cd "$(dirname "$0")"
g++ -std=c++17 -O3 -march=native -fopenmp razdeljen.cpp -o razdeljen
export OMP_NUM_THREADS="${1:-8}"
rm -f zapis_T210
[ "$(./razdeljen 6 zapis_T210 < T210.in 2>/dev/null)" = "ne | blokov 19963/19963 | vozlisc 507221799" ] || { echo "KONTROLA NI USPELA"; exit 1; }
echo "kontrola T210 v redu, zacenjam T306"
nice -n 19 ./razdeljen 5 zapis_T306 < T306.in | tee odgovor_T306.txt
