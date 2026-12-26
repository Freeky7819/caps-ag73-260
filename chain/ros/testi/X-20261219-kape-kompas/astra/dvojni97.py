"""Dve smeri v Y. Vhodi v DVOJNI97.md."""
import sys
import json
from itertools import permutations
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import earlier,v,check,R,m,sieve,marks,quadbound,center262,ranks,form_price
from vez98 import previous

T=(103,97,62)


from plast94 import blocked,target


def geometry():
    # Za oba velika nivoja posamezne smeri uporabimo zgolj zgornjo mejo
    # števila točk na dveh vzporednih nivojih 4D.
    for a in range(42,46):
        dom=[p for p in m.profiles(a,20) if m.fits5(p,'any')]
        check(dom and max(p[0]+p[1] for p in dom)==36)
    D=[p for p in m.profiles(97,45) if p[1]>=42]
    compatible=[(p,q) for p in D for q in D if sum(p[:2])+sum(q[:2])<=97+72]
    check(len(compatible)==3)
    print('Možni pari dveh smeri z drugim nivojem 42+',compatible)


def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext,d,weight=row
    t=tuple(raw)
    a,b,c=t
    check(t==T and l=='A' and tag==4 and mode in ('few','many'))
    check(all(type(q)==int and q>=0 for q in ext+d+weight))
    check(len(ext)==26 and len(d)==15 and len(weight)==3 and weight[1:]==[0,0] and d[12:]==[0]*3)
    check(size>0)
    bonus_form=form_price(t,tag,ext) if ext else None
    w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    F=earlier.restore(a,f)
    adjust=lambda x:F(x,0)
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    if mode=='many':
        Y=[y for y in Y if sorted(y)[1]<=41 or sorted(y)[1]==42 and max(y)<=43]
    def ypay(y):
        high=int(sorted(y)[1]>=42)
        if mode=='few':
            check(weight[1:]==[0,0])
            return weight[0]*(3-364*high)
        return weight[0]*(1-364*high*(max(y)>=43))
    from functools import lru_cache
    @lru_cache(None)
    def extra(j,p,r,h):
        n=t[j]
        V=m.vh(p)[0]
        val=0
        for i,k in enumerate((r,h,(r+h)%3,(r-h)%3)):
            if not d[3*i+j]:continue
            u=364*(k==0)
            val+=d[3*i+j]*(u*V-n*(243-n)//2-n*(u-121))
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
                    if not (pov[rp+l0][sq+p0] and pov[rq+g][su+l0] and pov[ru+p0][sp0+g]):continue
                    val=base+pz+c0*l0+c1*p0+c2*g
                    if tag is not None:
                        bonus=qp(sp,dx,dy,dz)
                        if bonus is None:continue
                        val+=bonus
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    if bonus_form:val+=bonus_form(x,y,z,dx,dy,dz)
                    valid+=1
                    h=(c*dy+b*dz)%3
                    val+=extra(0,x,dx,h)+extra(1,y,dx,h)+extra(2,z,dx,h)
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    geometry()
    C=center262.verify()
    check(quadbound(6)==486)
    B=blocked(C)|{p for p in m.profiles(262,112) if target(p)}
    check(len(B)==155 and T not in B)
    rows=json.loads((ROOT/'dvojni97.json').read_text('ascii'))
    check(len(rows)==2 and {r[3] for r in rows}=={'few','many'})
    out=[price(r,B) for r in rows]
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob JEDRO97 in PLAST94 izločeno',T)
    print('Ostanejo',[t for t in C if t not in B|{T}])


if __name__=='__main__':
    verify()
