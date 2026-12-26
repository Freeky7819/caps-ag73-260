"""Claude: PARI, formula za m(z) iz pairs.py proti neposrednemu stetju razlik M-N za vseh 364 z, na nakljucnih oblikah in vseh vrstah primerov."""
import sys,random
from collections import Counter
sys.path.insert(0,sys.argv[1])
from pairs import *
from pathlib import Path
random.seed(260); ns=list(map(int,(Path(sys.argv[1])/'oblike.txt').read_text().split())); cs=cases(); n0=0; hist=Counter(); Aset=set(A)
for t in range(400):
    n=random.choice(ns) if t else 10446004296
    a,b=setup(n); vals=[4*POS[x]+(PERP[y]+(1<<WIDTH) if y in M else 0) for x,y in zip(a,b)]
    for idx in random.sample(range(len(cs)),10):
        c=cs[idx]; h=sum(vals[i] for i in c); k=h>>WIDTH; m=BASE+(h&((1<<WIDTH)-1))-k*U
        N={a[i] for i in c}; N|={NEG[x] for x in N}
        assert len(N)==112 and not any(NEG[ADD[x][y]] in N for x in N for y in N if x<y)
        r=Counter(ADD[x][NEG[y]] for x in A for y in N)
        for j,v in enumerate(P):
            assert (m>>(7*j))&127==r[v]==r[NEG[v]],(n,idx,v)
        assert 2*k==r[0]==len(Aset&N)
        n0+=1; hist[k]+=1
print('primerov',n0,'x 364 razlik + z=0: formula = neposredno stetje; N je vedno 112-kapa; |M∩N|/2:',dict(sorted(hist.items())))
