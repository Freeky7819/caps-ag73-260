"""Pokritje in afina klasifikacija 40-kap v petih razsežnostih.

Izbor rezov je v REZ40. Primerjanje po težišču, sekantah in slikah
baze sledi programu modeli.py Senc za 41, tu brez omejitve obiskov.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import sys
import json
from itertools import combinations
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import meja as m
from face import orbit,N,A,vec,dot
from meja import check
P40=m.profiles(40,20)

@lru_cache(None)
def tables():
    k={p:i for i,p in enumerate(P40)}
    pattern={(a,b):k[m.sort((a,b,40-a-b))] for a in range(21)
             for b in range(21) if a+b>=20}
    masks=[]
    for i in range(243):
        if i>=N[i]:
            continue
        v=vec(i)
        M=[0,0,0]
        for j in range(243):
            M[dot(v,vec(j))]|=1<<j
        masks.append(M[:2])
    check(len(masks)==121)
    return masks,pattern

def hist(x):
    masks,pattern=tables()
    s=sum(1<<j for j in x)
    h=bytearray(len(P40))
    for a,b in masks:
        h[pattern[(s&a).bit_count(),(s&b).bit_count()]]+=1
    return bytes(h)

def verify_example(x,h):
    check(len(x)==len(set(x))==40 and max(x)<243)
    S=set(x)
    check(all(N[A[a][b]] not in S for a,b in combinations(x,2)))
    check(hist(x)==h)

def twenty():
    shapes=orbit()
    check(len(shapes)==8424)
    X=bytes(shapes[0])
    for Y in shapes:
        x=X+bytes(81+y for y in Y)
        yield x
        used=[-1]*81
        for y in Y:
            row=A[y]
            for i in X:
                z=N[row[i]]
                used[z]=y if used[z]==-1 else -2
        for z,r in enumerate(used):
            if r==-2:
                continue
            for y in (Y if r==-1 else (r,)):
                yield X+bytes(81+i for i in Y if i!=y)+bytes([162+z])


from collections import Counter,defaultdict
from stars import E,matrix
THIRD=[bytes(N[y] for y in row) for row in A]

PAD=bytes(13)

def center(X):
    o=0
    for v in X:o=A[o][v]
    return bytes(sorted(X.translate(A[N[o]]+PAD)))

def identify(X):
    sec=[0]*243
    for j,x in enumerate(X):
        row=THIRD[x]
        for y in X[:j]:
            sec[row[y]]+=1
    check(not any(sec[x] for x in X))
    # p in X ima vrednost 21, drugod je največ 20 sekant.
    for x in X:sec[x]=21
    sec=bytes(sec)
    label={}
    cells=defaultdict(list)
    for x in X:
        if not x:continue
        row=THIRD[x]
        k=(sec[N[x]],bytes(sorted(X.translate(row+PAD).translate(sec+PAD))))
        label[x]=k
        cells[k].append(x)
    key=(sec[0],bytes(sorted(sec)),tuple(sorted(label.values())))
    return key,(X,sec,label,cells)

def frame(info):
    X,sec,label,cells=info
    span=[0];parts=[]
    for x in sorted(label,key=lambda k:(len(cells[label[k]]),label[k],k)):
        if x in span:continue
        start=len(span)
        span+=[A[x][k] for k in span]+[A[N[x]][k] for k in span]
        parts.append((label[x],[(j//start,j%start,sec[span[j]]) for j in range(start,len(span))]))
        if len(span)==243:break
    check(len(parts)==5)
    inv=bytearray(243)
    for j,y in enumerate(span):inv[y]=j
    return bytes(inv),parts

def iso(info,pattern,model):
    X=info[0]
    inv,parts=pattern
    Y,sec,_,cells=model
    def search(i,S):
        k,probes=parts[i]
        for y in cells[k]:
            if y in S:continue
            u=A[y];v=A[N[y]]
            for d,j,col in probes:
                if sec[(u if d==1 else v)[S[j]]]!=col:
                    break
            else:
                R=S+S.translate(u+PAD)+S.translate(v+PAD)
                if i==4:
                    g=inv.translate(R+PAD)
                    check(bytes(matrix([g[p] for p in E]))==g)
                    check(bytes(sorted(X.translate(g+PAD)))==Y)
                    return g
                g=search(i+1,R)
                if g is not None:return g
        return None
    return search(0,b'\0')

class Collector:
    def __init__(self):
        self.bins=defaultdict(list)
        self.n=0
        self.extra=0
    def add(self,X):
        x=center(X)
        k,info=identify(x)
        models=self.bins[k]
        if models:
            basis=frame(info)
            for y in models:
                if iso(info,basis,y) is not None:return False
            self.extra+=1
        models.append(info)
        self.n+=1
        return True
    def values(self):
        return sorted(x[0] for group in self.bins.values() for x in group)

def blocks(C):
    from rr101 import models,affine
    R={a:models(a) for a in (17,18,19)}
    x=R[19][0]
    free=set(range(81))-set(x)-{N[A[i][j]] for i,j in combinations(x,2)}
    check(len(free)==1)
    R[20]=[bytes(sorted((*x,*free)))]
    p=orbit()[0]
    check(next(affine(x,p[:-1]),None) is not None)
    check(next(affine(R[20][0],p),None) is not None)
    for a,b,c in C:
        if c<2:
            check(a==20 and b in (19,20))
            continue
        for i,x in enumerate(sorted(R[a])):
            yield a,c,i,x

def maximality(x):
    S=set(range(243))-set(x)-{THIRD[i][j] for i,j in combinations(x,2)}
    def f(u,Y):
        if not Y or len(u)==45:
            return len(u)
        best=len(u)
        while len(u)+len(Y)>best:
            a=min(Y)
            Y.remove(a)
            best=max(best,f(u+bytes([a]),Y-{THIRD[a][j] for j in u}))
        return best
    return f(x,S)

def signature(X):
    from collections import Counter
    types=Counter()
    for x in X:
        h=hist(x)
        verify_example(x,h)
        types[maximality(x),h]+=1
    return types

def load():
    data=json.loads((ROOT/'modeli40.json').read_text('ascii'))
    return data,[bytes.fromhex(x) for x in data['models']]


def verify_catalogue(data,models):
    check(models==sorted(set(models)))
    c=Collector()
    for x in models:
        check(len(x)==40 and max(x)<243 and center(x)==x)
        check(c.add(x))
    S=signature(models)
    hs=sorted(set(h.hex() for n,h in S))
    check(hs==data['histograms'])
    count=[sum(z for (n,h),z in S.items() if n==i) for i in range(40,46)]
    check(sum(count)==len(models))
    print('Razredi',len(models),'histogrami',len(hs),'pari (največja razširitev, histogram)',len(S))
    print('Največja razširitev 40..45',*count)
    many=Counter()
    for (n,h),num in S.items():
        many[h]+=num
    print('Porazdelitev števila razredov na histogram',sorted(Counter(many.values()).items()))
    print('Največ razredov v enem histogramu',max(many.values()))


def check_heads(data,C):
    jobs=list(blocks(C))
    check(len(jobs)==len(data['blocks']))
    counts=Counter()
    for (a,c,i,x),(z,d,k,h) in zip(jobs,data['blocks'],strict=True):
        check((x.hex(),c)==(z,d) and type(k)==int and k>=0 and len(bytes.fromhex(h))==32)
        counts[a,c]+=k
    print('Bloki pri c≥2',len(jobs),'surove kape',sum(counts.values()))
    for (a,c),z in sorted(counts.items()):
        print((a,40-a-c,c),z)
    return jobs


def coverage(data,models,jobs,reader,workers):
    # Vsak primer mora dobiti preverjeno afino preslikavo v svoj model.
    # Enakost histograma za to ni dovolj.
    check(1<=workers<=16)
    c=Collector()
    for x in models:
        check(c.add(x))
    small=0
    for x in twenty():
        small+=1
        check(not c.add(x))
    print('Preverjene slike pri c=0,1',small,flush=True)
    total=0
    with ThreadPoolExecutor(workers) as pool:
        for (a,d,i,x),(_,_,count,h),raw in zip(jobs,data['blocks'],pool.map(reader,jobs),strict=True):
            check(len(raw)==40*count and sha256(raw).hexdigest()==h,(a,d,i))
            for j in range(0,len(raw),40):
                X=raw[j:j+40]
                check(X[:a]==x and len(set(X))==40 and max(X)<243)
                check(not c.add(X),(a,d,i,j//40))
            total+=count
    print('Skupaj preverjene afine slike',total+small)
    print('Vsi bloki in pokritje OK')


def main():
    import rez40
    from zgradi40 import generate
    data,X=load()
    check(len(sys.argv)<=3,'modeli40.py [pot/do/zgradi40|--python [1..16]]')
    C=rez40.verify()
    verify_catalogue(data,X)
    jobs=check_heads(data,C)
    if len(sys.argv)==1:
        print('Preverjeni modeli in glave, popolnost ob izčrpnem pregledu MODELI40.')
        return
    exe=None if sys.argv[1]=='--python' else str(Path(sys.argv[1]).resolve(strict=True))
    workers=int(sys.argv[2]) if len(sys.argv)==3 else 1
    coverage(data,X,jobs,lambda row:generate(row[-1],row[1],exe),workers)


if __name__=='__main__':
    main()
