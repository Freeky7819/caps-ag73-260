"""Iste tri odstranjene točke za vseh 364 smeri. Vhodi v HIST100.md."""
import json
from itertools import permutations
from math import comb
from pathlib import Path
import struct
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh263 import v,check,R,m,sieve
from pas85 import before,center262
from sidro import marks
from izjema263 import profiles,lg

E=(101,101,60)
F=(100,101,61)
H=(100,100,62)


def parents():
    # En izbris na vsakem izmed desetih parov skozi zunanjo točko.
    for ln in (ROOT/'razredi.txt').read_text('ascii').splitlines():
        n,y,_,*S=map(int,ln.split())
        if n!=103:continue
        L=sorted(set(lg.A)-set(S))
        check(len(L)==102 and y not in lg.A)
        yield y,L


def triple_check(keys,fs):
    """Štiri cene po 64 bitov, za vsako od 102 možnih tretjih točk."""
    check(len(fs)==4 and all(len(f)==len(keys) and all(type(q)==int for q in f) for f in fs))
    low=min(map(min,fs))
    check(364*(max(map(max,fs))-low)<2**64)
    code={x:sum((f[i]-low)<<(64*j) for j,f in enumerate(fs)) for i,x in enumerate(keys)}
    shift=364*low
    counter=0
    answer=[None]*4
    pairs=(0,1,2,4,5,8)
    base=list(parents())
    check(len(base)==18 and len(lg.P)==364)
    for y,L in base:
        rows=[]
        table=[]
        for u in lg.P:
            h=lg.DOT[u]
            points=[h[t] for t in L]
            p,q,r=[points.count(i)+int(h[y]==i) for i in R]
            masks=[sum(1<<(256*i) for i,j in enumerate(points) if j==z) for z in R]
            at=[0]*13
            for i in range(4):
                for j in range(4-i):
                    k=3-i-j
                    a,b,c=p-i,q-j,r-k
                    at[4*i+j]=code[(a,max(b,c),min(b,c))]
            costs=[0]*9
            for b in pairs:
                costs[b]=sum(mask*at[b+w] for mask,w in zip(masks,(4,1,0)))
            table.append(costs)
            rows.append(bytes((4,1,0)[z] for z in points))
        # Vsota je po poljih. Množenje z masko razmesti enak blok brez prekrivanja.
        A=list(zip(*rows))
        check(len(A)==102)
        for i in range(2,102):
            T=[[v[c+w] for w in (0,1,2,3,4)] for v,c in zip(table,A[i])]
            for j in range(1,i):
                z=sum(v[d] for v,d in zip(T,A[j]))
                raw=z.to_bytes(102*32,'little')
                local=struct.iter_unpack('<4Q',raw[:j*32])
                for B in local:
                    for m0,t in enumerate(B):
                        if answer[m0] is None or t<answer[m0]:answer[m0]=t
                counter+=j
    check(counter==18*comb(102,3))
    minima=[t+shift for t in answer]
    check(min(minima)>=0,minima)
    print('Staršev',len(base),'trojic znotraj staršev',counter,'najmanjše vsote',minima,flush=True)
    return minima


def branch(row,B,keys):
    t,k,l,count,w,tail,f,u=row
    t=tuple(t)
    a,b,c=t
    check(all(type(z)==int for z in tail))
    loss,small,q41=tail
    check(q41>=0 and (not q41 or (b==101 and l=='D')))
    check(l=='B0' or (not loss and not small))
    check(not u or k=='M')
    mark=marks(t,u) if u else None
    cost,coefs,flag=v.params(t,k,l,w,[])
    check(flag==(l=='M'))
    X,Y,Z=v.full_rows(t,k if k=='M' else 'A',l)
    if k=='B':
        X=keys
        lookup=dict(zip(keys,f,strict=True))
    else:
        check(not f)
        lookup={}
    bad=B if k=='B' else B|{E}
    U=[[False]*113 for _ in range(113)]
    for p in m.profiles(262,112):
        if p in bad:continue
        for i,j,_ in permutations(p):U[i][j]=True
    choose=sieve(Z,int(k=='B'),True)
    num=0
    peak=None
    for sp in (0,1):
        ys=[]
        for y in Y:
            sy=int(flag and min(y)<=22)
            val=cost(1,y,sp,sy)+q41*(1-364*int(max(y)>=41))
            if l=='B0':
                val+=loss*(364*max(0,22-min(y))-11*13+20)
                val+=small*(364*int(min(y)<=22)-56)
            ys.append((y,sy,val,(y[1]-y[2])%3))
        zs=[[(z,cost(2,z,sp,sy),(z[1]-z[2])%3) for z in Z] for sy in range(2)]
        for x in X:
            if (x[0]<=23)!=sp:continue
            r,s,u=x
            cx=[cost(0,x,sp,sy)+lookup.get(x,0) for sy in range(2)]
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
                    if not (U[rp+l0][sq+g] and U[rq+f][sh+l0] and U[rh+g][sp0+f]):continue
                    val=base+pz+c0*l0+c1*g+c2*f
                    if mark:val+=mark(x,y,z,sp,0,dx,dy,dz)
                    num+=1
                    if val>=0:raise ValueError((t,k,l,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(num==count and num>0,(num,count))
    print(t,k,l,'mrež',num,'maksimum',peak,flush=True)
    return num,peak


def verify():
    B=before(center262.verify())
    check(not B.intersection({E,m.sort(F),H}))
    data=json.loads((ROOT/'hist100.json').read_text('ascii'))
    jobs=[(F,'B','D'),(H,'B','D'),(H,'B','M'),(H,'B','B0'),(H,'M','D'),(H,'M','M')]
    check([(tuple(t),k,l) for t,k,l,*_ in data]==jobs)
    # profiles ponovno preveri vsebino razredi.txt.
    keys=sorted(profiles(100))
    check(len(keys)==87)
    triple_check(keys,[r[-2] for r in data if r[1]=='B'])
    out=[branch(row,B,keys) for row in data]
    print('Mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob FG262 pri vsakem F oba velika reza oddaljena, tudi ob prisotni E.')
    print('Pri vsakem H odpade možnost B. Če E ni, pri vsakem H oba velika reza oddaljena.')


if __name__=='__main__':
    verify()
