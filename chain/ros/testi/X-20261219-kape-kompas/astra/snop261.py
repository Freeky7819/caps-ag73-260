"""Skupna preverba cen za 261. Dogovori o normalizaciji so v PRAG101I.md."""
from pathlib import Path
from functools import lru_cache
from itertools import product,permutations
import sys
import json

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh261 import ALL,m,v,check,marks
from prag105 import first

R=range(3)


def sieve(Z,extra=0):
    # Sito iz vrh263. Po STIKPQR je vrsta znana že pri n=101.
    bits=[[0]*46 for i in R]
    for j,z in enumerate(Z):
        for i,k in enumerate(z):bits[i][k]|=1<<j
    prefix=[[sum(bb[:j+1]) for j in range(10)] for bb in bits]

    @lru_cache(None)
    def line(sp,i,a,other,p,h):
        whole=0
        restrictions=[]
        for u,B in enumerate(bits[h]):
            if not B:continue
            n=a+p+u
            if n>112 or (n>=101 and not m.fits6((a,p,u),'hill',False)):continue
            r,s,l=m.sort((a,p,u))
            fixed=n>=104 or (n>=98 and s>=42)
            if fixed or n>=101:
                e=extra+int(not fixed)
                if sp and i and l>23 and a>33+e:continue
                if not sp and l<=23 and a>(33 if i else 25)+e:continue
                if sp and i and a>=37+e:
                    if p>23 and u<=23:
                        d=90-other-p+e
                        check(d>=0)
                        if d<=9:B&=prefix[(h-i)%3][d]
                    if u>23 and p<=23:
                        d=90-other-u+e
                        check(d>=0)
                        if d<=9:
                            restrictions.append((B,d))
                            continue
            whole|=B
        return whole,restrictions

    def choose(x,y,sp):
        alive=-1
        for i in R:
            other=x[3-i] if sp and i else 0
            for j in R:
                h=(-i-j)%3
                B,rest=line(sp,i,x[i],other,y[j],h)
                for C,d in rest:
                    if y[(i-h)%3]<=d:B|=C
                alive&=B
                if not alive:return 0
        return alive
    return choose


def hist(n,f):
    K,H=v.tables(n)
    check(list(K)==sorted(K) and len(K)==len(f) and all(type(z)==int for z in f))
    check(len(H)=={101:36253,102:816,103:18}[n])
    low=min(sum(a*b for a,b in zip(h,f,strict=True)) for h in H)
    check(low>=0)
    print('  Histogrami',n,len(H),'minimum',low,flush=True)
    return dict(zip(K,f,strict=True))


def no_tail(t,u):
    # Pri X z dodatkom ne uporabimo cen, ki zahtevajo X v polni kapi.
    i=0
    for g,l,f in product(R,repeat=3):
        i+=6
        if (t[1]*l-t[2]*f)%3==0:
            check(not any(u[i:i+7]))
            i+=7
    check(not u or i==len(u))


def one(record,bad,bonus=None,accept=None,include=None):
    raw,k,l,size,w,u,f,h,second=record
    t=tuple(raw)
    a,b,c=t
    check(sum(t)==261 and m.sort(t) in ALL and m.sort(t) not in bad)
    # B* zahteva označeno središče in eno izjemo pri 99 ali 100.
    # Od druge vrstice ne zahtevamo histograma. Glej OBE261.md.
    small=(l=='B*')
    if small:check(b in (99,100) and not h and second)
    check(k in ('M','B') and l in ('A','M','B','B0','D','B*'))
    check(type(second)==bool and (not second or l in ('M','B','B*')))
    check(type(size)==int and size>0)
    check((not f or k=='B') and (not h or l=='B'))
    if k=='B':no_tail(t,u)
    add=marks(t,u) if u else None
    cost,coefs,flag=v.params(t,k,'B0' if small else l,w,[])
    X,Y,Z=v.full_rows(t,k,'M' if small else l)
    if small:check(not flag)
    fx=hist(a,f) if f else {}
    fy=hist(b,h) if h else {}
    if fx:check(all((int(x[0]<=22),*x) in fx for x in X))
    if fy:check(all((int(y[0]<=22),y[0],max(y[1:]),min(y[1:])) in fy for y in Y))
    choose=sieve(Z,int(k=='B'))
    other=sieve(Z,int(l in ('B','B*'))) if second else None
    T=[[False]*113 for _ in range(113)]
    for p in ALL:
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        for sj in range(1+int(flag)):
            ys=[]
            for y in Y:
                if flag and int(min(y)<=22)!=sj:continue
                val=cost(1,y,sp,sj)
                if fy:val+=fy[(int(y[0]<=22),y[0],max(y[1:]),min(y[1:]))]
                ys.append((y,val,(y[1]-y[2])%3))
            zs=[(z,cost(2,z,sp,sj),(z[1]-z[2])%3) for z in Z]
            for x in xs:
                r,s,h0=x
                dx=(s-h0)%3
                if accept is not None and not accept(x,dx):continue
                cx=cost(0,x,sp,sj)
                if fx:cx+=fx[(sp,*x)]
                d0,d1,d2=coefs(x,sp)
                for y,py,dy in ys:
                    alive=choose(x,y,sp)
                    if other:alive&=other(y,x,int(y[0]<=22))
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
                        if include and not include(dx,dy,dz):continue
                        val=base+pz+c0*l0+c1*p0+c2*g
                        if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                        if bonus:val+=bonus(x,y,z,sp,dx,dy,dz)
                        valid+=1
                        if val>=0:raise ValueError((t,k,l,x,y,z,val))
                        if peak is None or val>peak:peak=val
    check(size==valid,(t,k,l,size,valid))
    print(t,k,l,'mreže',valid,'maksimum',peak,flush=True)
    return valid,peak
