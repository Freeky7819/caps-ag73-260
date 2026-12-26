"""96 točk, tri smeri z drugima nivojema 42+ in enoličnost. Glej OSEM96.md."""
from pathlib import Path
import sys
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from face import DELTA,P0,faces,V,N,A,D,vec,dot
from stici import row,translate,sig,affine
from trije263 import check

ALL=tuple(product(range(3),repeat=6))
NORMALS=tuple(u for u in ALL if any(u) and next(j for j in u if j)==1)


def model(p):
    return p[:3]+((-sum(p[:3]))%3,)+p[3:]+((-sum(p[3:]))%3,)


def cap(X):
    check(len(X)==len(set(X))==96 and set(X)<=set(ALL))
    Y=set(X)
    check(all(tuple((-i-j)%3 for i,j in zip(x,y)) not in Y for x,y in combinations(X,2)))


def histogram(X):
    H=Counter()
    cuts=[]
    for u in NORMALS:
        v=[dot(u,x) for x in X]
        z=tuple(v.count(i) for i in range(3))
        p=tuple(sorted(z,reverse=True))
        H[p]+=1
        if p[1]>=42:
            check(p==(42,42,12))
            cuts.append((u,z.index(12)))
    check(sum(H.values())==364)
    return H,cuts


def four(cuts,I):
    # Dovolimo spremembo predznakov in odštejemo oznako malega nivoja.
    for s in product((1,2),repeat=3):
        F=tuple((a,cuts[i]) for i,a in zip(I,(1,)+s))
        if sum(a*z for a,(u,z) in F)%3:continue
        if all(sum(a*u[j] for a,(u,z) in F)%3==0 for j in range(6)):return F


def identify(Y,goal):
    cap(Y)
    H,cuts=histogram(Y)
    check(len(cuts)==8)
    for I in combinations(range(8),4):
        J=tuple(j for j in range(8) if j not in I)
        b,c=four(cuts,I),four(cuts,J)
        if b is None or c is None:continue
        def image(x):
            return tuple((a*(dot(u,x)-z))%3 for a,(u,z) in b+c)
        if len(set(map(image,ALL)))!=729:continue
        if set(map(image,Y))==goal:
            check(all(sum(x[j] for x in Y)%3==0 for j in range(6)))
            return H
    raise ValueError('Manjka afina preslikava v model.')


def geometry5():
    # 45-kapa in izjema 42 iz klasifikacije v MEJA.md.
    small=[]
    for X,n in ((P0,45),(DELTA,42)):
        check(len(X)==n)
        H=set()
        check(len(set(X))==len(X) and all(N[A[i][j]] not in X for i,j in combinations(X,2)))
        for u in V:
            if u>=N[u]:continue
            R=[set(),set(),set()]
            for x in X:R[dot(vec(u),vec(x))].add(x)
            R.sort(key=len)
            H.add(tuple(map(len,R)))
            check(len(R[1])+len(R[2])<=36)
            if X==P0 and len(R[0])==9:small.append(R[0])
        if X==P0:check(H=={(9,18,18),(15,15,15)})
        else:check({p for p in H if p[0]==6}=={(6,16,20),(6,18,18)})
    check(len(small)==55)
    mx=max(len(a&b) for a,b in combinations(small,2))
    check(mx<=2)
    print('V 45-kapi nivojev velikosti 9',len(small),'največji presek dveh',mx,flush=True)


def axes():
    for F in faces(DELTA):
        if len(F[2])!=6:continue
        for i in (0,1):
            yield tuple(row(F[j]) for j in (i,1-i,2))


@lru_cache(None)
def options(x):
    # Prvi nivo je predpisan. Do striga uredimo večjega od preostalih dveh.
    out=set()
    for u,v,w in axes():
        if len(x)!=len(u) or sig(x)!=sig(u):continue
        for g in affine(u,x):
            y=tuple(g[t] for t in v)
            z=tuple(g[t] for t in w)
            out.add(min((translate(y,N[t]),translate(z,t)) for t in y))
    return sorted(out)


def forbidden(Y,Z):
    return {N[A[i][j]] for i in Y for j in Z}


def fill(x,y,z,u,v):
    # x y z     Vrstici s prvim členom x in u ter stolpca z x in y sta Δ.
    # u e f     Preseka obeh malih nivojev ni.
    # v h -
    be,bf,bh=forbidden(z,v),forbidden(y,v),forbidden(z,u)
    for e0,f0 in options(u):
        for t in D:
            e=translate(e0,t)
            if set(e)&be:continue
            f=translate(f0,N[t])
            if set(f)&bf:continue
            for q,h0 in options(y):
                for w in D:
                    if translate(q,w)!=e:continue
                    h=translate(h0,N[w])
                    if set(h)&bh or forbidden(f,h)&set(x):continue
                    cells=(x,y,z,u,e,f,v,h,())
                    yield [vec(p)[:4]+(i//3,i%3) for i,B in enumerate(cells) for p in B]


def verify():
    data=json.loads((ROOT/'osem96.json').read_text('ascii'))
    X=[tuple(p) for p in data['points']]
    cap(X)
    check(set(X)=={p for p in ALL if model(p).count(0)==1})
    H,cuts=histogram(X)
    check([list(p)+[n] for p,n in sorted(H.items())]==data['hist'])
    check(len(cuts)==8)
    print('Model',len(X),'smeri 42/42',len(cuts),'histogram',sorted(H.items()),flush=True)
    geometry5()
    goal=set(map(model,X))
    pairs=Counter()
    sol=Counter()
    # Prvi rez je fiksna Δ. V skupni celici izberemo večjo od obeh velikosti.
    for x,y,z in axes():
        if len(x)<len(y):continue
        for u,v in options(x):
            check(len(u)==len(y) and len(v)==len(z)==6)
            pairs[len(x)]+=1
            for Y in fill(x,y,z,u,v):
                check(identify(Y,goal)==H)
                sol[len(x)]+=1
    print('Pari osi po velikosti preseka',sorted(pairs.items()),flush=True)
    print('Dopolnitve z afino preslikavo v model',sorted(sol.items()),flush=True)
    check([list(p) for p in sorted(pairs.items())]==data['axes'])
    check([list(p) for p in sorted(sol.items())]==data['solutions'])
    print('Pri 96 točkah so možna le števila označenih smeri do 2 ali',len(cuts))
    print('Pri vsaj treh je model do afine ekvivalence enoličen in vsota točk nič.')


if __name__=='__main__':
    verify()
