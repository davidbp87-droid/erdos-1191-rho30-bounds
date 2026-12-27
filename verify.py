#!/usr/bin/env python3
"""Verify rho_30 <= 13/10 witness; exact rational arithmetic, stdlib only."""
from fractions import Fraction
w=[int(x) for x in open("witness.txt").read().split()]
assert len(w)==31 and w[0]==0 and all(w[i]<w[i+1] for i in range(30)), "marks"
diffs=[w[j]-w[i] for j in range(31) for i in range(j)]
assert len(diffs)==465 and len(set(diffs))==465, "differences not distinct"
ratios=[(Fraction(w[k],k*k),k) for k in range(1,31)]
mx=max(ratios)
assert mx[0]==Fraction(13,10), mx
assert sorted({r for r,_ in ratios},reverse=True)[1]<=Fraction(13,10)
# caps at V=13/10
assert all(w[k]<= (13*k*k)//10 for k in range(31))
# candidate fractions for exact rho_30 in (495/392, 13/10]
cands=sorted({Fraction(m,k*k) for k in range(1,31)
              for m in range(int(Fraction(13,10)*k*k)+1)
              if Fraction(495,392)<Fraction(m,k*k)<=Fraction(13,10)})
print("marks=31 differences=465 distinct max_ratio=%s at k=%d"%(mx[0],mx[1]))
print("second_distinct_max=%s candidates_in_interval=%d"%(sorted({r for r,_ in ratios},reverse=True)[1],len(cands)))
# negative controls
bad=w[:]; bad[30]-=1
bd=[bad[j]-bad[i] for j in range(31) for i in range(j)]
assert len(set(bd))<465 or max(Fraction(bad[k],k*k) for k in range(1,31))>Fraction(13,10), "control1"
bad2=w[:]; bad2[15]+=1
bd2=[bad2[j]-bad2[i] for j in range(31) for i in range(j)]
assert len(set(bd2))<465, "control2 (duplicate difference must be detected)"
# DerFredy rho_29 witness sanity (prior work, cited): max ratio 495/392
d29=[0,1,3,11,17,24,29,56,75,97,117,132,157,166,216,270,318,355,388,453,500,536,579,623,704,781,811,901,990,1028]
dd=[d29[j]-d29[i] for j in range(30) for i in range(j)]
assert len(set(dd))==435
assert max(Fraction(d29[k],k*k) for k in range(1,30))==Fraction(495,392)
print("negative controls PASS; DerFredy rho_29 witness rechecked (435 diffs, max 495/392)")
print("ALL CHECKS PASS")
