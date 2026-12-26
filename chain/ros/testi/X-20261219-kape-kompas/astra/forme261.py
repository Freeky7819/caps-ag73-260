"""Cene s kvadratnimi formami, enim skupnim sidrom in razcepom po rangu U,V."""
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check,one,m
from energija261 import diagonal,lower
from devet261 import lower4
from vrh3_261 import addcost

R=range(3)
COEFF=[x for x in product(R,repeat=3) if any(x) and next(u for u in x if u)==1]


@lru_cache(None)
def energy(r,d,h,n):
    if (r,d)==(4,0):return lower4(n)
    if (r,d)==(2,1):
        for k in range(10):
            check(k*k+2*(2*(k%3!=0)+3*(k==3))>=4*k)
        return n*(324-n)//2
    return lower(r,d,h,n)


@lru_cache(None)
def types(t):
    out=[]
    for r in range(7):
        for d in range(1+int(r>0)):
            v=[u for x,u in diagonal(r,d)]
            m0=3**(6-r)
            h,j=v.count(0)*m0+(m0-1)//2,v.count(1)*m0
            out.append((h,j,364,*(energy(r,d,h,n) for n in t)))
    check(len(out)==13)
    return out


def fields(t,table):
    a,b,c=t
    check((b%3,c%3)!=(0,0))
    for rec in table:
        check(len(rec)==7 and all(type(w)==int for w in rec) and 0<=rec[0]<13 and min(rec[4:])>=0)
        low=min(sum(i*j for i,j in zip(rec[1:],row,strict=True)) for row in types(t))
        check(low>=0,(rec[0],low))
        print('  Forma',COEFF[rec[0]],'minimum',low,flush=True)

    @lru_cache(None)
    def weight(qx,qy,qz):
        d=e=f=g=0
        for i,u,v,w,l,j,k in table:
            r,s,h=COEFF[i]
            q=(r*qx+s*qy+h*qz)%3
            d+=w
            if q==1:d+=v
            if q==0:
                d+=u
                e+=l
                f+=j
                g+=k
        return d,e,f,g

    def value(x,y,z,dy,dz):
        h=(b*dy if b%3 else -c*dz)%3
        total,e,f,g=weight((a-x[0])%3,(b-y[h])%3,(c-z[-h])%3)
        if e:total+=e*m.vh(x)[0]
        if f:total+=f*m.vh(y)[0]
        if g:total+=g*m.vh(z)[0]
        return total
    return value


def rank(t,k,extra):
    a,b,c=t
    check(type(k)==int and -1<=k<=4 and (b%3 or c%3))
    zero=(0,1) if k==-1 else () if k==4 else (k,)
    nz=[] if k==-1 else [i for i in range(4) if i!=k]
    names={'=n'+str(i) for i in nz}
    if k==4:names.add('=nn')
    check(set(extra)<=names and all(type(w)==int for w in extra.values()))

    def code(r,u,w):
        s=(c*u+b*w)%3
        return r,s,(r+s)%3,(r-s)%3

    def keep(r,u,w):
        v=code(r,u,w)
        return all(not v[i] for i in zero)

    @lru_cache(None)
    def value(r,u,w):
        v=code(r,u,w)
        y=sum(extra.get('=n'+str(i),0)*(364*(v[i]==0)-121) for i in nz)
        return y+extra.get('=nn',0)*(364*(v[:2]==(0,0))-40)
    return keep,value


def evaluate(rec,bad,k=None):
    row,ext,f,table,linear=rec
    t=tuple(row[0])
    a,b,c=t
    check(not f or row[1]=='M')
    check(not table or row[2] in ('D','A'))
    mode='ma' if 'ma' in ext else 'smal' if 'smal' in ext else ''
    if mode:check(b==98 and row[2]=='D')
    # Zgornji ceni za projekcijo Y se pojavita pri dveh vejah ranga.
    ex=ext.copy()
    thr=[(i,ex.pop('ku1.'+str(i))) for i in (3,5) if 'ku1.'+str(i) in ex]
    if thr:check(t==(102,97,62) and all(type(w)==int and w>=0 for i,w in thr))
    base=addcost(t,ex,f,mode)
    form=fields(t,table) if table else None
    if k is None:
        check(not linear)
        include=linearprice=None
    else:
        include,linearprice=rank(t,k,linear)
    def val(x,y,z,sp,dx,dy,dz):
        v=base(x,y,z,sp,dx,dy,dz)
        if form:v+=form(x,y,z,dy,dz)
        if linearprice:v+=linearprice(dx,dy,dz)
        if thr:
            s=(c*dy+b*dz)%3
            for i,w in thr:
                L=364*((dx+(i%3)*s)%3==0)*(m.vh(y)[0]-b)+121*b-b*(243-b)//2
                v+=w*(45*243-L)
        return v
    return one(row,bad,bonus=val,include=include)
