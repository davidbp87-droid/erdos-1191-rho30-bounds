#!/usr/bin/env python3
"""Second implementation: Sidon sums form + integer cap comparisons."""
w=[int(x) for x in open("witness.txt").read().split()]
sums=[w[i]+w[j] for i in range(31) for j in range(i,31)]
assert len(sums)==496 and len(set(sums))==496, "pairwise sums not distinct"
for k in range(1,31):
    assert 10*w[k]<=13*k*k, (k,w[k])   # b_k/k^2 <= 13/10 exactly
assert 10*w[20]==13*400 and 10*w[30]==13*900  # tight at k=20,30
print("alt_verify: 496 pairwise sums distinct; 10*b_k<=13*k^2 all k; tight k=20,30")
print("ALT PASS")
