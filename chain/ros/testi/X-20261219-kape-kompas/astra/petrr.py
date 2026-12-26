"""Cena petih mrež pri 101 v šestih razsežnostih. Glej PETRR.md."""
from pathlib import Path
import sys
import json
from itertools import combinations,product
from functools import lru_cache
from math import comb
from fractions import Fraction
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from dopolni import layouts,coefficients
from stik40_astra import forms,views
import trije263 as v
from trije263 import m,check,R

P=(40,40,21)
Q=(40,39,22)
T=(40,38,23)


def initial(w):
    a,b,c,d,e=w
    check(all(type(z)==int for z in w) and c>=0 and d>=0 and e>0)
    def score(p):
        r,s=m.entries(p,6,'')
        return a*r+b*s+c*(1-364*int(p[0]>=41))+d*(364*m.cen(p)-121*101)-e*364*int(p in (P,Q,T))
    k=max(map(score,v.rows(101,'D')))
    check(k<0)
    print('Smeri P,Q,R skupaj vsaj',Fraction(-k,e),'torej',(-k+e-1)//e)
    print('Ob težišču v kapi vsaj',(-k+243*d+e-1)//e)


@lru_cache(None)
def terms(X):
    E,_=coefficients(T,'',X,())
    check(len(E)==7)
    d=[(p[1]-p[2])%3 for p in X]
    out=list(E)
    for u in forms(T):
        i=(T[1]*u[1]+2*T[2]*u[2])%3
        h=sum(a*b for a,b in zip(u,d))%3
        p=X[i][h]
        n=T[i]
        F=121*p-40*n
        A=363*comb(p,2)-39*comb(n,2)-(n-1)*F
        y,z=X[(i+1)%3],X[(i+2)%3]
        J=121*sum(y[j]*z[(-h-j)%3] for j in R)-40*sum(y)*sum(z)
        out.extend((F,A,J))
    q=[(n-x[n*y%3])%3 for n,x,y in zip(T,X,d)]
    out.append(162-121*((2*q[1]+q[2])%3))
    return out


def h(j,a,b):
    return a if not j else (b-(j-1)*a)%3


def branch(data):
    w,gram,charge,rows,expected=data
    check(all(type(r)==int for r in w+[gram,charge]) and len(w)==35 and min(w[7:]+[gram,charge])>=0)
    chosen=set(map(tuple,rows))
    check(len(chosen)==len(rows) and all(17<=a<=19 and b>=c for a,b,c,d in chosen))
    A=set(v.rows(101,'D'))-{P,Q}
    q=(2,1,0)
    m0=v.dot(T,q)
    base=101*sum(n*k*k for n,k in zip(T,q))-m0*m0
    peak=None
    ok=skip=0
    seen=set()
    for X in layouts(T,'',A):
        V=tuple(views(X))
        rows=[tuple(map(sum,p)) for p in V]
        big=sum(max(t)>=41 for t in rows)
        if big>1:continue
        L=[i for i,t in enumerate(rows) if m.sort(t)==T]
        check(0 in L)
        W={i:tuple(T.index(p) for p in rows[i]) for i in L}
        coords=[(a,b,X[a][b]) for a in R for b in R]
        drop=False
        for i,j in combinations(L,2):
            box=[0]*4
            for a,b,n in coords:
                c=W[i][h(i,a,b)]
                d=W[j][h(j,a,b)]
                if c<2 and d<2:box[2*c+d]=n
            a,b,c,d=box
            tag=(a,max(b,c),min(b,c),d)
            if tag in chosen:drop=True;seen.add(tag)
        if drop:
            skip+=1
            continue
        total=0
        for i in L:
            U=tuple(V[i][W[i].index(j)] for j in R)
            total+=v.dot(w,terms(U))+charge*(1-121*big)
        # Diagonala enkrat v vsakem šopu, vsak mešani člen 121-krat.
        if len(L)==1:cost=base
        else:
            B=sum(n*sum(q[W[i][h(i,a,b)]] for i in L)**2 for a,b,n in coords)
            cost=121*(101*B-(len(L)*m0)**2)-120*len(L)*base
        total+=gram*cost
        if total>=0:raise ValueError((X,total))
        if peak is None or total>peak:peak=total
        ok+=1
    check(seen==chosen and ok==expected and skip>0)
    print('Mrež',ok+skip,'izbranih',skip,'ostalih',ok,'največja cena',peak)
    print('Ob odsotnosti P,Q eden od stikov R,R',sorted(chosen))


def form_limit():
    # Normalna oblika z r od nič različnimi diagonalnimi koeficienti.
    peak=0
    for r in range(6):
        for a in range(r+1):
            values=sum((sum(v[:a])-sum(v[a:]))%3 for v in product((0,1,1),repeat=r))
            peak=max(peak,values*3**(5-r)//2)
    check(peak==162)


def verify():
    form_limit()
    data=json.loads((ROOT/'petrr.json').read_text('ascii'))
    initial(data['first'])
    branch(data['RR'])


if __name__=='__main__':
    verify()
