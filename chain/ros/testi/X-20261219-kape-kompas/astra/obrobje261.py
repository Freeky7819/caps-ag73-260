"""Splošne prepovedi zunaj C. Uporablja VRH6_261 in PRAG105."""
from pathlib import Path
from functools import lru_cache
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,m,ALL,first
from vrh6_261 import previous,REST
from vrh2_261 import bonus
from vrh3_261 import prices

SKIP=(105,96,60)


def start():
    return previous()|{SKIP}


def outer():
    return {p for p in ALL for a,b,c in [p]
            if a>=111 or a>=109 and b>=91 or a>=104 and b>=93}


def evaluate(rec,bad):
    row,ext,f=rec
    t=tuple(row[0])
    a,b,c=t
    check(row[2]=='A' and row[8] is False and (not f or row[1]=='M'))
    check(not row[6] or row[1]=='B')
    check('med' not in ext)
    ex=ext.copy()
    upper=[]
    for i in (1,3,4,5):
        if 'ku1.'+str(i) in ex:
            w=ex.pop('ku1.'+str(i))
            check(type(w)==int and w>=0 and (b%3 or c%3))
            upper.append((i,w))
    add=bonus(t,ex,[])
    value=prices(a,f) if f else None

    @lru_cache(None)
    def high(y,r,s):
        total=0
        for i,w in upper:
            zero=(i//3*r+i%3*s)%3==0
            low=364*zero*(m.vh(y)[0]-b)+121*b-b*(243-b)//2
            total+=w*(243*min(45,b//2)-low)
        return total

    def pay(x,y,z,sp,dx,dy,dz):
        v=add(x,y,z,sp,dx,dy,dz)
        if value:v+=value(x)
        if upper:v+=high(y,dx,(c*dy+b*dz)%3)
        return v
    return one(row,bad,bonus=pay)


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    B=start()
    check(len(B)==137 and C-B==REST and max(C-B)<(102,100,59))
    need=outer()-B
    print('Izhodišče',len(B),'dodatnih',len(need),flush=True)
    counts=[]
    for rec in data:
        t=tuple(rec[0][0])
        check(t in need and rec[0][1]=='M')
        need.remove(t)
        counts.append(evaluate(rec,B))
    check(not need)
    B.update(outer())
    check(C-B==REST and len(B)==201)
    print('Mrež',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Splošnih prepovedi',len(B),'zunaj C',len(B-C))
    print('Največji dovoljeni prvi nivo v katerikoli smeri',max(set(ALL)-B)[0])
    for n in range(104,111):
        print('Pri',n,'drugi nivo največ',max(b for a,b,c in set(ALL)-B if a==n))
    return B


if __name__=='__main__':
    verify()
