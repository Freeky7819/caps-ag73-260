"""Neposredna različica geometrije iz stikpqr.cpp v standardnem Pythonu.

Glej STIKPQR.md. Za več milijard parov je bistveno hitrejši C++.
"""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stici import third,mask,bits,ALL,check
from osi40 import axes

J=range(4)
C=(4,5,7,8)
FIX=(0,1,2,3,6)


@lru_cache(1024)
def neighbors(z):
    return [mask(third[t][i] for i in z) for t in range(81)]


def holes(a,b):
    s=ALL
    for i in a:
        s&=~b[i]
    return s


def cover(pool,edges,limit):
    pool=pool.copy()
    total=0
    for i in J:
        while pool[i]:
            total+=1
            if total>=limit:
                return True
            bit=pool[i]&-pool[i]
            pool[i]^=bit
            clique=[(i,bit.bit_length()-1)]
            for j in range(i+1,4):
                avail=pool[j]
                for h,y in clique:
                    avail&=edges[j][h][y]
                if avail:
                    bit=avail&-avail
                    pool[j]^=bit
                    clique.append((j,bit.bit_length()-1))
    return False


def search(pool,k,kept,edges,out,missing,counters):
    counters[2]+=1
    best=None
    possible=0
    for i in J:
        if k[i]:
            r=pool[i].bit_count()-k[i]
            if r<0:
                return None
            if best is None or (r,-k[i])<(slack,-k[best]):
                best,slack=i,r
            if missing>0:
                possible+=min(k[i],(out[i]&pool[i]).bit_count())
    if possible<missing:
        return None
    if best is None:
        return kept.copy()
    i=best
    avail=pool[i]
    if slack and k[i]>1:
        for j in J:
            if j==i or not k[j]:
                continue
            b=edges[i][j]
            r=pool[j].bit_count()-k[j]
            if r>=b[0].bit_count():
                continue
            for t in bits(avail):
                if (b[t]&pool[j]).bit_count()>r:
                    avail^=1<<t
                    slack-=1
                    if slack<0:
                        return None
    rem=k.copy()
    rem[i]-=1
    for _ in range(slack+1):
        bit=avail&-avail
        avail^=bit
        t=bit.bit_length()-1
        q=pool.copy()
        q[i]=avail
        for j in J:
            if i!=j and rem[j]:
                q[j]&=~edges[i][j][t]
                if q[j].bit_count()<rem[j]:
                    break
        else:
            if rem[i]:
                for z in bits(kept[i]):
                    q[i]&=~(1<<third[t][z])
                if q[i].bit_count()<rem[i]:
                    continue
            kept[i]|=bit
            result=search(q,rem,kept,edges,out,missing-int(missing>0 and bool(out[i]&bit)),counters)
            kept[i]^=bit
            if result is not None:
                return result
    return None


def iscap(h,n):
    if sum(u.bit_count() for u in h)!=n:
        return False
    points=[(i,x) for i in range(9) for x in bits(h[i])]
    return all(not (h[third[i][j]]>>third[x][y])&1 for (i,x),(j,y) in combinations(points,2))


def recover(k):
    # Rezervna izbira 112 točk ob neuspehu prvega predloga.
    def dot(u,v):
        return sum((u//j%3)*(v//j%3) for j in (1,3,9,27,81,243))%3
    points=[81*i+x for i,p in enumerate(k) for x in bits(p)]
    levels=[]
    for u in range(1,729):
        t=u
        while t%3==0:
            t//=3
        if t%3!=1:
            continue
        r=[0,0,0]
        for x in points:
            r[dot(x,u)]+=1
        levels.extend((u,i) for i,y in enumerate(r) if y<=22)
    if len(levels)!=56:
        raise ValueError('ni priče')
    return [mask(x for x in range(81) if sum(dot(u,81*i+x)==v for u,v in levels)==11)
            for i in range(9)]


def witness(fixed,found):
    k=[0]*9
    for i,w in zip(FIX,fixed):
        k[i]=mask(w)
    for i,m in zip(C,found):
        k[i]=m
    check(iscap(k,101))
    points=[(i,x) for i in range(9) for x in bits(k[i])]
    p=[ALL]*3
    freq={}
    mx=c=t=0
    for (i,x),(j,y) in combinations(points,2):
        q=third[i][j]
        r=third[x][y]
        if j<3:
            p[q]&=~(1<<r)
        if q>=3:
            freq[q,r]=freq.get((q,r),0)+1
            if freq[q,r]>mx:
                mx,c,t=freq[q,r],q,r
    if c<3:
        c=3
    h=p+[0]*6
    for i in range(3):
        h[3*(c//3)+i]=ALL
        h[third[i][c]]=mask(third[x][t] for x in bits(p[i]))
    for i in range(3):
        for x in bits(p[i]):
            for j in range(3):
                b=j+3*((-(c//3))%3)
                for y in bits(h[b]):
                    h[third[i][b]]&=~(1<<third[x][y])
    if not iscap(h,112):
        h=recover(k)
        check(iscap(h,112))
    cut=max(0,18-sum((k[i]&~h[i]).bit_count() for i in FIX))
    return [ALL^h[j] for j in C],cut


def one(x,ls,rs,p,q,patterns):
    counts=[0,0,0,0,0]
    for kr in rs:
        u,v=kr[q:],kr[:q]
        b,d=neighbors(u),neighbors(v)
        for kl in ls:
            y,z=kl[p:],kl[:p]
            pool=[holes(z,d),holes(y,d),holes(z,b),holes(y,b)]
            sizes=[m.bit_count() for m in pool]
            keep=[k for k in patterns if all(k[i]<=sizes[i] for i in J)]
            if not keep:
                continue
            a,e,f=neighbors(x),neighbors(y),neighbors(z)
            edges=[[None,b,e,a],[b,None,a,f],[e,a,None,d],[a,f,d,None]]
            if not cover(pool,edges,len(x)+21):
                continue
            counts[0]+=1
            cut=0
            out=None
            for k in keep:
                counts[1]+=1
                found=search(pool,list(k),[0]*4,edges,out,cut,counts)
                if found is not None:
                    out,cut=witness((x,y,z,u,v),found)
                    counts[3]+=1
                    if search(pool,list(k),[0]*4,edges,out,cut,counts) is not None:
                        raise ValueError(('odprta postavitev',x.hex(),p,q,k))
    return counts


def repeat(x,G,legs,items):
    L,R=axes(x,G,legs)
    for p,q,patterns in items:
        if len(L[q])*len(R[p])<len(L[p])*len(R[q]):
            p,q=q,p
            patterns=[(i,k,j,h) for i,j,k,h in patterns]
        left=sorted(L[p])
        right=sorted(R[q])
        yield [len(x),p,q,len(patterns),len(left),len(right),len(right),
               *one(x,left,right,p,q,patterns)]
