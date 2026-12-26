"""Vse dopolnitve v izbrani normalizaciji, v Pythonu ali z zgradi40.cpp."""
from pathlib import Path
import subprocess
import sys
from itertools import combinations

sys.path.insert(0,str(Path(__file__).resolve().parent))
from stars import A,N,matrix
from meja import check
from stici import affine

D=range(81)
FULL=(1<<81)-1
BIT=tuple(1<<i for i in D)
THIRD=tuple(tuple(N[A[i][j]] for j in D) for i in D)
DIF=tuple(tuple(A[i][N[j]] for j in D) for i in D)


def group(x):
    G=list(affine(x,x))
    check(G and 17<=len(x)<=20 and len(set(x))==len(x))
    check(all(THIRD[i][j] not in x for i,j in combinations(x,2)))
    for g in G:
        check(len(set(g))==81 and {g[i] for i in x}==set(x))
        B=matrix([DIF[g[i]][g[0]] for i in (1,3,9,27)])
        check(bytes(A[g[0]][z] for z in B)==g)
    return G


def exact(x,n,G):
    a=len(x)
    b=40-a-n
    check(2<=n<=7 and n<=b<=20)
    ban=[sum(BIT[THIRD[t][w]] for w in x) for t in D]
    low=[min(min(DIF[g[t]][g[0]],DIF[g[0]][g[t]]) for g in G) for t in D]
    gap=[[sum(BIT[w] for w in D if low[DIF[y][w]]<p) for y in D] for p in D]

    def first(S):
        # Premik ene od izbranih točk v 0, po skupni afini preslikavi.
        for g in G:
            V=[g[j] for j in S]
            for t in V:
                if sorted(DIF[v][t] for v in V)<S:
                    return False
        return True

    def can(C,r):
        # Od vsake izmed disjunktnih premic izpustimo vsaj eno točko.
        excess=C.bit_count()-r
        if excess<0:
            return False
        if excess>6 or r<=3:
            return True
        while C.bit_count()>=3:
            s=C&-C
            C^=s
            T=C
            Z=THIRD[s.bit_length()-1]
            while T:
                i=T&-T
                T^=i
                z=BIT[Z[i.bit_length()-1]]
                if T&z:
                    C^=i|z
                    excess-=1
                    if excess<0:
                        return False
                    break
        return True

    def big(Y,B,S):
        r=b-len(Y)
        if not r:
            yield x+bytes(81+i for i in Y)+bytes(162+j for j in S)
            return
        if not can(B,r):
            return
        while B.bit_count()>=r:
            s=B&-B
            B^=s
            i=s.bit_length()-1
            rest=B
            for j in Y:
                rest&=~BIT[THIRD[i][j]]
            if rest.bit_count()>=r-1:
                yield from big(Y+[i],rest,S)

    def small(S,C,B):
        k=len(S)
        if 2<=k<=5 and not first(S):
            return
        if k==n:
            yield from big([],B,S)
            return
        if k==2:
            C&=~(gap[S[1]][0]|gap[S[1]][S[1]])
        while C.bit_count()>=n-k:
            s=C&-C
            C^=s
            i=s.bit_length()-1
            R=B&~ban[i]
            if R.bit_count()<b:
                continue
            rest=C if k<2 else C&~gap[S[1]][i]
            for j in S:
                rest&=~BIT[THIRD[i][j]]
            yield from small(S+[i],rest,R)

    yield from small([0],FULL-1,FULL&~ban[0])


def generate(x,c,exe=None):
    G=group(x)
    if exe is None:
        return b''.join(exact(x,c,G))
    head=[len(x),*x,len(G)]
    for g in G:
        head.extend(g)
    q=subprocess.run([exe,str(c)],input=' '.join(map(str,head)).encode('ascii'),
                     check=True,stdout=subprocess.PIPE)
    rows=q.stdout.splitlines()
    check(rows[-1].split()==[b'skupaj',str(len(rows)-1).encode('ascii')])
    caps=[]
    for r in rows[:-1]:
        y=x+bytes(map(int,r.split()))
        check(len(y)==40)
        caps.append(y)
    return b''.join(caps)
