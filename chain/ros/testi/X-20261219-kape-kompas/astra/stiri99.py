"""Pri N=262 in G iz iste četverice vrnemo po eno točko. Vhodi v STIRI99.md."""
from pathlib import Path
import sys
import json
from itertools import permutations
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve
from pas85 import before,center262
from hist100 import profiles,triple_check

T=(99,101,62)


def norm(x,h):
    r,s,t=x
    if s<t or (s==t and h==2):return (r,t,s),(-h)%3
    return tuple(x),h


def extend(f):
    A=profiles(99)
    keys=sorted(profiles(100))
    P=profiles(103)
    check(len(keys)==87)
    # Obstoječi overitelj preverja štiri cene hkrati. Zadošča prva.
    zeros=[0]*len(keys)
    triple_check(keys,[f,zeros,zeros,zeros])
    tab=dict(zip(keys,f,strict=True))
    out={}
    count=0
    for x,hs in A.items():
        for h in hs:
            for i in range(5):
                for j in range(5-i):
                    d=(i,j,4-i-j)
                    y,h0=norm([a+b for a,b in zip(x,d)],h)
                    if h0 not in P.get(y,()):continue
                    p=0
                    for a in R:
                        if not d[a]:continue
                        key,_=norm([n+(a==u) for u,n in enumerate(x)],h)
                        p+=d[a]*tab[key]
                    if x not in out or p>out[x]:out[x]=p
                    count+=1
    print('Različnih X',len(out),'označenih možnosti',count,flush=True)
    return out


def verify():
    bad=before(center262.verify())
    check(m.sort(T) not in bad)
    count,w,q41,f=json.loads((ROOT/'stiri99.json').read_text('ascii'))
    check(type(q41)==int and q41>=0)
    prices=extend(f)
    t=T
    cost,coefs,flag=v.params(t,'B','D',w,[])
    check(not flag)
    _,Y,Z=v.full_rows(t,'A','D')
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    choose=sieve(Z,1,True)
    num=0
    peak=None
    for sp in (0,1):
        ys=[(y,cost(1,y,sp,0)+q41*(1-364*int(max(y)>=41)))
            for y in Y]
        zs=[(z,cost(2,z,sp,0)) for z in Z]
        for x,price in prices.items():
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            cx=cost(0,x,sp,0)+price
            d0,d1,d2=coefs(x,sp)
            for y,py in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=zs[bit.bit_length()-1]
                    l0,g,f=z
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    num+=1
                    if val>=0:raise ValueError((t,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and num>0)
    print(t,'B,D mrež',num,'maksimum',peak,flush=True)
    print('Ob PRVI101 in FG262 je pri vsakem G rez z 99 točkami oddaljen.')
    print('Ob dodatnem SEST99 z DVA_PARA sta pri vsakem G oba velika reza oddaljena.')


if __name__=='__main__':
    verify()
