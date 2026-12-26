"""V 4D klasifikacijo vstavimo podatek, ali se razred pojavi v 40-kapi."""
import sys
import json
from pathlib import Path
from itertools import combinations
from collections import Counter,defaultdict

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from poravnave40 import aligned
from lice18 import orbits,norm,sig,transforms,A,N
from meja import profiles,vh,check


def raw():
    # Ista konstrukcija kot v stik16.py Senc, vendar z eno vejo manj.
    F={k:set() for k in range(6,10)}

    def extend(X,avail):
        if len(X)>=6:
            check(len(X)<=9)
            F[len(X)].add(norm(X))
        while len(avail)>=max(1,6-len(X)):
            i=min(avail)
            avail.remove(i)
            extend(X+(i,),avail-{N[A[i][j]] for j in X})

    extend((0,),set(range(1,27)))
    U={j:list(orbits(F[j])) for j in (7,8,9)}
    check([len(U[j]) for j in (7,8,9)]==[2,3,1])
    # Vsota h-4v je -4880. Enakost v vseh 40 smereh je nemogoča.
    check(16*81-16**3-4*16*(81-16)//2==-122*40)
    check([p for p in profiles(16,9) if vh(p)[1]-4*vh(p)[0]==-122]==[(7,6,3)])
    check(40*7 not in (13*16,13*16+27))
    for s,t,r in profiles(16,9):
        v,h=vh((s,t,r))
        if h-4*v>=-122:
            continue
        check(s in U and t in F and 0<=r<=2)
        for x in U[s]:
            for y in sorted(F[t]):
                room=set(range(27))-{N[A[a][b]] for a in x for b in y}
                for z in combinations(sorted(room),r):
                    yield (s,t,r),bytes(x)+bytes(27+a for a in y)+bytes(54+a for a in z)


def cover(tiles):
    # Podpis ne odloča o klasifikaciji. Za vsak primer zahtevamo afino sliko.
    T=defaultdict(list)
    for x in tiles:
        T[sig(x)].append(x)
    counts=Counter()
    seen=set()
    for profile,z in raw():
        for w in T[sig(z)]:
            if next(transforms(z,w),None) is not None:
                seen.add(w)
                counts[profile]+=1
                break
        else:
            raise ValueError(('nepokrit primer',z.hex()))
    check(seen==set(tiles))
    print('Šest profilov in števila slik',sorted(counts.items(),reverse=True))
    print('Pokritih slik',sum(counts.values()),'razredov',len(seen))


def verify():
    templates,legs=aligned()
    tiles=[x for x in templates if len(x)==16]
    check(len(tiles)==748)
    cover(tiles)
    data=json.loads((ROOT/'stirje16.json').read_bytes())
    exc={int(k):bytes.fromhex(v) for k,v in data.items()}
    check(set(exc)=={i for i,x in enumerate(templates) if not legs[i]})
    for i,tail in sorted(exc.items()):
        x=templates[i]
        z=x+tail
        check(len(z)==len(set(z))==39 and all(81<=t<243 for t in tail))
        check(all(N[A[t][u]] not in z for t,u in combinations(z,2)))
        check(Counter(a//81 for a in z)=={0:16,1:17,2:6})
        print(i,x.hex(),'največ 39, priča',z.hex())
    print('V 40-kapah nastopi',len(tiles)-len(exc),'od',len(tiles),'razredov 16.')
    print('V 39-kapah nastopijo vsi. Zgornji del uporablja pokritje MODELI40.')


if __name__=='__main__':
    verify()
