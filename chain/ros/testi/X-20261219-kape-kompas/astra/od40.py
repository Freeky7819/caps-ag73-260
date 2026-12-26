"""Od 40 točk do vseh večjih kap v F3^5. Glej OD40.md."""
import argparse
from collections import Counter,defaultdict
from itertools import combinations
import json
from pathlib import Path
import struct
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from stars import A,N,E,V,P,matrix
from face import DELTA
from meja import check,fits5
from modeli40 import THIRD,PAD,load,tables


def available(x):
    return sorted(set(V)-set(x)-{THIRD[i][j] for i,j in combinations(x,2)})


def histogram(x):
    w=sum(1<<p for p in x)
    h=Counter()
    for s,t in tables()[0]:
        a,b=(w&s).bit_count(),(w&t).bit_count()
        h[tuple(sorted((a,b,len(x)-a-b),reverse=True))]+=1
    return tuple(sorted(h.items()))


def bank(path):
    sys.path.insert(0,str(path.resolve()))
    import stik102
    check(Path(stik102.__file__).resolve().parent==path.resolve())
    return {41:stik102.bank41(),
            42:[DELTA,*stik102.deletions(3)],
            **{i:list(stik102.few(45-i)) for i in range(43,46)}}


def standard(inp):
    return {int(i):sorted(bytes(sorted(x)) for x in z) for i,z in inp.items()}


def transform(code):
    t,*cols=code
    check(max(code)<243 and len(cols)==5)
    M=matrix(cols)
    check(len(set(M))==243)
    return bytes(A[t][y] for y in M)+PAD


def distinct(X):
    # Za primerjavo s prejšnjimi modeli zadošča pri izvoru eno izhodišče,
    # pri cilju pa morajo biti na voljo vse njegove možne slike.
    from modeli40 import identify,frame,iso
    index=defaultdict(list)
    for x in X:
        key,info=identify(rooted(x,roots(x)[0]))
        if any(iso(info,frame(info),model) is not None for model in index[key]):
            continue
        yield x
        for r in roots(x):
            k,sub=identify(rooted(x,r))
            index[k].append(sub)


def sizes(x):
    # Maksimalne razširitve po inkluziji so natanko maksimalne
    # dopustne podmnožice prostih točk nad x.
    F=available(x)
    check(len(F)<=6)
    S=set(x)
    goals=[]
    for n in range(len(F),-1,-1):
        for y in combinations(F,n):
            Y=set(y)
            if any(Y<=z for z in goals):
                continue
            if all(THIRD[a][b] not in S|Y for a,b in combinations(y,2)):
                goals.append(Y)
    return tuple(sorted(len(x)+len(z) for z in goals))


