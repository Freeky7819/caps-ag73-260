for x in(0,1):
  for y in(0,1):
    pass
from fractions import Fraction as Q
# v!=0: (112^2 -16 -108*(sM+sA))/729 + (3perp-k), s=4 ali -23
for m in(0,1):
  for a in(0,1): print(m,a,Q(112**2-16-108*((-23 if m else 4)+(-23 if a else 4)),729),16+4*m+4*a)
print('v=0',Q(112**2+16*728-108*224,729))
