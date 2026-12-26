"""Prisilni profili poljubne 40-kape v F3^5. Glej REZ40.md."""
import sys
import json
from itertools import product, permutations
from functools import lru_cache
from math import comb
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import meja as m
from meja import check
from stik40_astra import views,forms

I=range(3)


def grids(t,P):
    A=m.profiles(t[0],9)
    B=[p for y in m.profiles(t[1],9)
       for p in ([y,y[::-1]] if y[0]>y[1]>y[2] else [y])]
    C=[p for z in m.profiles(t[2],9) for p in sorted(set(permutations(z)))]
    for x,y,z in product(A,B,C):
        pieces=list(views((x,y,z)))
        heads=[m.sort(map(sum,W)) for W in pieces]
        if all(a in P for a in heads):
            yield [tuple(sorted(W,key=sum,reverse=True))
                   for a,W in zip(heads,pieces) if a==t]


@lru_cache(None)
def terms(t,U):
    x,y,z=U
    v=sum((m.entries(r,4,'') for r in U),[])
    v.append(120*sum(x[i]*y[j]*z[(-i-j)%3] for i,j in product(I,I))-39*t[0]*t[1]*t[2])
    d=[(r[1]-r[2])%3 for r in U]
    for u in forms(t):
        i=(t[1]*u[1]+2*t[2]*u[2])%3
        h=sum(a*b for a,b in zip(u,d))%3
        f=U[i][h]
        n=t[i]
        F=40*f-13*n
        A=120*comb(f,2)-12*comb(n,2)-(n-1)*F
        y,z=U[(i+1)%3],U[(i+2)%3]
        J=40*sum(y[j]*z[(-h-j)%3] for j in I)-13*sum(y)*sum(z)
        v.extend((F,A,J))
    return v


def stage(t,P,w):
    check(t in P and all(type(z)==int for z in w) and min(w[7:])>=0)
    peak=None
    count=0
    for pieces in grids(t,P):
        check(pieces)
        value=0
        for U in pieces:
            for W in ([U,(U[1],U[0],U[2])] if t[0]==t[1] else [U]):
                value+=sum(a*b for a,b in zip(w,terms(t,W),strict=True))
        check(value<0,(pieces,value))
        if peak is None or value>peak:
            peak=value
        count+=1
    print(t,'mrež',count,'največja cena',peak)


def verify():
    hints=json.loads((ROOT/'rez40.json').read_text('ascii'))
    allp=m.profiles(40,20)
    C=m.critical(40,20,5,allp)
    print('Prvotnih kritičnih profilov',len(C))
    for raw,w in hints:
        t=tuple(raw)
        C.remove(t)
        stage(t,set(allp)-set(C),w)
    print('V vsaki 40-kapi je vsaj eden od',len(C),'profilov',C)
    print('Prvi nivo vsaj',min(p[0] for p in C),'drugi vsaj',min(p[1] for p in C),
          'tretji največ',max(p[2] for p in C))
    return C


if __name__=='__main__':
    verify()
