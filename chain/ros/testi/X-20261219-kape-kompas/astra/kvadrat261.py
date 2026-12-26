"""Prvi in drugi moment hipotetične 261-kape ne moreta oba izginiti. Glej KVADRAT261.md."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check,first,ALL
from vrh261 import gap
from mod9_261 import quadratic


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    # Tu zadoščata VRH261 in DVOJNI261. RANG261 ni potreben.
    C=first()
    B={p for p in ALL for a,b,c in [p]
       if b>=101 or a>=108 and b>=99 or a>=109 and b>=95 or any(n%3 for n in p)}
    P=sorted(C-B,reverse=True)
    check(P==[(108,96,57),(105,99,57),(102,99,60),(99,99,63)])
    print('Ob deljivosti vseh nivojev s tri v C ostane',P)
    check(gap(P[1]))
    need={(P[0],'M','A'),(P[1],'M','D'),(P[2],'M','A'),(P[2],'B','A')}
    results=[]
    for row in data['cases']:
        t,k,l=tuple(row[0]),row[1],row[2]
        check((t,k,l) in need and not row[5] and row[-1] is False)
        need.remove((t,k,l))
        results.append(one(row,B|{p for p in C if p>t}))
    check(not need)
    print('Mrež',sum(g for g,v in results),'maksimum',max(v for g,v in results))
    print('Preostane samo prvi',P[-1],'kar izključi PRVIK261 ob DVA_PARA.')
    q=list(quadratic(7))
    low=min(i+j for _,i,j in q)
    eq={r for r,i,j in q if i+j==low}
    check(low==486 and eq=={(2,1)} and all(i==j==243 for _,i,j in q if i+j==low))
    print('S=0, q neničelna, vsaj',low,'smeri z vsemi tremi velikostmi neničelnimi po modulu 3')
    print('Enakost je možna le za razcepljeni rang 2, po 243 smeri vsake neničelne vrednosti.')
    print('S neničelna, smeri z vsemi tremi različnimi ostanki',3**6)
    return low


if __name__=='__main__':
    verify()
