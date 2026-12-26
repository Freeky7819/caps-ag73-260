"""Pri N=262 obrnemo veliki vrstici F,G. Vhodi v FG262.md."""
from pathlib import Path
import sys
import json
from itertools import permutations
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve
from izjema263 import profiles,extra
from pas85 import before,center262
from sidro import marks

E=(101,101,60)
F,G=(100,101,61),(99,101,62)  # v tem programu je vrstica s 101 na drugem mestu


def branch(row,B,ex):
    t,k,count,lifts,w,q41,u=row
    t=tuple(t)
    a,b,c=t
    l='D'
    check(t in (F,G) and k in ('M','B'))
    check(type(q41)==int and q41>=0 and all(type(z)==int for z in w))
    check(not u or k=='M')
    mark=marks(t,u) if u else None
    lift=[]
    if k=='B':
        check(len(w)==27 and min(w[17:])>=0)
        lift=w[9:19]
        w=w[:9]+w[19:]
    else:check(len(w)==25)
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(not flag)
    bad=B if k=='M' else B|{E}
    X,Y,Z=v.full_rows(t,k if k=='M' else 'A',l)
    if k=='B':X=ex[a]
    else:X={x:[None] for x in X}
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    choose=sieve(Z,int(k=='B'),True)
    num=cnt=0
    peak=None
    for sp in (0,1):
        ys=[(y,cost(1,y,sp,0)+q41*(1-364*int(max(y)>=41)),(y[1]-y[2])%3)
            for y in Y]
        zs=[(z,cost(2,z,sp,0),(z[1]-z[2])%3) for z in Z]
        for x,hs in X.items():
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            add=max(v.dot(lift,extra(a,x,h)) for h in hs) if lift else 0
            cx=cost(0,x,sp,0)+add
            dx=(s-u)%3
            d0,d1,d2=coefs(x,sp)
            for y,py,dy in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=zs[bit.bit_length()-1]
                    l0,g,f=z
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    if mark:val+=mark(x,y,z,sp,0,dx,dy,dz)
                    num+=1
                    cnt+=len(hs)
                    if val>=0:raise ValueError((t,k,l,x,hs,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and cnt==lifts and num>0,(num,count,cnt,lifts))
    print(t,k,l,'mrež',num,'dvigov',cnt,'maksimum',peak,flush=True)
    return num,cnt,peak


def verify():
    C=center262.verify()
    B=before(C)
    check(not B.intersection({E,m.sort(F),m.sort(G)}))
    data=json.loads((ROOT/'fg262.json').read_text('ascii'))
    jobs={(t,k) for k in ('M','B') for t in (F,G)}
    check(len(data)==len(jobs) and {(tuple(t),k) for t,k,*_ in data}==jobs)
    ex={n:profiles(n) for n in (100,99)}
    out=[branch(row,B,ex) for row in data]
    print('Mrež',sum(q[0] for q in out),'dvigov',sum(q[1] for q in out),'maksimum',max(q[2] for q in out))
    print('Ob POGOJ100 in PRVI101 pri F in G manjši od obeh velikih rezov ni vsebovan v 112-kapi.')
    print('Ob odsotnosti E sta pri vseh F in G oba velika reza oddaljena.')


if __name__=='__main__':
    verify()
