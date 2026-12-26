"""Splošne prepovedi pri 261 točkah. Vhodi geometrije in stroškov so v VRH261.md."""
from pathlib import Path
import json
import sys
from itertools import permutations
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import trije263 as v
from trije263 import check,m,R
from razsiritev import expensive
from sidro import marks

ALL=m.profiles(261,112)


def gap(t):
    a,b,c=t
    # Pri b=98 tu preverjamo samo primer vsebovanosti.
    check(b>=98)
    x=112-a+(a<104)
    y=112-b+(99<=b<104)
    d=x+y
    check(c>27)
    return d<=16 or (d<=21 and c>22+expensive(d,max(x,y),5))


def both():
    B={t for t in ALL if t[1]>=101 and gap(t)}
    check(len(B)==73)
    check({t for t in ALL if t[1]>=101}-B=={
        (101,101,59),(102,101,58),(102,102,57),(103,101,57),(103,102,56)})
    return B


def sieve(Z):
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
                e=int(not fixed)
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


def supplement(t,extra,f):
    from lega import options
    check(t==(108,99,54))
    X=v.rows(108,'M')
    check(len(X)==len(f)==18 and all(type(z)==int for z in f))
    F=dict(zip(X,f,strict=True))
    H=options(108)
    check(len(H)==36)
    for row in H:
        check(sum(row.values())==364 and sum(F[x[1:]]*n for x,n in row.items())>=0)
    keys=[(1,15),(2,4),(2,5),(2,10),(2,13),(2,14),(2,16)]
    check(set(extra)=={'kl%d.%d'%p for p in keys})
    check(all(type(z)==int and z>=0 for z in extra.values()))
    print('Cena na vseh',len(H),'histogramih in',len(keys),'projekcijah.')

    @lru_cache(None)
    def row(j,q,r,s,d):
        n=t[j]
        V=m.vh(q)[0]
        val=0
        for i,k in keys:
            if j!=i:continue
            u=(r*(k//9)+s*(k//3%3)+d*(k%3))%3
            val+=extra['kl%d.%d'%(i,k)]*(364*(u==0)*(V-n)+121*n-n*(243-n)//2)
        return val

    def bonus(x,y,z,r,s,d):
        return F[x]+row(1,y,r,s,d)+row(2,z,r,s,d)
    return bonus


def one(record,bad):
    raw,l,size,w,u=record[:5]
    check(len(record) in (5,7))
    t=tuple(raw)
    a,b,c=t
    check(t in ALL and a>=104 and t not in bad and type(size)==int and size>0)
    check(l=='A' or (l=='D' and 98<=b<=100 and gap(t)))
    bonus=supplement(t,*record[5:]) if len(record)==7 else None
    add=marks(t,u) if u else None
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    choose=sieve(Z)
    T=[[False]*113 for _ in range(113)]
    for p in ALL:
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0),(y[1]-y[2])%3) for y in Y]
        zs=[(z,cost(2,z,sp,0),(z[1]-z[2])%3) for z in Z]
        for x in xs:
            r,s,h=x
            dx=(s-h)%3
            cx=cost(0,x,sp,0)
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
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    if bonus:val+=bonus(x,y,z,dx,dy,dz)
                    valid+=1
                    if val>=0:raise ValueError((t,l,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,size,valid))
    print(t,l,'mreže',valid,'maksimum',peak,flush=True)
    return t,peak


def verify():
    data=json.loads((ROOT/'vrh261.json').read_bytes())
    B=both()
    print('Po razmiku',len(B))
    counts=[]
    peaks=[]
    for step,records in enumerate(data['levels'],1):
        new=set()
        for row in records:
            t,peak=one(row,B)
            check(t not in new)
            new.add(t)
            peaks.append(peak)
            counts.append(row[2])
        B.update(new)
        print('Korak',step,'novih',len(new),'skupaj',len(B),flush=True)
    check(sorted(B,reverse=True)==list(map(tuple,data['forbidden'])))
    check(B=={t for t in ALL for a,b,c in [t] if
              (a>=109 and b>=95) or (a>=108 and b>=99) or
              (a>=104 and b>=101) or b>=103})
    C=set(m.critical(261,112,7,ALL))-{(105,96,60),(101,97,63),(99,98,64)}
    check(len(C)==136 and min(C)==(99,99,63))
    print('Cen',len(peaks),'mrež',sum(counts),'maksimum',max(peaks))
    print('Splošnih prepovedi',len(B),'od tega znotraj C',len(B&C))
    print('Preostane v C',len(C-B),'največji še možen profil iz C',max(C-B))
    print('Po dodatni izločitvi prvega K ob DVA_PARA ostane',len(C-B-{min(C)}))
    return B


if __name__=='__main__':
    verify()
