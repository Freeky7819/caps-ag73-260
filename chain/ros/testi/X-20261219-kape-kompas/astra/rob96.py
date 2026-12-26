"""Pri N=262 in brez E odpade (102,96,64). Glej ROB96.md."""
import sys
import json
from itertools import permutations
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import earlier,v,check,R,m,sieve,marks,center262,rank,ranks,form_price
from pas85 import before
from pas103 import T102,E
T=T102[1]


def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext,d,rev,lim=row
    t=tuple(raw)
    a,b,c=t
    check(t==T and l=='A' and mode=='all')
    nz=rank(tag)[1]
    check(all(type(q)==int and q>=0 for q in ext+d+rev))
    check(type(lim)==int and lim>=0 and (tag not in (-1,1) or not lim))
    check(len(rev)==len(d)==3*len(nz))
    form=form_price(t,tag,ext) if ext else None
    check(size>0)
    w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    F=earlier.restore(a,f)
    adjust=lambda x:F(x,0)
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    @lru_cache(None)
    def extra(j,p,r,h):
        n=t[j]
        V=m.vh(p)[0]
        val=0
        for i,idx in enumerate(nz):
            k=(r,h,(r+h)%3,(r-h)%3)[idx]
            lo,hi=d[3*i+j],rev[3*i+j]
            if not (lo or hi):continue
            u=364*(k==0)
            price=u*V-n*(243-n)//2-n*(u-121)
            val+=lo*price+hi*(243*(n//2)-price)
        return val
    choose=sieve(Z,0,True)
    pov=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for r,s,_ in permutations(p):pov[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0)+lim*(2-364*int(sorted(y)[1]>=42)),(y[1]-y[2])%3) for y in Y]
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
                    if not (pov[rp+l0][sq+p0] and pov[rq+g][su+l0] and pov[ru+p0][sp0+g]):continue
                    val=base+pz+c0*l0+c1*p0+c2*g
                    if tag is not None:
                        bonus=qp(sp,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if form:val+=form(x,y,z,dx,dy,dz)
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    valid+=1
                    h=(c*dy+b*dz)%3
                    val+=extra(0,x,dx,h)+extra(1,y,dx,h)+extra(2,z,dx,h)
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    bad=before(center262.verify())|{E}
    check(T not in bad and T==(102,96,64))
    rows=json.loads((ROOT/'rob96.json').read_text('ascii'))
    check(len(rows)==6 and {r[2] for r in rows}==set(range(-1,5)))
    out=[price(r,bad) for r in rows]
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob PAS103, OSEM96 in odsotnosti E odpade',T)


if __name__=='__main__':
    verify()
