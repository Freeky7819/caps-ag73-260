"""Pri N=262 in brez E,F morata biti pri H obe kapi oddaljeni. Glej HG262.md."""
from pathlib import Path
import sys
import json
from itertools import permutations
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

import bb262,h262
from vrh263 import v,check,R,m,sieve
from izjema263 import profiles,extra
from pas85 import before,center262

H=(100,100,62)
E,F=(101,101,60),(101,100,61)


def branch(row,bad,ex):
    t,k,l,count,lifts,w=row
    t=tuple(t)
    a,b,c=t
    check(t==H and k in ('M','B') and l in ('D','M','B0'))
    if l=='D':
        cost,coefs,lift=h262.prices(t,k,l,w)
        flag=False
        def addedY(y):return 0
    else:
        cost,coefs,flag,lift,addedY=bb262.prices(t,k,l,w)
    X,Y,Z=v.full_rows(t,k if k=='M' else 'A',l)
    if k=='B':X=ex
    else:X={x:[None] for x in X}
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    choose=sieve(Z,int(k=='B'),True)
    num=cnt=0
    peak=None
    for sp in (0,1):
        ys=[(y,int(flag and min(y)<=22)) for y in Y]
        ys=[(y,sy,cost(1,y,sp,sy)+addedY(y)) for y,sy in ys]
        zs=[[(z,cost(2,z,sp,sy)) for z in Z] for sy in range(2)]
        for x,hs in X.items():
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            add=max(v.dot(lift,extra(a,x,h)) for h in hs) if lift else 0
            cx=[cost(0,x,sp,sy)+add for sy in range(2)]
            d0,d1,d2=coefs(x,sp)
            for y,sy,py in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                vv=zs[sy]
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx[sy]+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz=vv[bit.bit_length()-1]
                    l0,g,f=z
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    num+=1
                    cnt+=len(hs)
                    if val>=0:raise ValueError((t,k,l,x,hs,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and cnt==lifts and num>0,(num,count,cnt,lifts))
    print(t,k,l,'mrež',num,'dvigov',cnt,'maksimum',peak,flush=True)
    return num,cnt,peak


def verify():
    C=center262.verify()
    bad=before(C)|{E,F}
    check(len(bad)==158 and not bad.intersection({(101,99,62),(101,98,63),H}))
    data=json.loads((ROOT/'hg262.json').read_text('ascii'))
    jobs={(H,k,l) for k in ('M','B') for l in ('M','B0','D')
          if (k,l)!=('B','M')}
    check(len(data)==len(jobs) and {(tuple(t),k,l) for t,k,l,*_ in data}==jobs)
    ex=profiles(100)
    out=[branch(row,bad,ex) for row in data]
    print('Mrež',sum(q[0] for q in out),'dvigov',sum(q[1] for q in out),'maksimum',max(q[2] for q in out))
    print('Ob odsotnosti E,F sta pri vsakem H oba velika reza oddaljena.')
    print('Ob PRVI_L, PRVI_H in predhodnih vhodih je obvezen vsaj eden od E,F,G.')


if __name__=='__main__':
    verify()
