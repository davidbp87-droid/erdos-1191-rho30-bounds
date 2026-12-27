David Balsa <davidbp87@gmail.com> — publish consent: yes.
Disclosure: computations and text by Muse (Meta) Spark 1.3, commissioned
and authorised by David Balsa, who did not personally check them.
No peer review.

Finite computational partial result on Erdős #1191 ($1000 prize problem);
#1191 remains open, no asymptotic claim, not prize-eligible.

Claim: for rho_n = min over Golomb rulers 0=b_0<...<b_n of
max_k b_k/k^2, we have 495/392 <= rho_30 <= 13/10. Upper bound by the
explicit 31-mark witness in witness.txt (465 distinct differences,
max ratio exactly 13/10 at k=20,30); lower bound is monotonicity from
DerFredy's exact rho_29=495/392 (EPAD esybn7 VERIFIED, witness
rechecked). Exact rho_30 is not determined (292 candidate fractions
in the interval); heuristic searches below 13/10 found no witness and
are not exclusions. Novelty checked 2026-12-27 before computing
(EPAD #1191, OEIS A003022 incl. Links, Zenodo/DataCite Dec-2026,
teorth issues): no rho_30 bound located; dated negative search, not a
priority proof. Verification: verify.py + alt_verify.py (second
implementation, Sidon sums), negative controls, clean-copy PASS.
