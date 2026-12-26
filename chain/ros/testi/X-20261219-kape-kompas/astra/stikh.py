"""Zahteva za vsak bližnji H pri 262. Glej STIKH.md."""
import json
from itertools import permutations
from math import comb
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve
from pas85 import before,center262
from sidro import marks
from vrh265 import v as hist
from functools import lru_cache

E=(101,101,60)
F=(101,100,61)
H=(100,100,62)


def restore(a,prices):
    # Vsak šestčlanski podizbor prvotnih izbrisov da veljaven histogram.
    check(a==100 and all(type(x)==int for x in prices))
    F=hist.vf(106,'hill','hist',prices)
    @lru_cache(None)
    def adjustment(x,i):
        sp=min(x)<=22
        c,r=(22,45) if sp else (40,36)
        d,e,f=c-x[i],r-x[(i+1)%3],r-x[(i+2)%3]
        check(min(d,e,f)>=0 and d+e+f==112-a)
        n=val=0
        for g in range(d+1):
            for j in range(e+1):
                k=6-g-j
                if not 0<=k<=f:continue
                q=comb(d,g)*comb(e,j)*comb(f,k)
                n+=q
                val+=q*F[int(sp),c-g,r-min(j,k),r-max(j,k)]
        check(n==comb(112-a,6))
        return val
    return adjustment

def allow(x,y,z,k):
    for i in R:
        q=x[i],y[(i+k)%3],z[(i-k)%3]
        n=sum(q)
        if n>=100 and not v.ordinary(n,q):return False
    return True


def branch(row,B):
    l,count,w,f,u,lim=row
    t=H
    k='M'
    check(type(lim)==int and lim>=0 and (l=='D' or not lim))
    check(l=='M' or not f)
    mark=marks(t,u) if u else None
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(flag==(l=='M'))
    X,Y,Z=v.full_rows(t,k,l)
    adjust=restore(100,f) if f else lambda x,i:0
    U=[[0]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in B:continue
        for i,j,_ in permutations(p):U[i][j]=1+int(flag and p in (E,F))
    choose=sieve(Z,0,True)
    num=0
    peak=None
    for sp in (0,1):
        ys=[]
        for y in Y:
            sy=int(flag and min(y)<=22)
            val=cost(1,y,sp,sy)+lim*(17-364*sum(j>=41 for j in y))
            ys.append((y,sy,val,(y[1]-y[2])%3))
        zs=[[(z,cost(2,z,sp,sy),(z[1]-z[2])%3) for z in Z] for sy in range(2)]
        for x in X:
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            cx=[cost(0,x,sp,sy)+adjust(x,0) for sy in range(2)]
            dx=(s-u)%3
            d0,d1,d2=coefs(x,sp)
            for y,sy,py,dy in ys:
                zz=zs[sy]
                alive=choose(x,y,sp)
                if not alive:continue
                p,q,h=y
                c0,c1,c2=d0*p+d1*h+d2*q,d0*h+d1*q+d2*p,d0*q+d1*p+d2*h
                base=cx[sy]+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h,r+h,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=zz[bit.bit_length()-1]
                    l0,g,f=z
                    t0,t1,t2=U[rp+l0][sq+g],U[rq+f][sh+l0],U[rh+g][sp0+f]
                    if not (t0 and t1 and t2):continue
                    if t0==2 and not allow(x,y,z,0):continue
                    if t1==2 and not allow(x,y,z,1):continue
                    if t2==2 and not allow(x,y,z,2):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    if mark:val+=mark(x,y,z,sp,0,dx,dy,dz)
                    num+=1
                    if val>=0:raise ValueError((t,k,l,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and num>0,(num,count))
    print(t,k,l,'mrež',num,'maksimum',peak,flush=True)
    return num,peak


def verify():
    bad=before(center262.verify())
    check(not bad.intersection({E,F,H}) and len(bad)==156)
    data=json.loads((ROOT/'stikh.json').read_text('ascii'))
    check([r[0] for r in data]==['M','D'])
    out=[branch(row,bad) for row in data]
    print('Mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('M,M odpade. V M,D je v Y najmanj',17+1,'nivojev 41+.')
    m0=17
    a,b=divmod(m0*41,100)
    low=(100-b)*comb(a,2)+b*comb(a+1,2)
    high=15*comb(m0,2)
    check(low>high)
    print('Pri',m0,'nivojih 41 je vsota presekov vsaj',low,'pri stikih do 15 pa največ',high)
    extra=(low-high+4)//5
    print('Ob HIST100 vsak H z bližnjim rezom zahteva v oddaljeni 100 vsaj',extra,'parov 41/41 s stikom 16+.')


if __name__=='__main__':
    verify()
