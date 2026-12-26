"""Nekritične smeri z drugo velikostjo od 92 do 94. Glej PLAST94.md."""
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vez98 import P,previous,check,center262,earlier


def blocked(C):
    B=previous(C)|{(102,98,62),(104,95,63),(106,94,62)}
    check(len(B)==138)
    return B


def target(t):
    a,b,c=t
    return (a>=108 and 92<=b<=94) or (a==107 and b in (93,94))


def verify():
    C=center262.verify()
    B=blocked(C)
    T=sorted([p for p in P if target(p)], reverse=True)
    check(len(T)==17 and not set(T)&(B|set(C)))
    data=json.loads((ROOT/'plast94.json').read_text('ascii'))
    out=[]
    for t,r in zip(T,data,strict=True):
        check(tuple(r[0])==t and r[1:4]==['M','A',2] and r[6] in (0,2) and r[7:]==[None,[],[]])
        out.append(earlier.branch(r,B))
        B.add(t)
    print('Dodatnih izločitev',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Skupaj prepovedanih profilov',len(B))
    for k in (104,106,107,108):
        print('Za a vsaj',k,'je v poljubni smeri b največ',max(t[1] for t in P if t[0]>=k and t not in B))


if __name__=='__main__':
    verify()