def verify(cert,path=None):
    rows=standard({n:[bytes.fromhex(z) for z in l] for n,l in cert['targets'].items()})
    check(set(rows)==set(range(41,46)))
    if path:
        check(standard(bank(path))==rows)
        print('Iste koordinate kot pri stik102 Senc.')
    rows[40]=load()[1]
    check(len(rows[40])==6326)
    check(rows[45]==[bytes(sorted(P))])
    delta=bytes(sorted(DELTA))
    check(delta in rows[42])
    hs={}
    for n,X in sorted(rows.items()):
        check(len(set(X))==len(X))
        for x in X:
            check(len(set(x))==len(x)==n and max(x)<243)
            check(all(THIRD[i][j] not in x for i,j in combinations(x,2)))
            if n>=41:
                y=x+bytes(available(x))
                check(all(THIRD[a][b] not in y for a,b in combinations(y,2)))
            if n>41 and x!=delta:
                check(set(x)<=set(P))
        if n>40:
            hs[n]={histogram(x) for x in X}
            for h in hs[n]:
                check(all(fits5(t,'') for t,v in h))
    if path:
        from inputs import read
        for n,H in read().items():
            check(hs[n]=={tuple(sorted(h.items())) for h in H})
        print('Isti množici histogramov 41 in 42 kot v pogledih.')
    print('n modeli histogrami popolne razširitve_za_eno')
    total=0
    for n,X in sorted(rows.items()):
        stream=struct.iter_unpack('<H6s',bytes.fromhex(cert['maps'][str(n)]))
        count=full=0
        for x in X:
            free=available(x)
            full+=int(not free)
            for u in free:
                j,code=next(stream)
                check(n<45 and j<len(rows[n+1]))
                g=transform(code)
                y=bytes(sorted((x+bytes([u])).translate(g)))
                check(y==rows[n+1][j])
                count+=1
        check(next(stream,None) is None)
        print(n,len(X),len(hs[n]) if n>40 else '-',full,count)
        total+=count
    check(not available(delta))
    check(total==10381)
    print('Preverjenih afinih preslikav',total)
    profiles=Counter(sizes(x) for x in rows[40])
    check(profiles=={(40,):4146,(41,):359,(41,41):30,(42,):16,(45,):1762,(41,45):13})
    print('Velikosti maksimalnih razširitev pri 40',sorted(profiles.items()))
    print('n afini_razredi velikost_edine_maksimalne_razširitve_in_število_razredov')
    for n in range(41,46):
        counter=Counter()
        for x in distinct(rows[n]):
            y=x+bytes(available(x))
            check(all(THIRD[a][b] not in y for a,b in combinations(y,2)))
            counter[len(y)]+=1
        check(sum(counter.values())==[258,30,4,1,1][n-41])
        if n==41:
            check(counter=={41:20,42:2,45:236})
        print(n,sum(counter.values()),sorted(counter.items()))
    print('Ob popolnosti MODELI40 je a(5) =',max(rows))
    print('Vse 42–45 so v sliki P ali afino enake Δ.')


def roots(x):
    if len(x)%3==0:
        return x
    o=0
    for y in x:
        o=A[o][y]
    return (o if len(x)%3==1 else N[o],)


def rooted(x,r):
    return bytes(sorted(x.translate(A[N[r]]+PAD)))


def transfers(X,Y):
    from modeli40 import identify,frame,iso
    # Označimo izhodišče. Kolizija oznak lahko podaljša iskanje.
    # Odločitev vsakič preveri tudi celotna slika, ne samo barve sekant.
    index=defaultdict(list)
    for j,y in enumerate(Y):
        for v in roots(y):
            h,info=identify(rooted(y,v))
            index[h].append((j,v,info))
    def match(z):
        u=roots(z)[0]
        h,info=identify(rooted(z,u))
        basis=frame(info)
        for j,v,pat in index[h]:
            g=iso(info,basis,pat)
            if g is not None:
                cols=bytes([A[v][g[N[u]]],*(g[p] for p in E)])
                check(bytes(sorted(z.translate(transform(cols))))==Y[j])
                return struct.pack('<H6s',j,cols)
        raise ValueError(('ni pokritja',len(z),z.hex()))
    return b''.join(match(x+bytes([u])) for x in X for u in available(x))


def make(path):
    rows=standard(bank(path))
    targets={n:[x.hex() for x in X] for n,X in rows.items()}
    rows[40]=load()[1]
    maps={}
    for n in range(40,46):
        raw=transfers(rows[n],rows.get(n+1,[]))
        print('Slike',n,len(raw)//8,flush=True)
        maps[str(n)]=raw.hex()
    return dict(targets=targets,maps=maps)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zunaj',type=Path)
    parser.add_argument('--obnovi',action='store_true')
    args=parser.parse_args()
    cert=json.loads((ROOT/'od40.json').read_bytes())
    verify(cert,args.zunaj)
    if args.obnovi:
        if not args.zunaj:
            parser.error('Za --obnovi dodaj --zunaj.')
        r=make(args.zunaj)
        check(r['maps']==cert['maps'])
        print('Enake preslikave.')


if __name__=='__main__':
    main()
