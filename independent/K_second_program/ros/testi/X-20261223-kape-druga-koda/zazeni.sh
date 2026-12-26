#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .build
export TMPDIR="$PWD/.build" PYTHONDONTWRITEBYTECODE=1
case "${1:-}" in
  prevod)
    g++ -std=c++17 -O3 -march=native -Wall -Wextra -Wshadow -fopenmp druga.cpp -o .build/druga
    ;;
  jedro) shift; exec python3 jedro.py "$@" ;;
  kontrola)
    python3 vhod.py > .build/kontrolni-vhod
    .build/druga kontrola .build/katalog < .build/kontrolni-vhod
    ;;
  *) exec python3 zagon.py "$@" ;;
esac
