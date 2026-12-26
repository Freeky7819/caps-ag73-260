"""Mreže R,R pri 101. Dokaz in geometrijski vhod sta v RR101.md."""
from pathlib import Path
import sys
import json
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import combinations

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from stici import affine,check,A,N
import petrr


def models(a):
    if a==17:
        from sedemnajst import classes
    else:
        from lice18 import classes
    X=sorted(classes())
    check(len(X)==(143 if a==17 else 20))
    if a<=18:
        return X
    check(a==19)
    result=[]
    for x in X:
        F=set(range(81))-set(x)-{N[A[i][j]] for i,j in combinations(x,2)}
        for w in sorted(F):
            y=bytes(sorted((*x,w)))
            if all(next(affine(y,t),None) is None for t in result):
                result.append(y)
    check(len(result)==1)
    return result


def group(x):
    G=list(affine(x,x))
    check(G and all({g[t] for t in x}==set(x) for g in G))
    return G


def run(exe,x,G,grid,kind):
    src=[len(x),*x,len(G)]
    for g in G:
        src.extend(g)
    src.append(len(grid))
    for a,b,c,d in grid:
        check(a==len(x))
        src.extend([b,c,d])
    p=subprocess.run([exe,kind],input=' '.join(map(str,src)).encode('ascii'),
                     check=True,stdout=subprocess.PIPE)
    return [[x.hex(),len(G),*map(int,r.split())] for r in p.stdout.splitlines()]


def checkrows(rows,grid,kind,exe,workers):
    check(1<=workers<=16 and len(grid)==len(set(map(tuple,grid))))
    table=defaultdict(list)
    for r in rows:
        check(len(r)==12 and type(r[0])==str)
        check(all(type(k)==int and k>=0 for k in r[1:]))
        x=bytes.fromhex(r[0])
        check(x.hex()==r[0] and r[2]==len(x))
        check(r[6]*r[7]>=r[8] and r[9]>=r[8]>=r[10] and r[11]==0)
        table[x].append(r)
    jobs={}
    with ThreadPoolExecutor(workers) as pool:
        for a in sorted(set(w[0] for w in grid)):
            X=models(a)
            sub=sorted(w for w in grid if w[0]==a)
            for x in X:
                G=group(x)
                h=sorted(table.pop(x))
                check([r[:6] for r in h]==[[x.hex(),len(G),*w] for w in sub])
                if exe:
                    jobs[pool.submit(run,exe,x,G,sub,kind)]=h
        check(not table)
        for job in as_completed(jobs):
            check(job.result()==jobs[job])
    print('Pregled',kind,'celotna ponovitev' if exe else 'glave in seštevki arhiva')
    print('a  bloki  pari  po_filtrih  vozlišča  priče  odprto')
    for a in sorted({w[0] for w in grid})+['vse']:
        rr=[r for r in rows if r[2]==a or a=='vse']
        print(a,len(rr),sum(r[6]*r[7] for r in rr),*[sum(r[i] for r in rr) for i in range(8,12)])


def verify():
    check(len(sys.argv) in (1,2,3))
    exe=str(Path(sys.argv[1]).resolve()) if len(sys.argv)>1 else None
    workers=int(sys.argv[2]) if len(sys.argv)>2 else 1
    petrr.verify()
    grid=json.loads((ROOT/'petrr.json').read_text('ascii'))['RR'][3]
    rows=json.loads((ROOT/'rr101.json').read_text('ascii'))
    check(all(r[-2]==0 for r in rows))
    checkrows(rows,grid,'RRD',exe,workers)
    if not exe:
        print('Pogojno ob pravilnosti izčrpnega geometrijskega pregleda rr101.cpp.')
    print('Ob vhodih PETRR vsaka oddaljena 101-kapa potrebuje smer (40,40,21) ali (40,39,22).')


if __name__=='__main__':
    verify()
