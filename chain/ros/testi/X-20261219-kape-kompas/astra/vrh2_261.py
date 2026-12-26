"""Še enajst splošnih prepovedi. Glej VRH2_261.md."""
from pathlib import Path
from functools import lru_cache
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,m,ALL,first
from vrh261 import gap
NEW={(107,100,54),(107,99,55),(106,100,55),(105,100,56)}


def prev():
    return {p for p in ALL for a,b,c in [p]
            if b>=101 or a>=108 and b>=97 or a>=109 and b>=95}


def supplement(t,extra):
    a,b,c=t
    check((b%3,c%3)!=(0,0))
    check(all(type(z)==int and z>=0 for z in extra.values()))
    use=[]
    for j in range(3):
        part=[]
        for k in (1,3,4,5):
            nm='kl%d.%d'%(j,k)
            if nm in extra:part.append((k,extra[nm]))
        use.append(part)
    med=extra.get('med',0)
    check(sum(map(len,use))+int('med' in extra)==len(extra))
    check(not med or b==100)

    @lru_cache(None)
    def row(j,q,r,s):
        n=t[j]
        V=m.vh(q)[0]
        val=sum(w*(364*((k//3*r+k%3*s)%3==0)*(V-n)+121*n-n*(243-n)//2)
                for k,w in use[j])
        if j==1:val+=med*(3-364*q.count(41))
        return val

    def add(x,y,z,sp,dx,dy,dz):
        s=(c*dy+b*dz)%3
        return row(0,x,dx,s)+row(1,y,dx,s)+row(2,z,dx,s)
    return add


NEXT={(104,100,57),(106,99,56),(105,99,57),(107,98,56),
      (107,97,57),(106,98,57),(106,97,58)}


def histogram(a,f):
    check(all(type(z)==int for z in f))
    if not f:return lambda x:0
    check(101<=a<=106 and len(f)==32)
    if a==106:
        from prva266 import vf
        F=vf(106,'hill','hist',f)
        def value(x):return F[(int(x[0]<=22),*x)]
    else:
        from vrh265 import restore
        adjust=restore(a,f)
        def value(x):return adjust(x,0)
    return lru_cache(None)(value)


def bonus(t,extra,f):
    if any(n%3 for n in t):
        part=supplement(t,extra)
    else:
        from prag105 import projection
        proj=projection(t,extra)
        def part(x,y,z,sp,dx,dy,dz):return proj(x,y,z,dx,dy,dz)
    h=histogram(t[0],f)
    def add(x,y,z,sp,dx,dy,dz):
        return part(x,y,z,sp,dx,dy,dz)+h(x)
    return add


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    B=prev()
    check(len(B)==106 and not NEW&B)
    need=set(NEW)
    results=[]
    for row,extra in data['one']:
        t=tuple(row[0])
        check(t in need and row[1:3]==['M','D'] and gap(t))
        need.remove(t)
        results.append(one(row,B,bonus=supplement(t,extra)))
    check(not need)
    C=first()
    B.update(NEW)
    check(len(B)==110 and len(C-B)==30)
    print('Prvi del',len(results),'splošnih prepovedi',len(B),'preostane v C',len(C-B),flush=True)
    need=set(NEXT)
    for row,extra,f in data['two']:
        t=tuple(row[0])
        check(t in need and row[1]=='M')
        check(row[2]=='A' or (row[2]=='D' and gap(t)))
        need.remove(t)
        results.append(one(row,B,bonus=bonus(t,extra,f)))
    check(not need)
    B.update(NEXT)
    check(len(B)==117 and len(C-B)==23)
    print('Mrež',sum(g for g,v in results),'maksimum',max(v for g,v in results))
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    return B


if __name__=='__main__':
    verify()
