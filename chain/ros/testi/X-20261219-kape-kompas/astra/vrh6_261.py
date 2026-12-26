"""Ostanek seznama C pri N=261. Geometrijski vhodi v VRH6_261.md."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check,first
from obe261 import WEAK
from obe98_261 import SIZES
from vrh5_261 import base,PART
from forme261 import evaluate
from devet261 import verify as nine

ADDED=PART+[(101,98,62)]
REST={(100,100,61),(100,99,62),(100,98,63),(99,99,63)}


def previous():
    return base(132)|set(ADDED)


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    B=base(132)
    check(C-B==REST|set(ADDED))
    nine()
    counts=[]
    # Vej B še ne prištevamo k splošnim prepovedim.
    check(len(data['B'])==4)
    for t,n,rec in zip(ADDED,(129,131,132,132),data['B'],strict=True):
        row,e,f,tab,lin=rec
        a,b,c=t
        check(row[:3]==[list(t),'B','A' if b==97 else 'D'] and not f)
        check(t not in base(n) and base(n)<=B)
        if b==99:check(t==WEAK)  # iz OBE261, vrsta B je splošna
        if b==98:check(a in SIZES)
        counts.append(evaluate(rec,base(n)))
    check(len(data['M'])==4)
    for i,(t,recs) in enumerate(zip(ADDED,data['M'],strict=True)):
        a,b,c=t
        check(len(B)==132+i and t not in B)
        if b==99:check(t==WEAK and t==max(C-B))
        if b==98:check(a in SIZES)
        print('Profil',t,'predhodnih',len(B),flush=True)
        need=set(range(-1,5)) if i==1 else {'ma','smal'} if b==98 else {'ena'}
        for key,rec in recs:
            row,e,f,tab,lin=rec
            check(row[:3]==[list(t),'M','A' if b==97 else 'D'])
            check(key in need)
            need.remove(key)
            if b==98:
                check(key in e and not ({'ma','smal'}-{key})&set(e))
            if i==1:print('  Rang, oznaka',key,flush=True)
            counts.append(evaluate(rec,B,key if i==1 else None))
        check(not need)
        B.add(t)
    check(B==previous() and len(B)==136 and C-B==REST)
    print('Mrež s ponovitvami',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    print('Preostali v C',sorted(C-B,reverse=True))
    print('Največji preostali v C',max(C-B))
    return B


if __name__=='__main__':
    verify()
