"""Trije dodatni profili, med njimi zadnji v C z vrhom 108. Glej VRH3_261.md."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,first,v
from vrh2_261 import prev,NEW,NEXT,bonus,gap
from lega import options

TOP={(108,96,57),(107,96,58),(105,98,58)}


def prices(a,f):
    if a<=106:
        from vrh2_261 import histogram
        return histogram(a,f)
    X=v.rows(a,'M')
    check(len(X)==len(f) and all(type(z)==int for z in f))
    F=dict(zip(X,f,strict=True))
    H=options(a)
    low=min(sum(F[x[1:]]*n for x,n in h.items()) for h in H)
    check(low>=0)
    print(a,'histogramov',len(H),'vrstic',len(X),'minimum',low,flush=True)
    return F.__getitem__


def addcost(t,ext,f,mode):
    extra=ext.copy()
    wt=extra.pop(mode) if mode else 0
    check(type(wt)==int and wt>=0)
    use=prices(t[0],f)
    pay=bonus(t,extra,[])
    def cost(x,y,z,sp,dx,dy,dz):
        val=use(x)+pay(x,y,z,sp,dx,dy,dz)
        if mode=='ma':val+=wt*(1-364*(max(y)>=42))
        if mode=='smal':val+=wt*(364*(min(y)<=23)-56)
        return val
    return cost


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    B=prev()|NEW|NEXT
    check(len(B)==117 and not TOP&B)
    need={((108,96,57),''),((107,96,58),''),((105,98,58),'ma'),((105,98,58),'smal')}
    counts=[]
    for row,extra,f in data:
        t=tuple(row[0])
        mode='ma' if 'ma' in extra else 'smal' if 'smal' in extra else ''
        check((t,mode) in need and row[1]=='M')
        need.remove((t,mode))
        check(row[2]=='D' and gap(t) if mode else row[2]=='A')
        counts.append(one(row,B,bonus=addcost(t,extra,f,mode)))
    check(not need)
    B.update(TOP)
    C=first()
    check(len(B)==120 and len(C-B)==20)
    print('Mrež s ponovitvami',sum(n for n,v in counts),'maksimum',max(v for n,v in counts))
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    print('Največji preostali v C',max(C-B))
    return B


if __name__=='__main__':
    verify()
