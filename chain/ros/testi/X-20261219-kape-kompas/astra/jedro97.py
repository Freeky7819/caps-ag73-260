"""Skupna smer vsote v X in opazovanje na jedru. Glej JEDRO97.md."""
import sys
import json
from itertools import permutations
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import earlier,v,check,R,m,sieve,marks,quadbound,center262,ranks,form_price
from vez98 import previous

T=(103,97,62)


def bans(C):
    B=previous(C)|{(102,98,62),(104,95,63),(106,94,62)}
    check(len(B)==138 and T in C and T not in B)
    return B


def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext,by,bz=row
    t=tuple(raw)
    a,b,c=t
    check(t==T and l=='A' and mode==('en' if tag==4 else 'all'))
    check(all(type(q)==int and q>=0 for q in ext+[by,bz]))
    check(tag==1 or (by==bz==0))
    check(size>0)
    bonus_form=form_price(t,tag,ext) if ext else None
    w,qp=ranks(t,w,tag)
    add=marks(t,u) if u else None
    F=earlier.restore(a,f)
    adjust=lambda x:F(x,0)
    cost,coefs,flag=v.params(t,'M',l,w,[])
    check(not flag)
    X,Y,Z=v.full_rows(t,'M',l)
    if mode=='en':
        Y=[y for y in Y if sorted(y)[1]<=41]
    choose=sieve(Z,0,True)
    pov=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for r,s,_ in permutations(p):pov[r][s]=True
    valid=0
    peak=None
    for sp in (0,1):
        xs=[x for x in X if int(x[0]<=22)==sp]
        ys=[(y,cost(1,y,sp,0),(y[1]-y[2])%3) for y in Y]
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
                    if by and dx==0:val+=by*364*m.vh(y)[0]
                    if bz and dx==0:val+=bz*364*m.vh(z)[0]
                    val-=by*(b*(243-b)//2)+bz*(c*(243-c)//2)
                    val-=(by*b+bz*c)*(364*(dx==0)-121)
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    C=center262.verify()
    check(quadbound(6)==486)
    B=bans(C)
    rows=json.loads((ROOT/'jedro97.json').read_text('ascii'))
    check(len(rows)==6 and {r[2] for r in rows}==set(range(-1,5)))
    out=[price(r,B) for r in rows]
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print(T,'zahteva neodvisna U,V in v Y dva vzporedna nivoja z vsaj 42 točkami.')


if __name__=='__main__':
    verify()
