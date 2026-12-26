"""V 261-kapi v nobeni smeri dva nivoja ne dosežeta 101. Glej DVOJNI261.md."""
from pathlib import Path
from itertools import product
from functools import lru_cache
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,m,v,first,ALL
from vrh261 import both,expensive


def flips(w):
    # Preberemo isto mrežo še v obratnem vrstnem redu (y,x,z).
    cost,coefs,flag=v.params((101,101,59),'M','M',w,[])
    check(flag)
    cached=lru_cache(None)(cost)

    @lru_cache(None)
    def pair(y,x):
        sp,sj=int(y[0]<=22),int(x[0]<=22)
        p,q,r=x
        d,e,f=coefs(y,sp)
        return (cached(0,y,sp,sj)+cached(1,x,sp,sj),d*p+e*r+f*q,
                d*r+e*q+f*p,d*q+e*p+f*r,sp,sj)

    def more(x,y,z,sp,dx,dy,dz):
        b,d,e,f,u,w=pair(y,x)
        return b+cached(2,z,u,w)+d*z[0]+e*z[1]+f*z[2]
    return more


def key(t,k,l):
    a,b,c=t
    if a<b or (a==b and k=='B' and l=='M'):
        return (b,a,c),l,k
    return (a,b,c),k,l


def needed():
    B=both()
    rest={q for q in ALL if q[1]>=101}-B
    print('Razmik iz VRH261',len(B),'odprtih profilov',len(rest),flush=True)
    keep=set()
    for t in sorted(rest,reverse=True):
        a,b,c=t
        for k,l in product('MB',repeat=2):
            if a==b and (k,l)==('B','M'):continue
            u,v=112-a+(k=='B'),112-b+(l=='B')
            if u+v<=21:
                check(17<=u+v)
                hi=22+expensive(u+v,max(u,v),5)
                print(t,k,l,'izbrisi',u,v,'največ',hi,flush=True)
                if hi<c:continue
            keep.add(key(t,k,l))
    check(len(keep)==9)
    return keep,rest


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    keep,rest=needed()
    results=[]
    for row in data['cases']:
        t,k,l=row[:3]
        check(key(t,k,l) in keep and row[-1] is True and not row[5])
        keep.remove(key(t,k,l))
        extra=flips(data['reverse']) if (k,l)==('M','M') else None
        results.append(one(row,set(),bonus=extra))
    check(not keep)
    n=sum(q[1]>=101 for q in ALL)
    check(n==78)
    print('Pregledanih mrež',sum(g for g,v in results),'maksimum',max(v for g,v in results))
    print('V vseh smereh drugi nivo največ',max(b for a,b,c in ALL if b<101))
    print('Izključenih',n,'profilov, od tega dodatnih',len(rest))
    # Dodaten števec uporablja VRH261 in RANG261. Dokaz zgoraj ju tu ne potrebuje.
    C=first()
    B={p for p in ALL for a,b,c in [p] if b>=101 or a>=108 and b>=97 or a>=109 and b>=95}
    check(len(B)==106 and len(C-B)==34)
    print('Z VRH261 in RANG261 skupaj',len(B),'v C ostane',len(C-B))
    return rest


if __name__=='__main__':
    verify()
