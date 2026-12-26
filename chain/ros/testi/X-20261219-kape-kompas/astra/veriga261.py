"""Od geometrijskih vhodov v VERIGA261.md do meje v sedmih razsežnostih."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import shlex
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
LAB=ROOT.parents[1]
V=LAB/'X-20261220-kape-skupna-forma'
I=LAB/'X-20261220-kape-isti-dvig'
PY=[sys.executable,'-I','-S','-B','-X','utf8']
sys.path.insert(0,str(ROOT))

STEPS="""presek98 center262 vrh262 vrh107 dve102 blizu101 vrh106 mesani101
vrh105 vrh104 oba103 stiri103 nekrit262 rob104 vez98 plast94 jedro97 dvojni97
pogoj100 prvi101""".split()


def jobs():
    # Ime reference, imenik, argumenti za ločen tolmač.
    yield 'izbor361',V,['isti_vektor.py',str(ROOT/'modeli40.json'),'izbor361.json','--direct']
    yield 'popolni',I,['popolni.py']
    for name in STEPS:
        yield name,ROOT,[name+'.py']
    yield 'kratek_rob',V,['kratek_rob.py']


def run(q):
    name,folder,args=q
    proc=subprocess.run(PY+args,cwd=folder,stdout=subprocess.PIPE,check=True)
    lines=proc.stdout.decode('utf8').strip().splitlines()
    ref=(folder/'rezultati'/(name+'.txt')).read_text('utf8').strip().splitlines()
    if not ref or lines!=ref:
        raise ValueError(('razlika v izpisu',name))
    return lines


def bridge():
    # Primerjaj dejanski množici, tudi zunaj kritičnega seznama.
    import pas85
    from stikpqr import groups,data,validate,selection
    from meja import check
    C=set(pas85.center262.verify())
    B=pas85.before(C)
    sys.path.insert(0,str(V))
    import kratek_rob as edge
    check(Path(edge.__file__).resolve().parent==V.resolve())
    edge.validate()
    check(B==edge.BAN and C==edge.critical(262)-{edge.R})
    E,F,G,L=((101,b,161-b) for b in (101,100,99,98))
    large={E,F,G,L}
    small=set(edge.CERT)
    check(C-B==large|small and len(C)==132 and len(B)==156)
    check(min(large)>max(small))
    print('Enaki množici C in B na obeh straneh.',len(C),len(B))
    print('Preostali profili',sorted(C-B,reverse=True))
    cert=json.loads((ROOT/'stikpqr.json').read_bytes())
    tags=selection(V/'izbor361.json')
    check(sorted(cert['labels'])==tags)
    D=groups(tags)
    rows=validate(cert,D,data())
    print('Ista izbira 361, skupin',len(D),'blokov',len(rows))
    return C,B,large,small


def verify(workers=1):
    print('Pogojni sklep ob klasifikaciji in geometriji iz VERIGA261.md.',flush=True)
    todo=list(jobs())
    # Vsa dokazila so fiksna. Sprotnih izpisov drugih računov ne berejo.
    with ThreadPoolExecutor(max_workers=workers) as pool:
        priority=['presek98','kratek_rob','prvi101','pogoj100']
        futures={q[0]:pool.submit(run,q) for q in sorted(
            todo,key=lambda r:priority.index(r[0]) if r[0] in priority else len(priority))}
        for name,folder,args in todo:
            lines=futures[name].result()
            print('---',name,len(lines))
            print(*lines,sep='\n',flush=True)
    C,B,large,small=bridge()
    n=262
    if {sum(p) for p in C}!={n}:
        raise ValueError('velikost')
    print('E, F, G, L kot prve zahtevajo oddaljeno 101-kapo, izključeno s STIKPQR.')
    print('K, J, I, H kot prve odpadejo s KRATEK_ROB.')
    pending=C-B-large-small
    if pending:
        raise ValueError(pending)
    print('Neobravnavanih prvih profilov',len(pending))
    print('Ob vhodih VERIGA261.md je a(7) <=',n-1)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-j',type=int,choices=range(1,17),default=1)
    parser.add_argument('--seznam',action='store_true')
    args=parser.parse_args()
    if args.seznam:
        for name,folder,argv in jobs():
            print(folder,shlex.join(PY+argv))
        return
    verify(args.j)


if __name__=='__main__':
    main()
