#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
cc -O2 -o rdfs rdfs.c -lm
echo "search code compiles (rdfs.c); witness search is stochastic/heuristic, see search.log"
echo "ALL CHECKS PASS"
