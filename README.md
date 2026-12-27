# Erdős #1191 ($1000) — quadratic Golomb profile: 495/392 ≤ ρ₃₀ ≤ 13/10

**Outcome: finite PARTIAL result only.** For Golomb rulers
0=b₀<b₁<…<bₙ (all pairwise differences distinct) let
ρₙ = min max_{1≤k≤n} b_k/k². We give an explicit 31-mark witness with
max ratio exactly 13/10, hence **ρ₃₀ ≤ 13/10**. Combined with DerFredy's
exact ρ₂₉=495/392 (EPAD esybn7, VERIFIED) and monotonicity ρ₃₀≥ρ₂₉,
**495/392 ≤ ρ₃₀ ≤ 13/10** (1.262755… ≤ ρ₃₀ ≤ 1.3). The exact value of
ρ₃₀ is not determined (292 candidate fractions m/k² lie in the interval);
neither asymptotic question of Erdős #1191 is resolved and this is
**not a prize claim**, although #1191 carries Erdős's $1000 prize.

Author: David Balsa <davidbp87@gmail.com>. Consent: yes, David authorised
the work, publication and submission. Produced with Muse (Meta), model
Muse Spark 1.3, with adversarial self-review. David has not personally
checked the mathematics. No peer review.

## Witness
`witness.txt`: 0, 1, 4, 9, 15, 25, 37, 54, 77, 84, 97, 132, 163, 195, 197,
284, 303, 330, 374, 459, 520, 558, 584, 625, 741, 799, 856, 926, 968,
1060, 1170. All 465 pairwise differences are distinct; b_k/k² ≤ 13/10 for
every k, with equality at k=20 (520/400) and k=30 (1170/900); next distinct
ratio below the maximum is 247/192≈1.2865 at k=24.

## Prior work and novelty (checked 2026-12-27, before computing)
- DerFredy, EPAD httr89/esybn7 VERIFIED: exact ρ₂₂…ρ₂₉, in particular
  ρ₂₈=61/49, ρ₂₉=495/392 (witness rechecked in verify.py). No ρ₃₀ value
  or bound was located there. This package extends that table by one
  index with an upper bound, not an exact value.
- Author's own #1191 work is the different log-envelope profile
  (Λ_n(1)=1/ln2 for n≤721, EPAD VERIFIED); not repeated here.
- OEIS A003022 (optimal Golomb lengths, internal page read 2026-12-27:
  terms to 28 marks, Links incl. teorth database; no ρ profile),
  A005282 (greedy Sidon/envelope). Zenodo/DataCite Dec-2026 #1191 items
  located are asymptotic (Voskresenskii, Zenodo 25465346); teorth/
  erdosproblems issue search located no ρ₃₀ table. Dated negative
  search, not a priority proof.

## Method and honest limits
Randomized DFS with restarts (`rdfs.c`, nice -n 10; parameters and failed
attempts in `search.log`): SAT at V=13/10 found at restart 1
(142912 nodes, seed 42). Heuristic searches at V=1.29, 1.28, 1.27,
495/392, 1.285, 1.295, 1169/900, 1299/1000 found no witness — these are
**not exclusions**. Exact DFS UNSAT below 13/10 was not completed under
shared CPU (control n=29, V=101/80 reached ~12.5M nodes in 77 s; DerFredy
report 341M nodes for that UNSAT). Exact ρ₃₀ remains open in the interval.

## Verification (adversarial, second implementation, negative controls)
- `verify.py` (stdlib, exact Fractions): 31 marks, 465 distinct
  differences, max ratio 13/10, caps, 292 candidates, negative controls
  (perturbed witnesses rejected), DerFredy ρ₂₉ witness rechecked.
- `alt_verify.py` (second implementation): 496 pairwise sums distinct
  (Sidon form), integer inequalities 10·b_k≤13k², tight at k=20,30.
- Clean-copy `./run.sh` PASS (see clean_test.log). SHA256SUMS included.
