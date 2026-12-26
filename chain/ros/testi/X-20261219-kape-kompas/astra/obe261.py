"""Obe središči pri drugem nivoju velikosti 99 in 100. Vhodi v OBE261.md."""
from pathlib import Path
from functools import lru_cache
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,v,first
from vrh261 import expensive
from vrh2_261 import prev,NEW,NEXT

PAIRS={(a,b,261-a-b) for b in (99,100) for a in range(101,204-b)}
WEAK=(101,99,61)


def mirror(t,k,l,w):
    a,b,c=t
    cost,coefs,flag=v.params((b,a,c),l,k,w,[])
    check(flag)
    cached=lru_cache(None)(cost)

    @lru_cache(None)
    def pair(y,x):
        sp,sj=int(y[0]<=22),int(x[0]<=22)
        p,q,r=x
        d,e,f=coefs(y,sp)
        return (cached(0,y,sp,sj)+cached(1,x,sp,sj),d*p+e*r+f*q,
                d*r+e*q+f*p,d*q+e*p+f*r,sp,sj)

    def more(x,y,z,sp,dx,dy,dz):
        b,d,e,f,u,w=pair(y,x)
        return b+cached(2,z,u,w)+d*z[0]+e*z[1]+f*z[2]
    return more


def need():
    keep=set()
    for t in sorted(PAIRS,reverse=True):
        a,b,c=t
        for k in ('M','B') if a<=103 else ('M',):
            for l in ('M','B'):
                r,s=112-a+(k=='B'),112-b+(l=='B')
                if r+s<=21:
                    bound=22+expensive(r+s,max(r,s),5)
                    check(17<=r+s and bound<c)
                    print(t,k,l,'po razmiku',bound,flush=True)
                else:
                    keep.add((t,k,l))
    check(len(PAIRS)==7 and len(keep)==24)
    return keep


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    B=prev()|NEW|NEXT
    check(len(B)==117 and PAIRS<=C-B)
    remain=need()
    counts=[]
    for raw,tag,n,w,rev,f,stage in data:
        t=tuple(raw)
        k,l=tag
        check((t,k,l) in remain and type(stage)==int)
        remain.remove((t,k,l))
        if stage==0:bad=set()
        elif stage==1:bad=B
        else:
            check(stage==2 and t==WEAK and tag=='MB')
            bad=prev()|NEW|{p for p in C if p>t}
        print('Prečnih prepovedi',len(bad),flush=True)
        record=[raw,k,'B*' if l=='B' else 'M',n,w,[],f,[],True]
        counts.append(one(record,bad,bonus=mirror(t,k,l,rev)))
    check(not remain)
    print('Mrež',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Oddaljenost v vseh smereh',sorted(PAIRS-{WEAK},reverse=True))
    print('Oddaljenost pri prvem',WEAK)


if __name__=='__main__':
    verify()
