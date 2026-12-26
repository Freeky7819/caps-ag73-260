"""Štiri splošne izločitve z uporabo oddaljenosti iz OBE261."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,first
from obe261 import PAIRS,WEAK
from vrh2_261 import prev,NEW,NEXT,bonus
from vrh3_261 import TOP
from energija261 import T

U=(103,100,58)
FOUR={U,(102,100,59),(105,97,59),(104,99,58)}


def previous():
    return prev()|NEW|NEXT|TOP|{T}|FOUR


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    B=prev()|NEW|NEXT
    C=first()
    check(len(B)==117 and FOUR<=C-B-TOP-{T})
    need={(t,k) for t in FOUR for k in ('M','B') if k=='M' or t[0]<=103}
    counts=[]
    for row,extra,f in data:
        t=tuple(row[0])
        k,l=row[1:3]
        check((t,k) in need and (not f or k=='M'))
        need.remove((t,k))
        if t[1]>=99:check(l=='D' and t in PAIRS-{WEAK})
        else:check(l=='A')
        # U se dokaže le s prvimi 117. Nekatere naslednje cene uporabijo U.
        bad=B if t==U or k=='B' else B|TOP|{T,U}
        if U in bad:check(not any(s==U for s,q in need))
        check(t not in bad)
        counts.append(one(row,bad,bonus=bonus(t,extra,f)))
    check(not need and len(counts)==6)
    B=previous()
    check(len(B)==125 and len(C-B)==15)
    print('Mrež',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    print('Največji preostali v C',max(C-B))
    return B


if __name__=='__main__':
    verify()
