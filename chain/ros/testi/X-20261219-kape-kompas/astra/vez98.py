"""Trije profili pri 262, tudi (102,98,62). Glej VEZ98.md."""
from pathlib import Path
import sys
import json
from itertools import permutations, product
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import vrh263 as earlier
from vrh263 import v,check,R,m,sieve,rank,marks,limits
from vrh262 import quadbound
import center262

P=m.profiles(262,112)


def previous(C):
    B={p for p in P if p[1]>=102}|{p for p in C if p[0]>=104}
    B.update(((103,101,58),(102,101,59),(103,100,59)))
    check(len(B)==118)
    B.update(p for p in P if (p[0]>=105 and p[1]>=95) or (p[0]==104 and p[1]>=96))
    B.update(((103,99,60),(103,98,61),(102,100,60),(102,99,61)))
    check(len(B)==135)
    return B


def complete():
    from itertools import combinations
    from collections import Counter
    from blizu import A,NEG,ADD
    from lega import P,DOT
    n=Counter()
    check(len(A)==112 and len(P)==364)
    for u in P:
        for i in R:
            x={p for p in A if DOT[u][p]==i}
            hits={NEG[ADD[a][b]] for a,b in combinations(x,2)}
            check(not x&hits and x|hits=={j for j in range(729) if DOT[u][j]==i})
            n[len(x)]+=1
    check(n=={22:56,36:616,40:308,45:112})
    print('Popolni nivoji',sum(n.values()),sorted(n.items()),flush=True)


def ranks(t,w,j):
    check(t[0] in (102,103,104,105,106,107) and t[1] in range(94,102))
    start=8+int(t[1]>=99)+int(t[1]>=101)
    zero,nz=rank(j)
    ne=15+int(j==4)+len(nz)
    eq=w[15:ne]
    non=w[ne+start:]
    check(len(non)==2*(len(nz)+(j==4)) and all(type(c)==int for c in eq+non)
          and all(c>=0 for c in non))
    @lru_cache(None)
    def score(sp,r,s,d):
        h=(t[2]*s+t[1]*d)%3 if t[1]%3 or t[2]%3 else s
        U=[r,h,(r+h)%3,(r-h)%3]
        if any(U[i] for i in zero):return None
        both=int(r==h==0)
        E=[364*both-40] if j==4 else []
        L=[]
        for i in nz:
            u=int(U[i]==0)
            E.append(364*u-121)
            L.extend((364*sp*u-11,20-364*sp*u))
        if j==4:L.extend((364*sp*both-2,8-364*sp*both))
        return v.dot(eq,E)+v.dot(non,L)
    return w[:15]+w[ne:ne+start],score



from vrh107 import form_price


def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext,yz=row
    t=tuple(raw)
    a,b,c=t
    check(a in (102,103,104,105,106,107) and l==('D' if b>=98 else 'A'))
    check(mode in ('all','far','near','near1','near2') and (mode=='all' or t==(102,98,62)))
    check(type(yz)==int and yz>=0 and (not yz or mode in ('far','near1','near2')))
    check(size>0 and all(type(q)==int and q>=0 for q in ext))
    check((a,b) in ((104,95),(106,94),(102,98)))
    bonus_form=form_price(t,tag,ext) if ext else None
    w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    F=earlier.restore(a,f)
    adjust=lambda x:F(x,0)
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    if mode in ('near','near1'):Y=[y for y in Y if max(y)<=42 or min(y)<=23]
    if mode=='near2':
        Y=[y for y in Y if min(y)<=23 or
           (max(y)<=41 and min(y)>=20 and sorted(y)[1]<=37)]
    def ypay(y):
        return yz*((1-364*(max(y)>=42)) if mode=='far' else (364*(min(y)<=23)-56))
    choose=sieve(Z,0,True)
    T=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0)+ypay(y),(y[1]-y[2])%3) for y in Y]
        zs=[(z,cost(2,z,sp,0),(z[1]-z[2])%3) for z in Z]
        for x in xs:
            r,s,h=x
            dx=(s-h)%3
            cx=cost(0,x,sp,0)+adjust(x)
            d0,d1,d2=coefs(x,sp)
            for y,py,dy in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,j=y
                c0,c1,c2=d0*p+d1*j+d2*q,d0*j+d1*q+d2*p,d0*q+d1*p+d2*j
                base=cx+py
                rp,sq,rq,su,ru,sp0=r+p,s+q,r+q,s+j,r+j,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=zs[bit.bit_length()-1]
                    l0,p0,g=z
                    if not (T[rp+l0][sq+p0] and T[rq+g][su+l0] and T[ru+p0][sp0+g]):continue
                    val=base+pz+c0*l0+c1*p0+c2*g
                    if tag is not None:
                        bonus=qp(sp,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    if bonus_form:val+=bonus_form(x,y,z,dx,dy,dz)
                    valid+=1
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    complete()
    C=center262.verify()
    check(quadbound(6)==486 and quadbound(5)==162)
    rows=json.loads((ROOT/'vez98.json').read_text('ascii'))
    B=previous(C)
    T={(104,95,63),(106,94,62),(102,98,62)}
    todo={(t,g,mode) for t in T for g in range(-1,5)
          for mode in (['all'] if t[0]!=102 else ['far',{3:'near2',4:'near1'}.get(g,'near')])}
    check(len(rows)==len(todo) and {(tuple(r[0]),r[2],r[3]) for r in rows}==todo)
    check(T<=set(P)-B and T&set(C)=={(102,98,62)})
    out=[price(r,B) for r in rows]
    print('Trije profili, vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    left=[t for t in C if t not in B|T]
    print('Ob STIRI103 in ROB104 še',len(left),'možnosti za prvo smer')
    print(left)


if __name__=='__main__':
    verify()
