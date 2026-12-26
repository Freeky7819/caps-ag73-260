"""Claude: natancna formula za m(v), izpeljana iz Fouriera, in preverba kode pairs.py na VSEH oblikah (po ena podkapa) in vseh v.
1^_M(u) = 4 - 27*[u v S] za u != 0 (profila 40,36,36 in 45,45,22), enako za A z S'. Zato za v != 0
m(v) = 16 + 4[v v M] + 4[v v A] + 3*perp(v) - k, 2k = |S n S'|, perp = stevilo parov +-u iz preseka, pravokotnih na v;  m(0) = 2k."""
import sys,random,numpy as np
A_DIR=sys.argv[1]; sys.path.insert(0,A_DIR)
import pairs as pr
from pathlib import Path
from pairs import cases,setup,POS,PERP,M,WIDTH,BASE,U,P,NEG
D=np.array([[v//3**i%3 for i in range(6)] for v in range(729)])
from geometry import V as VV
enc=np.array([sum(c*3**i for i,c in enumerate(v)) for v in VV]); inv=np.argsort(enc) # indeks geometrije -> koda
X=np.array([list(v) for v in VV]); dot=(X@X.T)%3; w=np.exp(2j*np.pi/3); CH=w**dot
Ml=np.array(sorted(pr.A)); fM=np.zeros(729); fM[Ml]=1; FM=CH@fM; print('Fourier M, vrednosti',sorted(set(np.round(FM.real[1:],6)|0 if False else map(float,np.round(FM.real,6)))),'imag',abs(FM.imag).max())
ns=list(map(int,(Path(A_DIR)/'oblike.txt').read_text('ascii').split())); cs=cases(); random.seed(int(sys.argv[2])); bad=0; t=0
zero=[i for i,v in enumerate(VV) if not any(v)][0]
import time; t0=time.time()
SH=[7*j for j in range(len(P))]
for n in ns:
    a,b=setup(n); c=cs[random.randrange(len(cs))]
    vals=sum(4*POS[a[i]]+(PERP[b[i]]+(1<<WIDTH) if b[i] in M else 0) for i in c); k=vals>>WIDTH; m=BASE+(vals&((1<<WIDTH)-1))-k*U
    f=np.zeros(729); 
    for i in c: f[a[i]]=1; f[NEG[a[i]]]=1
    r=np.rint((CH.conj()@(FM*(CH@f))).real/729).astype(int) # neposredna konvolucija m(v)=#{x+y=v}
    code=[(m>>s)&127 for s in SH]
    ok=r[zero]==2*k and all(r[p]==q for p,q in zip(P,code)) and all(r[p]==r[NEG[p]] for p in P); bad+=not ok; t+=1
    if time.time()-t0>400: break
print('oblik',t,'od',len(ns),'napak',bad)
