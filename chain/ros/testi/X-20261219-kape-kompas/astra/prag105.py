"""Ob navedenem pragu v C ne more nastopiti (105,96,60). Glej PRAG105.md."""
from pathlib import Path
from functools import lru_cache
from itertools import permutations
import sys
import json

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh261 import sieve,ALL,m,v,check,marks


def first():
    C=set(m.critical(261,112,7,ALL))-{(105,96,60),(101,97,63),(99,98,64)}
    check(len(C)==136 and C==set(map(tuple,json.loads((ROOT/'mod9_261.json').read_bytes())['keep'])))
    return C


def projection(t,f):
    # Tri vsote točk v skupnem 6-prostoru. Vse velikosti so deljive s tri.
    check(all(n%3==0 for n in t))
    use=[]
    for j in range(3):
        part=[]
        for k in range(1,27):
            key='kl%d.%d'%(j,k)
            if key in f:part.append((k,f[key]))
        use.append(part)
    check(sum(map(len,use))==len(f) and all(type(z)==int and z>=0 for z in f.values()))

    @lru_cache(None)
    def row(j,q,r,s,d):
        n=t[j]
        V=m.vh(q)[0]
        return sum(w*(364*((k//9*r+k//3%3*s+k%3*d)%3==0)*(V-n)+121*n-n*(243-n)//2)
                   for k,w in use[j])

    def add(x,y,z,r,s,d):
        return sum(row(j,q,r,s,d) for j,q in enumerate((x,y,z)) if use[j])
    return add


def one(record,bad):
    raw,l,size,w,u,f,tail=record
    t=tuple(raw)
    check(t==(105,96,60) and t not in bad and type(size)==int and size>0)
    check(l=='A' and tail==[])
    bonus=projection(t,f)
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
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    p=tuple(data['threshold'])
    check(p==(102,99,60) and p in C)
    bad={q for q in C if q>p}
    print('Prag',p,'v C ostane',len(C-bad),'prepovedi',len(bad))
    print('Uporabljenih projekcij',len(data['record'][5]))
    t,peak=one(data['record'],bad)
    larger=min(q for q in C if q>p)
    print('Ob',t,'mora nastopiti profil iz C vsaj',larger)
    return t,larger


if __name__=='__main__':
    verify()
