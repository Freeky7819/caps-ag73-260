"""Cena na ničlah kvadratne forme iz drugega nivoja. Glej ENERGIJA261.md."""
from pathlib import Path
from itertools import product
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,m,first
from vrh2_261 import prev,NEW,NEXT,bonus
from vrh3_261 import TOP

T=(106,96,59)


def diagonal(r,d):
    for x in product(range(3),repeat=r):
        if any(x) and next(i for i in x if i)==1:
            yield x,(sum(i*i for i in x)+d*x[-1]**2)%3


def lower(r,d,h,n):
    if r==0:return n*(729-n)//2
    if r==1:return n*(243-n)//2
    if r==2 and d==0:
        k=n%81
        return k*(81-k)//2
    if r==3:
        # Štiri smeri v treh razsežnostih, brez iskanja 4D kap.
        Z=[x for x,c in diagonal(r,d) if c==0]
        check(len(Z)==4)
        for u,_ in diagonal(r,d):
            check(sum(sum(x*y for x,y in zip(z,u))%3!=0 for z in Z)>=2)
        for k in range(28):
            check(k*k+2*(4*(k%3!=0)+6*(k==3))>=6*k)
        return n*(162-n)//2
    return h*int(n%3!=0)


def forms(tab):
    check(len(tab)==3)
    for i,rec in enumerate(tab):
        check(len(rec)==4 and all(type(w)==int for w in rec))
        a,b,c,w=rec
        check(w>=0 and (i==1 or w==0))
        values=[]
        for r in range(7):
            for d in range(1+int(r>0)):
                vals=[t for u,t in diagonal(r,d)]
                h=vals.count(0)*3**(6-r)+(3**(6-r)-1)//2
                j=vals.count(1)*3**(6-r)
                low=lower(r,d,h,T[2])
                values.append(a*h+b*j+364*c+w*low)
        print(('Qz','Qy','Qx−Qz')[i],'minimum po',len(values),'oblikah',min(values),flush=True)
        check(min(values)>=0)

    def pay(x,y,z,dz):
        qx=(T[0]-x[0])%3
        qy=(T[1]-y[dz])%3
        qz=(T[2]-z[-dz])%3
        s=0
        for q,(a,b,c,w) in zip((qz,qy,(qx-qz)%3),tab):
            s+=c
            if q==0:s+=a+(w*m.vh(z)[0] if w else 0)
            if q==1:s+=b
        return s
    return pay


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    row,ext,f,weights=data
    check(row[:3]==[list(T),'M','A'] and len(f)==32)
    B=prev()|NEW|NEXT|TOP
    check(len(B)==120 and T not in B)
    pay=forms(weights)
    base=bonus(T,ext,f)
    def total(x,y,z,sp,dx,dy,dz):
        return base(x,y,z,sp,dx,dy,dz)+pay(x,y,z,dz)
    one(row,B,bonus=total)
    C=first()
    B.add(T)
    check(len(B)==121 and len(C-B)==19)
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    print('Največji preostali v C',max(C-B))
    return B


if __name__=='__main__':
    verify()
