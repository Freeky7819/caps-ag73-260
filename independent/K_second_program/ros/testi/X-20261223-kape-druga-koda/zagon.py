#!/usr/bin/env python3
"""Razdelitev dela in kontrolne točke za Ubuntu, samo standardna knjižnica."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import random
import resource
import sqlite3
import subprocess
import sys
import time
from collections import namedtuple
from contextlib import closing
from preveri import verify
from vhod import VHOD

BUILD=Path('.build')
BIN=BUILD/'druga'
DATA=BUILD/'podatki'
CAT=BUILD/'katalog'
PLAN=BUILD/'nacrt'
STAMP=BUILD/'podpis'
BLOCK=65536
Group=namedtuple('Group','lo hi mass ids')
FILES=[VHOD/'kape40.json',VHOD/'mreze361.json']
SOURCES=[Path('druga.cpp'),*sorted(Path('.').glob('*.hpp')),
         *map(Path,('zagon.py','vhod.py','preveri.py','zgradi.py'))]

def check(ok,why):
    if not ok:
        raise ValueError(why)

def sha(path):
    # Kanonični zaključki vrstic tudi pri vhodih iz delovnega drevesa Windows.
    h=hashlib.sha256()
    with path.open('rb') as f:
        for buf in iter(lambda:f.read(1048576),b''):
            h.update(buf if path==BIN else buf.replace(b'\r',b''))
    return h.hexdigest()

def fingerprint():
    raw={x.name:sha(x) for x in FILES+SOURCES+[DATA,CAT,PLAN]}
    key=hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest()
    return {'serija':key,'datoteke':raw,'program':sha(BIN)}

def prepare():
    check([sha(x) for x in FILES]==[
        '48d1cadddf1106a57420e6ce9472a4127b2baff8dd357dfcb20acd173a731f78',
        'e07f5a7ae8894db5a4196e47ac463866d3f82a7506a09e44c93b869fa3a1738b'],
        'Vhoda se razlikujeta od izhodišča')
    if not BIN.exists() or any(p.stat().st_mtime>BIN.stat().st_mtime
                               for p in SOURCES if p.suffix in ('.hpp','.cpp')):
        subprocess.run(['bash','zazeni.sh','prevod'],check=True)
    start=time.monotonic()
    with DATA.open('wb') as out:
        subprocess.run([sys.executable,'-B','vhod.py'],stdout=out,check=True)
    with CAT.open('wb') as out, DATA.open('rb') as inp:
        subprocess.run([BIN,'pripravi'],stdin=inp,stdout=out,check=True)
    with PLAN.open('wb') as out:
        subprocess.run([BIN,'plan',DATA,CAT],stdout=out,check=True)
    stamp=fingerprint()
    STAMP.write_text(json.dumps(stamp,sort_keys=True)+'\n')
    print(f'Priprava {time.monotonic()-start:.3f} s | največji RSS otroka '
          f'{resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss} KiB')
    print(STAMP.read_text().strip())

def schedule():
    stamp=fingerprint()
    check(json.loads(STAMP.read_text())==stamp,'Sprememba po pripravi, znova uporabi prevod in pripravi')
    groups=[]
    blocks=[]
    end=0
    with PLAN.open() as f:
        for line in f:
            a,b,mass,cls,y,u,flip,*ids=map(int,line.split())
            check(a==end and a<b and mass>0 and ids and len(ids)==len(set(ids)),'Prelom načrta')
            g=len(groups)
            groups.append(Group(a,b,mass,ids))
            blocks.extend((start,min(b,start+BLOCK),g) for start in range(a,b,BLOCK))
            end=b
    check(groups and set(i for gr in groups for i in gr.ids)==set(range(361)),'Indeksi tabel')
    return stamp['serija'],groups,blocks

def parse(line):
    vals=list(map(int,line.split()))
    idx,a,b,cases,weight,domains,nodes,leaves,checks,exact,n=vals[:11]
    check(n>=0 and len(vals)==11+n*102 and 0<=domains<=cases and 0<=leaves<=nodes
          and checks==leaves and 0<=exact<=checks and weight>=cases,'Poškodovan rezultat')
    return vals[:11],[(vals[k],vals[k+1:k+102]) for k in range(11,len(vals),102)]

def run(ranges,threads):
    if not ranges:
        return
    check(threads>0,'Število niti')
    env=dict(os.environ,OMP_NUM_THREADS=str(threads),OMP_DYNAMIC='FALSE')
    expected={i:(a,b) for i,a,b in ranges}
    start=time.monotonic()
    with subprocess.Popen([BIN,'deli',DATA,CAT],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                          text=True,env=env) as proc:
        try:
            for i,a,b in ranges:
                print(i,a,b,file=proc.stdin)
            proc.stdin.close()
            for line in proc.stdout:
                vals,witnesses=parse(line)
                i,a,b=vals[:3]
                check(expected.pop(i,None)==(a,b),'Podvojen ali tuj interval')
                for table,t in witnesses:
                    print(json.dumps({'tabela':table,'T':t}),flush=True)
                    verify(table,t)
                yield line.strip(),vals
            check(proc.wait()==0 and not expected,'Nepopoln izhod delavca')
        finally:
            if proc.poll() is None:
                proc.terminate()
    print(f'Proces {time.monotonic()-start:.3f} s | največji RSS otroka '
          f'{resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss} KiB')

def sample(args,series,groups,blocks):
    total=groups[-1].hi
    check(0<args.okna and 0<args.sirina and args.sirina*args.okna<total,'Velikost vzorca')
    rng=random.Random(args.seme)
    # Eno okno iz vsakega enako dolgega sloja. Nikoli ga ne štejemo med dokončane bloke.
    ranges=[]
    for i in range(args.okna):
        lo=total*i//args.okna
        hi=total*(i+1)//args.okna
        a=rng.randrange(lo,hi-args.sirina+1)
        ranges.append((i,a,a+args.sirina))
    print(f'Vzorec {series} | seme {args.seme} | {args.okna} × {args.sirina} '
          f'od {total} parov | niti {args.niti}',flush=True)
    counts=[0]*8
    for line,vals in run(ranges,args.niti):
        if args.surovo:
            print(line)
        for i,k in enumerate(vals[3:]):
            counts[i]+=k
    print('primeri masa domene vozlišča listi razdalje izčrpne priče')
    print(*counts)
    print('NEODLOČENO | vzorec se ne vpisuje med opravljene dele')

def partpath(folder,i,n):
    return folder/f'del-{i}-od-{n}.sqlite'

def setup(db,series,i,n):
    with db:
        db.execute('create table if not exists meta (id integer primary key, key text, part integer, n integer)')
        db.execute('create table if not exists done (id integer primary key, line text, hash text)')
        db.execute('insert or ignore into meta values (1,?,?,?)',(series,i,n))
    check(list(db.execute('select * from meta'))==[(1,series,i,n)],'Tuja kontrolna točka')

def checksum(series,line):
    return hashlib.sha256((series+' '+line).encode()).hexdigest()

def part(args,series,groups,blocks):
    i,n=map(int,args.delitev.split('/'))
    check(0<=i<n<=len(blocks),'Delitev je 0/n do (n−1)/n')
    args.mapa.mkdir(exist_ok=True,parents=True)
    path=partpath(args.mapa,i,n)
    # Ločena datoteka za zaklep, da ne posegamo v zaklepe SQLite.
    with path.with_suffix('.lock').open('a') as lock, closing(sqlite3.connect(path)) as db:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        db.execute('pragma synchronous=FULL')
        setup(db,series,i,n)
        done={j for j, in db.execute('select id from done')}
        todo=[(j,*blocks[j][:2]) for j in range(i,len(blocks),n) if j not in done]
        if args.najvec is not None:
            check(args.najvec>=0,'Meja blokov')
            todo=todo[:args.najvec]
        print(f'Del {i}/{n} | že zapisano {len(done)} | v tem zagonu {len(todo)}',flush=True)
        for k,(line,vals) in enumerate(run(todo,args.niti),1):
            j=vals[0]
            a,b,g=blocks[j]
            check(vals[3]==(b-a)*len(groups[g].ids),'Število primerov v bloku')
            with db:
                db.execute('insert into done values (?,?,?)',(j,line,checksum(series,line)))
            if k%1000==0:
                print(f'Del {i}/{n} | shranjeno {k} od {len(todo)}',flush=True)
    audit(args.mapa,n,series,groups,blocks)

def audit(folder,n,series,groups,blocks):
    check(0<n<=len(blocks),'Število delov')
    seen=set()
    mass=[0]*len(groups)
    count=[0]*len(groups)
    complete=0
    matches=0
    expected={partpath(folder,i,n) for i in range(n)}
    check(set(folder.glob('*.sqlite'))<=expected,'Dodatna ali napačno poimenovana baza')
    for i in range(n):
        path=partpath(folder,i,n)
        if not path.exists():
            continue
        with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
            check(list(db.execute('select * from meta'))==[(1,series,i,n)],'Tuja serija ali delitev')
            rows=0
            for j,line,digest in db.execute('select * from done'):
                check(checksum(series,line)==digest and j not in seen and 0<=j<len(blocks)
                      and j%n==i,'Pokvarjen, podvojen ali tuj blok')
                vals,witnesses=parse(line)
                a,b,g=blocks[j]
                check(vals[:4]==[j,a,b,(b-a)*len(groups[g].ids)],'Meje bloka')
                for index,t in witnesses:
                    check(index in groups[g].ids,'Priča iz druge skupine')
                    print(json.dumps({'tabela':index,'T':t}),flush=True)
                    verify(index,t)
                    matches+=1
                seen.add(j)
                rows+=1
                mass[g]+=vals[4]
                count[g]+=vals[3]
            complete+=rows==len(range(i,len(blocks),n))
    remaining=0
    for g,p in enumerate(groups):
        missing=(p.hi-p.lo)*len(p.ids)-count[g]
        check(missing>=0 and (mass[g]==p.mass if not missing else mass[g]<p.mass),
              f'Neujemanje dvojnega štetja pri skupini {g}')
        remaining+=missing
    ok=complete==n and len(seen)==len(blocks) and not remaining
    print(f'Deli {complete}/{n} | bloki {len(seen)}/{len(blocks)} | vsi natanko enkrat '
          f'{"DA" if ok else "NE"} | odprti primeri {remaining} | masa {sum(mass)}/'
          f'{sum(p.mass for p in groups)} | priče {matches}')
    print('K OVRŽENA' if matches else 'K DOKAZANA POD H1 IN H2' if ok else 'NEODLOČENO')
    return ok

def main():
    parser=argparse.ArgumentParser()
    commands=parser.add_subparsers(dest='cmd',required=True)
    commands.add_parser('pripravi')
    s=commands.add_parser('vzorec')
    s.add_argument('--okna',type=int,default=1024)
    s.add_argument('--sirina',type=int,default=128)
    s.add_argument('--seme',type=int,default=260)
    s.add_argument('--surovo',action='store_true')
    d=commands.add_parser('del')
    d.add_argument('delitev')
    d.add_argument('--najvec',type=int)
    a=commands.add_parser('pregled')
    a.add_argument('n',type=int)
    for p in (a,d):
        p.add_argument('--mapa',type=Path,default=Path('delo'))
    for p in (s,d):
        p.add_argument('--niti',type=int,default=1)
    args=parser.parse_args()
    if args.cmd=='pripravi':
        prepare()
        return
    plan=schedule()
    if args.cmd=='vzorec':
        sample(args,*plan)
    elif args.cmd=='del':
        args.mapa=args.mapa.resolve()
        part(args,*plan)
    elif not audit(args.mapa.resolve(),args.n,*plan):
        sys.exit(3)

if __name__=='__main__':
    try:
        main()
    except (Exception,KeyboardInterrupt) as e:
        print(f'NEODLOČENO | {type(e).__name__} {e}',file=sys.stderr)
        sys.exit(2)
