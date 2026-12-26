"""Bližina pri (101,100,61). Vhodi v POGOJ100.md."""
import sys
import json
from itertools import permutations
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from vrh107 import earlier,v,check,R,m,sieve,marks,quadbound,center262,rank,form_price
from functools import lru_cache

T=(101,100,61)


from plast94 import blocked,target


def ranks(t,w,j):
    check(t==T)
    start=8+int(t[1]>=99)+int(t[1]>=101)
    zero,nz=rank(j)
    ne=15+int(j==4)+len(nz)
    eq=w[15:ne]
    non=w[ne+start:]
    check(len(non)==2*(len(nz)+(j==4)) and all(type(c)==int for c in eq+non)
          and all(c>=0 for c in non))
    @lru_cache(None)
    def score(sp,r,s,d):
        h=(t[2]*s+t[1]*d)%3 if t[1]%3 or t[2]%3 else s
        U=[r,h,(r+h)%3,(r-h)%3]
        if any(U[i] for i in zero):return None
        both=int(r==h==0)
        E=[364*both-40] if j==4 else []
        L=[]
        for i in nz:
            u=int(U[i]==0)
            E.append(364*u-121)
            L.extend((364*sp*u-11,20-364*sp*u))
        if j==4:L.extend((364*sp*both-2,8-364*sp*both))
        return v.dot(eq,E)+v.dot(non,L)
    return w[:15]+w[ne:ne+start],score



def price(row,bad):
    raw,l,tag,mode,size,w,u,f,ext,d=row
    t=tuple(raw)
    a,b,c=t
    check(t==T and l=='D' and mode=='all')
    nz=rank(tag)[1]
    check(all(type(q)==int and q>=0 for q in ext+d))
    check(len(ext)==26 and len(d)==3*len(nz))
    check(size>0)
    bonus_form=form_price(t,tag,ext) if ext else None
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
                    h=(c*dy+b*dz)%3
                    val+=extra(0,x,dx,h)+extra(1,y,dx,h)+extra(2,z,dx,h)
                    if val>=0:raise ValueError((t,l,tag,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,tag,size,valid))
    print(t,l,tag,mode,'mrež',valid,'maksimum',peak,flush=True)
    return valid,peak


def verify():
    C=center262.verify()
    check(quadbound(6)==486)
    B=blocked(C)|{p for p in m.profiles(262,112) if target(p)}
    check(len(B)==155 and T not in B)
    data=json.loads((ROOT/'pogoj100.json').read_text('ascii'))
    raw=data['aux']
    check(len(raw)==5 and {(r[1],r[2]) for r in raw if tuple(r[0])==T and r[3]==2 and r[6:8]==[0,None]}
          =={('M','M'),('M','B0'),('B','M'),('B','B0'),('B','D')})
    B0=blocked(C)-{(104,95,63),(106,94,62),(102,98,62)}
    check(len(B0)==135)
    out=[earlier.branch(r,B0) for r in raw]
    B.add((103,97,62))
    rows=data['rows']
    check(len(rows)==6 and {r[2] for r in rows}==set(range(-1,5)))
    out.extend(price(r,B) for r in rows)
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob DVOJNI97 ima pri',T,'X nujno vse preseke s 112-kapami do 83.')


if __name__=='__main__':
    verify()
