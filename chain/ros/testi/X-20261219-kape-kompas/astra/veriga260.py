"""Sklep o 260 ob geometrijskih vhodih iz VERIGA260.md. Samo standardna knjižnica."""
from concurrent.futures import ThreadPoolExecutor
from itertools import chain
from pathlib import Path
import argparse
import json
import shlex
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
LAB=ROOT.parents[1]
sys.path.insert(0,str(ROOT))
from veriga261 import V,I,PY,run
Z=LAB/'X-20261220-kape-zunaj'
S=LAB/'X-20261220-kape-smeri-261'


def jobs():
    # Referenca, imenik in argumenti. Vsak program teče v svojem tolmaču.
    yield 'izbor361',V,['isti_vektor.py',str(ROOT/'modeli40.json'),'izbor361.json','--direct']
    yield 'popolni',I,['popolni.py']
    yield 'presek98',ROOT,['presek98.py']
    yield 'vlakna',Z,['vlakna.py']
    for name in """mod9_261 vrh261 rang261 dvojni261 vrh2_261 vrh3_261
                obe261 energija261 vrh4_261 obe98_261 devet261 vrh5_261 vrh6_261
                prag105 prag101i""".split():
        yield name,ROOT,[name+'.py']
    for name in ('skupaj_kj','prvi_i261','sredisce_i'):
        yield name,V,[name+'.py']
    for name in ('prvi_i','obe_sredisci'):
        yield name,S,[name+'.py']
    for name in ('obrobje261','obrobje2_261','razprsenost261','pogostost261','zadnjih261'):
        yield name,ROOT,[name+'.py']


def bridge():
    # Primerjava množic med vejama in pokritja vseh primerov. Ni branja sklepa iz besedila.
    from snop261 import first,check,ALL
    from vrh6_261 import previous,REST
    from obrobje261 import start,SKIP
    from obrobje2_261 import whole
    from razprsenost261 import H
    from stikpqr import groups,data,validate,selection
    C=first()
    B=previous()
    n=sum(H)
    check(len(set(ALL))==507 and {sum(t) for t in ALL}=={n})
    check(len(C)==len(B)==136 and C-B==REST)
    check(max(C-B)==H and H<(102,100,59))
    sys.path.insert(0,str(V))
    import skupaj_kj as kj
    sys.path.insert(0,str(S))
    import prvi_i as pi
    import obe_sredisci as os
    for module,path in ((kj,V),(pi,S),(os,S)):
        check(Path(module.__file__).resolve().parent==path.resolve())
    check(kj.N==n and C==kj.critical(n)-kj.EXCEPT and kj.EXCEPT==pi.EXCEPT==os.EXCEPT)
    check(sorted(C)[:4]==[kj.K,kj.J,pi.I,H] and os.H==H)
    check(set(sorted(C)[:4])==REST)
    check(pi.REMOVED==os.SKIP|{(101,97,63)})
    check(start()==B|{SKIP} and len(start())==137 and os.SKIP<=start()-C)
    check(len(whole())==205 and whole()&C==B&C)
    for name in ('razprsenost261','pogostost261','zadnjih261'):
        records=json.loads((ROOT/(name+'.json')).read_bytes())
        check(all(all(tuple(p) in ALL for p,b in record[3]) for record in records))
    cert=json.loads((ROOT/'stikpqr.json').read_bytes())
    tags=selection(V/'izbor361.json')
    check(sorted(cert['labels'])==tags)
    rows=validate(cert,groups(tags),data())
    print('Izbor za STIKPQR',len(tags),'blokov',len(rows))
    print('Ista C v obeh vejah. Od',len(C),'v C splošno izločenih',len(C&B))
    print('Od preostanka',sorted(REST),'prvi K, J in I niso mogoči.')
    print('Vsaj en H. Število splošnih prepovedi za oba preizkusa H',len(start()),len(whole()))
    return n


def intervals(lines):
    # Preberi preverjene intervale iz celotnega izpisa posameznega overitelja.
    seen={True:set(),False:set()}
    for line in lines:
        if not line.startswith(('S=0 h ','S≠0 h ')):
            continue
        tag,key,lo,hi,label,m,op,v=line.split()
        lo,hi=int(lo),int(hi)
        if not (1<=lo<=hi<=1093 and label=='mrež' and op=='maksimum' and int(m)>0 and int(v)<0):
            raise ValueError(line)
        s=seen[tag=='S=0']
        block=set(range(lo,hi+1))
        if block&s:
            raise ValueError('Prekrivanje intervalov')
        s.update(block)
    for flag,s in seen.items():
        missing=set(range(1,1094))-s
        if missing:
            raise ValueError((flag,sorted(missing)))
        print('S=0' if flag else 'S≠0','preverjenih vrednosti h',len(s),'nepokritih',len(missing))


def verify(workers):
    print('Pogojni sklep ob klasifikaciji in geometriji iz VERIGA260.md.',flush=True)
    todo=list(jobs())
    priority=['presek98','obe261','obrobje2_261','vrh6_261','vrh5_261',
              'skupaj_kj','dvojni261','obe98_261','obrobje261','vrh4_261']
    def key(job):
        return priority.index(job[0]) if job[0] in priority else len(priority)
    if len({q[0] for q in todo})!=len(todo):
        raise ValueError('Podvojen program')
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures={q[0]:pool.submit(run,q) for q in sorted(todo,key=key)}
        results={}
        for name,folder,args in todo:
            lines=futures[name].result()
            print('---',name,len(lines))
            print(*lines,sep='\n',flush=True)
            results[name]=lines
    n=bridge()
    intervals(chain.from_iterable(results[k] for k in ('razprsenost261','pogostost261','zadnjih261')))
    print('Preverjenih programov',len(results))
    print('Ob vhodih VERIGA260.md je a(7) <=',n-1)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-j',type=int,choices=range(1,17),default=1)
    parser.add_argument('--seznam',action='store_true')
    a=parser.parse_args()
    if a.seznam:
        for i,(name,folder,args) in enumerate(jobs(),1):
            print(i,folder,shlex.join(PY+args))
    else:
        verify(a.j)
