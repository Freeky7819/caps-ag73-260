"""Vsak dovolj velik rez vsake 40-kape poravnamo na skupno predlogo v F3^4."""
import sys
import json
import lzma
import struct
from hashlib import sha256
from pathlib import Path
from itertools import combinations
from collections import Counter,defaultdict

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from stars import A,N,E,matrix
from stici import affine,check
from lice18 import sig
from modeli40 import verify_example,hist


def prep():
    out=[]
    for d in range(1,243):
        if d>N[d]:
            continue
        j=next(p for p in E if d//p%3)
        dot=bytes(sum(d//p%3*(x//p%3) for p in E)%3 for x in range(243))+bytes(13)
        proj=bytes(x%j+x//(j*3)*j for x in range(243))+bytes(13)
        out.append((dot,proj))
    check(len(out)==121)
    return out


def models(ref):
    raw=(ROOT/'modeli40.json').read_bytes().replace(b'\r\n',b'\n')
    check(sha256(raw).hexdigest()==ref)
    table=json.loads(raw)
    values=[bytes.fromhex(z) for z in table['models']]
    check(len(set(values))==len(values)==6326)
    H=set()
    for x in values:
        h=hist(x)
        verify_example(x,h)
        H.add(h)
    check(H==set(map(bytes.fromhex,table['histograms'])) and len(H)==4467)
    return values


def distinct(tiles):
    buckets=defaultdict(list)
    for x in tiles:
        check(16<=len(x)<=20 and max(x)<81 and bytes(sorted(set(x)))==x)
        check(all(N[A[t][u]] not in x for t,u in combinations(x,2)))
        # Teža sekant je afina invarianta. Po izenačenju preverimo afino ekvivalenco.
        B=buckets[len(x),sig(x)]
        for y in B:
            check(next(affine(x,y),None) is None)
        B.append(x)
    check(Counter(map(len,tiles))=={16:748,17:143,18:20,19:1,20:1})


def automorphisms(x):
    G=list(affine(x,x))
    check(bytes(range(81)) in G)
    for g in G:
        check({g[t] for t in x}==set(x))
        h=g[0]
        M=matrix([A[N[h]][g[j]] for j in E[:4]])
        check(g==bytes(A[h][i] for i in M))
    return G


def aligned():
    info=json.loads((ROOT/'poravnave40.json').read_bytes())
    tiles=list(map(bytes.fromhex,info['templates']))
    distinct(tiles)
    data=models(info['models_sha256'])
    raw=(ROOT/'poravnave40.xz').read_bytes()
    check(sha256(raw).hexdigest()==info['transports_sha256'])
    stream=struct.iter_unpack('<H5B',lzma.decompress(raw))
    result=[set() for _ in tiles]
    D=prep()
    counts=Counter()
    for x in data:
        for dot,proj in D:
            u=x.translate(dot)
            large=[i for i in (0,1,2) if u.count(i)>=16]
            if not large:
                continue
            X=[[],[],[]]
            for i,z in zip(u,x.translate(proj)):
                X[i].append(z)
            for i in large:
                j,w,*p=next(stream)
                check(j<len(tiles) and max(w,*p)<81)
                M=matrix([A[N[w]][h] for h in p])
                g=bytes(A[w][t] for t in M)+bytes(175)
                check(bytes(sorted(bytes(X[i]).translate(g)))==tiles[j])
                b=bytes(X[(i+1)%3]).translate(g)
                c=bytes(X[(i+2)%3]).translate(g)
                if len(b)<len(c):
                    b,c=c,b
                check(len(b)<=20)
                B,C=bytes(sorted(b)),bytes(sorted(c))
                result[j].add(bytes([len(c)])+B+C)
                if len(b)==len(c):
                    result[j].add(bytes([len(c)])+C+B)
                counts[len(tiles[j])]+=1
    check(next(stream,None) is None)
    absent=[(i,x.hex()) for i,x in enumerate(tiles) if not result[i]]
    check(len(absent)==4 and all(len(tiles[i])==16 for i,h in absent))
    print('Predloge brez poravnave',absent)
    check(counts=={16:295770,17:117822,18:100048,19:2781,20:706})
    print('Modeli 40',len(data),'predloge',len(tiles),'poravnave',sum(counts.values()))
    print('a  predloge  pojavitve  različni_zapisi_sosednjih_nivojev')
    for a in range(16,21):
        R=[i for i,x in enumerate(tiles) if len(x)==a]
        print(a,len(R),counts[a],sum(len(result[i]) for i in R))
    return tiles,result


def encode(x,G,legs):
    row=[len(x),*x,len(G)]
    for g in G:
        row.extend(g)
    row.append(len(legs))
    for z in sorted(legs):
        row.extend(z)
    return (' '.join(map(str,row))+'\n').encode('ascii')


def blocks():
    tiles,result=aligned()
    for j,(x,legs) in enumerate(zip(tiles,result)):
        G=automorphisms(x)
        yield j,x,G,legs


def verify():
    digest=sha256()
    groups=Counter()
    for j,x,G,legs in blocks():
        digest.update(encode(x,G,legs))
        groups[len(x)]+=len(G)
    print('Vsote velikosti grup',sorted(groups.items()))
    check(digest.hexdigest()=='7d2d9fdb22f56cdc103a929b71aa680b81e5f2204460c514912e58ab0a9256a9')
    print('SHA-256 zaporedja vhodov za osi',digest.hexdigest())
    print('Vse preslikave in različnost predlog OK. Popolnost MODELI40 je vhod.')


if __name__=='__main__':
    verify()
