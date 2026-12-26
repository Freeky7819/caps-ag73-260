"""Različne kape z enakim histogramom. Popolnoma samostojen izračun."""
import json
from pathlib import Path
from itertools import product,combinations
from collections import Counter

V=list(product(range(3),repeat=5))
I=range(3)


def check(ok):
    if not ok:
        raise ValueError('neuspešna preverba')


def point(i):
    return tuple(i//3**j%3 for j in range(5))


def num(x):
    return sum(a*3**j for j,a in enumerate(x))


def third(x,y):
    return tuple((-a-b)%3 for a,b in zip(x,y))


def centroid(X):
    check(len(X)%3==1)
    return tuple(sum(t)%3 for t in zip(*X))


def dot(u,x):
    return sum(a*b for a,b in zip(u,x))%3


def normals():
    return [v for v in V if v<third(v,(0,)*5)]


def info(row):
    X={point(i) for i in bytes.fromhex(row)}
    check(len(X)==40 and len(row)==80)
    sec=Counter(third(x,y) for x,y in combinations(X,2))
    check(not X.intersection(sec))
    free=set(V)-X-set(sec)
    # Dokaz točne največje razširitve za obe izbrani dvojici.
    if len(free)<=2:
        check(not any(third(x,y) in X for x,y in combinations(free,2)))
    dirs=[]
    for u in normals():
        r=Counter(dot(u,x) for x in X)
        dirs.append(tuple(r[j] for j in I))
    check(len(dirs)==121)
    H=Counter(tuple(sorted(v,reverse=True)) for v in dirs)
    labels=tuple(sorted(tuple(sorted(sec[third(p,q)] for q in X if p!=q)) for p in X))
    return X,dirs,H,free,sec[centroid(X)],labels


def rank(vs):
    W={(0,)*5}
    for v in vs:
        W={tuple((a+j*b)%3 for a,b in zip(w,v)) for j in I for w in W}
    return next(i for i in range(6) if 3**i==len(W))


def checkpair(rows,k):
    (A,a,H,F,s,_),(B,b,K,G,t,_)=map(info,rows)
    check(H==K and not F and len(G)==k)
    check(centroid(A)==centroid(B) and s==t)
    print('Skupne točke',len(A&B),'sekante skozi težišče',s)
    print('Največji razširitvi',len(A)+len(F),len(B)+len(G),'dodatki',sorted(map(num,G)))
    if k==1:
        X=A-B
        check(len(X)==4)
        o=centroid(X)
        check({third(o,x) for x in X}==B-A)
        x,*Y=X
        check(rank([tuple((i-j)%3 for i,j in zip(y,x)) for y in Y])==3)
        check(all((r-z)%3==0 for p,q in zip(a,b) for r,z in zip(p,q)))
        print('Zamenjava',sorted(map(num,X)),'v',sorted(map(num,B-A)),'središče',num(o))
        print('Ista označena meritev',sum(p==q for p,q in zip(a,b)))
        print('Ista urejena trojica',sum(sorted(p)==sorted(q) for p,q in zip(a,b)))
        print('Isti trije ostanki po modulu 3',len(a))


def main():
    data=json.loads(Path(__file__).with_suffix('.json').read_text('ascii'))
    checkpair(data['plus1'],1)
    checkpair(data['plus2'],2)
    H=None
    classes=set()
    for row in data['many']:
        X,_,h,_,s,sig=info(row)
        if H is None:
            H=h
        check(h==H and centroid(X)==(0,)*5 and s==4)
        classes.add(sig)
    check(len(classes)==len(data['many'])==68)
    print('En histogram, vsaj',len(classes),'afinih razredov')


if __name__=='__main__':
    main()
