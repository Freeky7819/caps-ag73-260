"""Vse 101–112-kape v F3^6 po številu maksimalnih nadkap. Glej NAD101.md."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from blizu import A,ALL,ADD,NEG,stabilizers,check
from burnside import contained,cycles


def pairs(y):
    return [(x,z) for x,z in combinations(sorted(A),2) if NEG[ADD[x][z]]==y]


def affine_orbits(mapping,y):
    # r dodatnih izbrisov, od tega j na drugi strani iste sekante.
    edges=pairs(y)
    singles=set(A)-{v for edge in edges for v in edge}
    check(len(edges)==10 and len(singles)==92 and mapping[y]==y)
    fixed=Counter({(0,0):1})
    def factor(t,k,choices):
        nonlocal fixed
        prod=Counter()
        for (r,j),v in fixed.items():
            prod[r,j]+=choices*v
            if r+t<=2:
                prod[r+t,j+k]+=v
        fixed=prod
    todo=set(edges)
    while todo:
        edge=min(todo)
        v,w=edge
        t=0
        while True:
            todo.remove(tuple(sorted((v,w))))
            v,w=mapping[v],mapping[w]
            t+=1
            if v in edge:
                check({v,w}==set(edge))
                break
        factor(t,t,2*int(v==edge[0]))
    for size in cycles(singles,mapping):
        factor(size,0,1)
    return fixed


def exceptions():
    result=Counter()
    for y,stab in stabilizers():
        count=Counter()
        for m in stab:
            count.update(affine_orbits(m,y))
        check(all(z%len(stab)==0 for z in count.values()))
        for (r,j),total in count.items():
            result[103-r,j]+=total//len(stab)
    return result


def examples():
    # Za vsako možno število maksimalnih razširitev pri 101.
    edges=pairs(1)
    v=sorted(set(A)-{p for e in edges for p in e})
    for j in (0,1,2):
        deleted={x for x,w in edges}|{w for x,w in edges[:j]}|set(v[:2-j])
        yield sorted((set(A)-deleted)|{1})
    deleted={x for x,w in edges}|{edges[0][1]}
    yield sorted(set(A)-deleted)


def direct(x):
    X=set(x)
    check(len(x)==len(X)==101 and X<=set(ALL))
    holes=set(ALL)-X
    for a,b in combinations(X,2):
        t=NEG[ADD[a][b]]
        check(t not in X)
        holes.discard(t)
    check(len(holes)<=12)
    full=[]
    for n in range(len(holes),-1,-1):
        for u in combinations(sorted(holes),n):
            Y=set(u)
            if any(Y<=Z for Z in full):
                continue
            if all(NEG[ADD[a][b]] not in X|Y for a,b in combinations(u,2)):
                full.append(Y)
    return sorted(101+len(Z) for Z in full)


def different():
    # Dva različna dodatka dasta različni komponenti 10-kocke.
    e,f=pairs(1),pairs(41)
    common={v for p in e for v in p}&{v for p in f for v in p}
    check(len(common)==5)
    for y,edges in ((1,e),(41,f)):
        D={a if a in common or b not in common else b for a,b in edges}
        check(len(D)==10 and common<=D)
        yield sorted((set(A)-D)|{y})


def cubes(data):
    u,v=data
    check(data==list(different()))
    for x in data:
        S=set(x)
        check(len(S)==len(x)==103)
        hits={NEG[ADD[a][b]] for a,b in combinations(x,2)}
        check(not hits&S and S|hits==set(ALL))
    size=len(set(u)&set(v))
    check(size==97)
    print('Presek popolnih 103 iz različnih komponent',size)
    print('Na posamezno 112-kapo',616,'komponent po',2**10,'oglišč, skupaj',616*2**10)


def compute():
    B={y:{p for e in pairs(y) for p in e} for y in set(ALL)-set(A)-{0}}
    check(len(B)==616 and all(len(z)==20 for z in B.values()))
    check(len(pairs(0))==56)
    check(max(len(u&v) for u,v in combinations(B.values(),2))==5)
    inside=contained()
    other=exceptions()
    table=[]
    for n in range(101,113):
        # Pri vsebovanem rezu lahko morebitni dodatek enolično obnovimo.
        row=Counter()
        row[1]=inside[112-n]-sum(other[n+1,j] for j in range(3))
        for j in range(3):
            row[2**j]+=other[n,j]
            row[1+2**j]+=other[n+1,j]
        check(all(t>=0 for t in row.values()) and not row[5])
        table.append([n,*[row[i] for i in range(1,5)],sum(row.values())])
    return [[n,j,c] for (n,j),c in sorted(other.items()) if c],table


def verify():
    cert=json.loads((ROOT/'nad101.json').read_bytes())
    X=cert['examples']
    check(sorted(X)==sorted(examples()))
    ex=sorted(direct(x) for x in X)
    check(ex==sorted([[103],[103,103],[103,103,103,103],[103,103,112]]))
    print('Štirje primeri pri 101, velikosti nadkap',ex)
    cubes(cert['different'])
    extra,table=compute()
    check(extra==cert['exceptional'] and table==cert['classes'])
    old={int(l.split()[0]):int(l.split()[-1])
         for l in (ROOT/'stevila.txt').read_text('ascii').splitlines()[1:]}
    print('Z enim dodatkom po n, dvojnih izbrisih in številu razredov',extra)
    print('n ena dve tri štiri skupaj')
    for row in table:
        check(old[row[0]]==row[-1])
        print(*row)
    print('Ob STIKPQR, PRESEK in grupi iz BLIZU. Največ nadkap pri 101 je',max(map(len,ex)))


if __name__=='__main__':
    verify()
