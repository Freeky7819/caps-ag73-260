"""Ostra najmanjša vrednost e za devet točk. Argument v DEVET261.md."""
from itertools import product,combinations,combinations_with_replacement
from functools import lru_cache
from pathlib import Path
import json

R=range(3)
P=list(product(R,repeat=2))
D=[(1,0),(0,1),(1,1),(1,2)]


def check(ok):
    if not ok:raise ValueError('devet')


def proj(x,y,u,v):
    return tuple((u*a+v*b)%3 for a,b in zip(x,y,strict=True))


def mt(t):
    b,d,u,v=t
    a,c=u+v,u-v
    return ((b+a)%3,(c+d)%3),((c-d)%3,(b-a)%3)


def det(x,y):
    return (x[0]*y[1]-x[1]*y[0])%3


def q(t):
    return sum(a*a for a in t)%3


def vecsum(points):
    return tuple(sum(u)%3 for u in zip(*points,strict=True))


def moments(points):
    return vecsum([(x,y,x*x,x*y,y*y) for x,y in points])


def proof():
    # Matrični model in projekcije vseh možnih razlik.
    A=list(product(R,repeat=4))
    check(len({mt(x) for x in A})==81)
    for t in A:
        x,y=mt(t)
        check(det(x,y)==q(t))
        if any(t):
            zeros=sum(proj(x,y,*d)==(0,0) for d in D)
            check(zeros==int(q(t)==0))
    check(moments(P)==(0,)*5)
    for a,b,c in A2():
        check(sum((a*u*u+b*u*v+c*v*v)%3==0 for u,v in D)<=2)
    pairs=list(combinations_with_replacement(P,2))
    check(len({moments(p) for p in pairs})==len(pairs)==45)
    # Ko so vse štiri projekcije bijektivne.
    for d in D:
        for B in combinations(P,3):
            if all(det(d,proj(x,y,1,2)) for x,y in combinations(B,2)):
                check(det(d,vecsum(B))==0)
    for s in product((1,2),repeat=4):
        check(any(vecsum([(w*x,w*y) for w,(x,y) in zip(s,D,strict=True)])))
    # Dodatna računska kontrola: vsaka zbirka z e<=2 ima vsaj dve
    # bijekciji. Dve zadostujeta za obliko (x,f(x)), kjer je f bijekcija.
    # Odštejemo f(0) in pregledamo le permutacije, ki dajo kapo.
    cnt=0
    best=100
    thirds=[[P.index(proj(x,y,2,2)) for y in P] for x in P]
    lines=[(i,j,thirds[i][j]) for i,j in combinations(range(9),2) if thirds[i][j]>j]
    check(len(lines)==12)
    singular=[[sum(proj(x,y,*d)==(0,0) for d in D) for y in P] for x in P]
    diff=[[P.index(proj(x,y,1,2)) for y in P] for x in P]
    from itertools import permutations
    for p in permutations(range(1,9)):
        f=(0,)+p
        if any(thirds[f[i]][f[j]]==f[k] for i,j,k in lines):continue
        cnt+=1
        e=sum(singular[diff[i][j]][diff[f[i]][f[j]]] for i,j in combinations(range(9),2))
        best=min(best,e)
    check(cnt==9216 and best==6)
    return cnt,best


def A2():
    return (p for p in product(R,repeat=3) if any(p))


def witness(data):
    T=list(map(tuple,data))
    check(len(T)==len(set(T))==9)
    check(all(len(t)==4 and all(type(u)==int and u in R for u in t) for t in T))
    for x,y in combinations(T,2):
        check(proj(x,y,2,2) not in T)
    h=[sum(mt(x)!=mt(y) and proj(*mt(x),*d)==proj(*mt(y),*d)
           for x,y in combinations(T,2)) for d in D]
    e=sum(q(proj(x,y,1,2))==0 for x,y in combinations(T,2))
    check(e==sum(h)==3)
    print('Kapa',len(T),'pari po projekcijah',h,'skupaj',e)
    return e


@lru_cache(None)
def lower4(n,bonus=54):
    # Devet vlaken v F₃⁴. Pri k=9 je e>=3. Dovolimo tudi k>20.
    check(0<=n<=112 and bonus in (36,54))
    dp=[0]+[10**9]*n
    for _ in range(9):
        nxt=[]
        for i in range(n+1):
            nxt.append(min(dp[i-k]+k*k+4*(k%9)*(9-k%9)+bonus*(k==9)
                           for k in range(min(i,81)+1)))
        dp=nxt
    check((9*dp[n]-n*n)%2==0)
    return (9*dp[n]-n*n)//2


def verify():
    e=witness(json.loads(Path(__file__).with_suffix('.json').read_bytes()))
    cnt,best=proof()
    print('Dve bijekciji, normirane permutacije s kapo',cnt,'najmanj parov',best)
    print('Najmanjše število singularnih parov pri devetih točkah',e)
    print('n L pri +36 L pri +54')
    for n in list(range(55,65))+list(range(95,107)):
        print(n,lower4(n,36),lower4(n))
    return e


if __name__=='__main__':
    verify()
