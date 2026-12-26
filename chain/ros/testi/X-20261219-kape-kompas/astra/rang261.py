"""Razcep po rangih dveh vektorjev. Uporablja splošne prepovedi iz VRH261.md."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
from itertools import permutations
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vrh261 import sieve,ALL,m,v,check,marks,gap
from lega import options,deletions,labels,DOT,P,facts

X0=v.rows(108,'M')
IX={x:i for i,x in enumerate(X0)}


def fixed(x,s):
    return 3*IX[x]+(s if x[1]!=x[2] else int(s!=0))


@lru_cache(None)
def tables():
    rows=options(108)
    check(len(X0)==18 and len(rows)==36)
    H=[[row.get((int(x[0]<=22),*x),0) for x in X0] for row in rows]
    check(all(sum(h)==364 for h in H))
    return H


def wanted(j):
    k=364 if j in (-1,0) else 121
    return {i for i,h in enumerate(tables())
            if sum(n for x,n in zip(X0,h) if (x[1]-x[2])%3==0)==k}


def support(tag,rec,detailed=None):
    raw,l,size,w,u,dic,f=rec
    t=tuple(raw)
    check(all(type(z)==int for z in f))
    if detailed is None:
        hs=tables()
        key=lambda x,s:IX[x]
    else:
        hs=detailed
        key=fixed
    check(len(f)==len(hs[0]))
    ok={i for i,h in enumerate(hs) if sum(a*b for a,b in zip(f,h,strict=True))>=0}
    live={i for h in hs for i,z in enumerate(h) if z}
    zero=() if tag==4 else (0,1) if tag==-1 else (tag,)
    nz=[] if tag==-1 else [i for i in range(4) if i!=tag]
    eq={'=n'+str(i) for i in nz}
    extra=set()
    if tag==4:
        eq.add('=nn')
        extra.update(('lol','hil'))
    for i in nz:extra.update(('lo'+str(i),'hi'+str(i)))
    ker=[[] for _ in t]
    for i in range(3):
        for k in (1,3,4,5):
            nm='kl%d.%d'%(i,k)
            extra.add(nm)
            if dic.get(nm):ker[i].append((k,dic[nm]))
    check(set(dic)<=eq|extra)
    check(all(type(z)==int and (k in eq or z>=0) for k,z in dic.items()))

    @lru_cache(None)
    def base(sp,r,s):
        z=[r==0,s==0,(r+s)%3==0,(r-s)%3==0]
        if any(not z[i] for i in zero):return None
        val=0
        for i in nz:
            val+=dic.get('=n'+str(i),0)*(364*z[i]-121)
            val+=dic.get('lo'+str(i),0)*(364*z[i]*sp-11)
            val+=dic.get('hi'+str(i),0)*(20-364*z[i]*sp)
        both=int(z[0] and z[1])
        val+=dic.get('=nn',0)*(364*both-40)
        val+=dic.get('lol',0)*(364*sp*both-2)
        val+=dic.get('hil',0)*(8-364*sp*both)
        return val

    @lru_cache(None)
    def cost0(i,q,r,s):
        n=t[i]
        V=m.vh(q)[0]
        return sum(weight*(364*((k//3*r+k%3*s)%3==0)*(V-n)+121*n-n*(243-n)//2)
                   for k,weight in ker[i])

    def bonus(x,y,z,dx,dy,dz):
        s=(t[2]*dy+t[1]*dz)%3
        val=base(int(x[0]<=22),dx,s)
        if val is None:return None
        i=key(x,s)
        if detailed is not None and i not in live:return None
        return val+f[i]+cost0(0,x,dx,s)+cost0(1,y,dx,s)+cost0(2,z,dx,s)
    return bonus,ok


def one(t0,tag,record,bad,detailed=None):
    raw,l,size,w,u=record[:5]
    check(len(record)==7 and tuple(raw)==t0 and type(size)==int and size>0)
    t=tuple(raw)
    a,b,c=t
    check(t in ALL and a>=104 and t not in bad and type(size)==int and size>0)
    check((b,l) in ((98,'D'),(97,'A')) and (b!=98 or gap(t)))
    bonus,ok=support(tag,record,detailed)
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
                    aux=bonus(x,y,z,dx,dy,dz)
                    if aux is None:continue
                    val+=aux
                    if add:val+=add(x,y,z,sp,0,dx,dy,dz)
                    valid+=1
                    if val>=0:raise ValueError((t,l,x,y,z,val))
                    if peak is None or val>peak:peak=val
    check(size==valid,(t,l,size,valid))
    print(t,tag,"mreže",valid,"maksimum",peak,flush=True)
    return ok,peak


def marked():
    target=options(108)[32]
    result=set()
    found=0
    for D in deletions(4):
        if Counter(labels(D))!=target:continue
        found+=1
        data=[]
        for u,initial in zip(P,facts(),strict=True):
            x=list(initial)
            for i in D:x[DOT[u][i]]-=1
            r=(x[1]-x[2])%3
            sign=1
            if x[1]<x[2]:
                x[1],x[2]=x[2],x[1]
                sign=-1
            data.append((tuple(x),u,r,sign))
        check(len(data)==364 and sum(r==0 for x,u,r,sign in data)==121)
        n=0
        for V in range(729):
            if sum(r==0 and DOT[u][V]==0 for x,u,r,sign in data)!=40:continue
            n+=1
            row=[0]*54
            for x,u,r,sign in data:
                row[fixed(x,sign*DOT[u][V]%3)]+=1
            check([sum(row[i:i+3]) for i in range(0,54,3)]==tables()[32])
            result.add(tuple(row))
        check(n==726)
    check(found==8 and len(result)==150)
    print('Razširitev histograma 32, izbrisi',found,'vektorjev na izbor',726,
          'različnih histogramov',len(result),flush=True)
    return sorted(result)


def verify():
    data=json.loads((ROOT/'rang261.json').read_bytes())
    # Vhod zadnjega koraka iz vrh261.verify, ista množica brez ponavljanja cen.
    B={t for t in ALL for a,b,c in [t] if
       (a>=109 and b>=95) or (a>=108 and b>=99) or
       (a>=104 and b>=101) or b>=103}
    check(len(B)==99)
    base=json.loads((ROOT/'vrh261.json').read_bytes())
    check(sorted(B,reverse=True)==list(map(tuple,base['forbidden'])))
    peaks=[]
    grids=0
    for b in (98,97):
        t=(108,b,153-b)
        for tag in (-1,0,1,2,3,4):
            need=wanted(tag)
            seen=set()
            for row in data[str(b)][str(tag)]:
                ok,peak=one(t,tag,row,B)
                seen.update(ok&need)
                peaks.append(peak)
                grids+=row[2]
            print('Oznaka',tag,'po cenah',len(seen),'od',len(need),flush=True)
            if b==97 and tag==4:
                check(need-seen=={32})
                H=marked()
                done=set()
                for row in data['vector']:
                    ok,peak=one(t,tag,row,B|{(108,98,55)},H)
                    done.update(ok)
                    peaks.append(peak)
                    grids+=row[2]
                    print('Pokritih označenih histogramov',len(done),flush=True)
                check(done==set(range(len(H))))
                seen.add(32)
            check(seen==need)
        print('Izključen v vseh smereh',t,flush=True)
    B.update({(108,98,55),(108,97,56)})
    C=set(m.critical(261,112,7,ALL))-{(105,96,60),(101,97,63),(99,98,64)}
    check(len(C)==136 and min(C)==(99,99,63))
    print('Cen',len(peaks),'mrež s ponovitvami',grids,'največja cena',max(peaks))
    print('Splošnih prepovedi',len(B),'od tega znotraj C',len(B&C))
    print('Ostane v C',len(C-B),'največji profil',max(C-B))
    print('Ob PRVIK261 in DVA_PARA ostane za izbiro prvega',len(C-B-{min(C)}))
    return B


if __name__=='__main__':
    verify()
