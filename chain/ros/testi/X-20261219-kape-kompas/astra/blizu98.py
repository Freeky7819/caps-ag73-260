"""Pri 262 in profilu L=(101,98,63). Vhodi v BLIZU98.md."""
from pathlib import Path
from itertools import permutations
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import earlier,v,check,R,m,sieve,marks,center262
from pas85 import before

T=(101,98,63)
E=(101,101,60)
MODES=('B,D','B,izjemi','M,M','M,1','M,2','M,D brez E','M,D do praga')


def yrows(e):
    # Središče Y je označeno, stranskih števcev ni dovoljeno urediti.
    out=[]
    for i in range(46):
        for j in range(46):
            k=98-i-j
            if not 0<=k<=45 or 98-max(i,j,k)-min(i,j,k)>41:continue
            base=(22,45,45) if i<=23 else (40,36,36)
            if sum(max(0,z-r) for z,r in zip((i,j,k),base))<=e-1:
                out.append((i,j,k))
    return out


def allowed(y):
    r,q,p=m.sort(y)
    return q<=41 and (p<=23 or (r<=41 and q<=37 and p>=20))


def branch(row,B,limit):
    j,count,w,d,f,u=row
    a,b,c=T
    k='B' if j<2 else 'M'
    l=('D','A','M','A','A','D','D')[j]
    check(len(d)==(1,1,2,5,5,1,2)[j] and all(type(z)==int for z in d))
    check(not u or k=='M')
    mark=marks(T,u) if u else None
    if j in (3,4):check(min(d[3:])>=0)
    else:check(d[0]>=0 and (j!=6 or d[1]>=0))
    cost,coefs,flag=v.params(T,k,l,w,f if k=='B' else [])
    check(not flag)
    adjust=earlier.restore(a,f) if k=='M' else lambda x,h:0
    X,Y,Z=v.full_rows(T,k,l)
    if j==1:Y=[y for y in Y if allowed(y)]
    if j in (3,4):Y=yrows(j-2)
    bad=B|{E} if j==5 else B

    def ybonus(y):
        if j==1:return d[0]*(364*int(min(y)<=23)-56)
        if j==2:return d[0]*(364*int(min(y)<=22)-56)+d[1]*(364*max(0,22-min(y))-154)
        if j in (3,4):
            e=j-2
            sy=int(y[0]<=23)
            return (d[0]*(364*sy-56)+d[1]*(364*sy*(22-y[0])-11*(14+e)+20*e)
                    +d[2]*(364*y[0]-121*b))
        v0=d[0]*(1-364*int(max(y)>=42))
        if j==6:v0+=d[1]*(limit-364*sum(n>=41 for n in y))
        return v0

    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i0,j0,_ in permutations(p):U[i0][j0]=True
    choose=sieve(Z,int(k=='B'),True)
    num=0
    peak=None
    two=j in (3,4)
    for sp in (0,1):
        ys=[(y,int(two and y[0]<=23),cost(1,y,sp,0)+ybonus(y),(y[1]-y[2])%3)
            for y in Y]
        def energy(z,sy):
            return d[3]*(2*c*c+54*c-364*sy*m.vh(z)[0]) if two and d[3] else 0
        zs=[[(z,cost(2,z,sp,0)+energy(z,sy),(z[1]-z[2])%3) for z in Z] for sy in range(2)]
        for x in X:
            if (x[0]<=23)!=sp:continue
            r,s,h=x
            dx=(s-h)%3
            cx=cost(0,x,sp,0)+adjust(x,0)
            d0,d1,d2=coefs(x,sp)
            if two:cx-=121*a*c*d[4]
            for y,sy,py,dy in ys:
                alive=choose(x,y,sp)
                if not alive:continue
                zz=zs[sy]
                p,q,h0=y
                c0,c1,c2=d0*p+d1*h0+d2*q,d0*h0+d1*q+d2*p,d0*q+d1*p+d2*h0
                if two:
                    c0+=r*364*d[4]
                    c1+=h*364*d[4]
                    c2+=s*364*d[4]
                base=cx+py
                rp,sq,rq,sh,rh,sp0=r+p,s+q,r+q,s+h0,r+h0,s+p
                while alive:
                    bit=alive&-alive
                    alive-=bit
                    z,pz,dz=zz[bit.bit_length()-1]
                    l0,g,h1=z
                    if not (U[rp+l0][sq+g] and U[rq+h1][sh+l0] and U[rh+g][sp0+h1]):continue
                    val=base+pz+c0*l0+c1*g+c2*h1
                    if mark:val+=mark(x,y,z,sp,0,dx,dy,dz)
                    num+=1
                    if val>=0:raise ValueError((T,j,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and num>0,(num,count))
    print(T,MODES[j],'mrež',num,'maksimum',peak,flush=True)
    return num,peak


def verify():
    B=before(center262.verify())
    check(not B.intersection({E,T}))
    data=json.loads((ROOT/'blizu98.json').read_text('ascii'))
    limit=data['limit']
    rows=data['rows']
    check(type(limit)==int and 2<limit<=98 and [r[0] for r in rows]==list(range(7)))
    out=[branch(row,B,limit) for row in rows]
    print('Mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob PRVI101 je brez E v vsaki L rez 101 oddaljen.')
    print('Če je v L rez 101 bližnji, je vsebovan. Rez 98 je oddaljen.')
    print('Nivojev velikosti vsaj 41 je v njem najmanj',limit+1)
    # Po OD98 je od teh največ eden večji. Vzamemo poljubnih limit nivojev s po 41.
    z,r=divmod(limit*41,98)
    lo=98*z*(z-1)//2+r*z
    n=limit*(limit-1)//2
    avg=(lo+n-1)//n
    check(avg>=17)
    print('Vsota presekov vsaj',lo,'parov',n,'največji presek vsaj',avg)
    print('Parov s presekom vsaj 17 najmanj',(lo-16*n+3)//4)


if __name__=='__main__':
    verify()
