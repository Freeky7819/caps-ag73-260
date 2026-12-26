"""Osi 40-kap po poravnavi skupne celice. Samostojna standardna knjižnica."""
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from poravnave40 import blocks,encode,A,N,check

MOVE=[a+bytes(13) for a in A[:81]]
NEG=[MOVE[N[i]] for i in range(81)]


def norm(c,b,g):
    # Za c prazno uporabimo isti predpis na b. Tedaj ni drugega dela.
    s=c.translate(g)
    t=b.translate(g)
    best=None
    for v in s:
        r=bytes(sorted(s.translate(NEG[v])))
        if best is None or r<=best[:len(c)]:
            k=r+bytes(sorted(t.translate(MOVE[v])))
            if best is None or k<best:
                best=k
    return best


def axes(x,G,legs):
    K=(40-len(x))//2+1
    H=[g+bytes(175) for g in G]
    L=[set() for _ in range(K)]
    R=[set() for _ in range(K)]
    for row in sorted(legs):
        n=row[0]
        check(len(row)==41-len(x) and n<K)
        c,b=(row[-n:],row[1:-n]) if n else (row[1:],b'')
        k=norm(c,b,H[0])
        if k not in R[n]:
            L[n].add(k)
            R[n].update(norm(c,b,h) for h in H)
    return L,R


def counts(L,R):
    return [[len(a),len(b)] for a,b in zip(L,R)]


def data():
    d=json.loads((ROOT/'osi40.json').read_bytes())
    check(len(d)==913)
    return d


def verify():
    ref=data()
    digest=sha256()
    tally={}
    for j,x,G,legs in blocks():
        digest.update(encode(x,G,legs))
        c=counts(*axes(x,G,legs))
        check(c==ref[j])
        v=tally.setdefault(len(x),[0,0])
        v[0]+=sum(row[0] for row in c)
        v[1]+=sum(row[1] for row in c)
    check(digest.hexdigest()=='7d2d9fdb22f56cdc103a929b71aa680b81e5f2204460c514912e58ab0a9256a9')
    print('a  leve_osi  desne_osi')
    for a,(l,r) in sorted(tally.items()):
        print(a,l,r)
    print('Skupaj',*(sum(z) for z in zip(*tally.values())))
    print('Vseh 913 tabel osi se ujema.')


if __name__=='__main__':
    verify()
