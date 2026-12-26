"""Ponovitev v prazni mapi. Ukazi in matematični vhodi so v VERIGA261.md."""
from pathlib import Path
import argparse
import os
import shlex
import subprocess
import sys
import hashlib

A = '132a22c2e970a4137cc0196a49f36f60d724644a'
S = 'a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4'
ASTRA = 'ros/testi/X-20261219-kape-kompas/astra'
ZUNAJ = 'ros/testi/X-20261220-kape-zunaj'
DVIG = 'ros/testi/X-20261220-kape-isti-dvig'
POGLEDI = 'ros/testi/X-20261219-kape-pogledi'
ZNOTRAJ = 'ros/testi/X-20261219-kape-sence/znotraj'
VEKTOR = 'ros/testi/X-20261220-kape-skupna-forma'
PAKETA = ((A, (ASTRA, POGLEDI)), (S, (ZUNAJ, ZNOTRAJ, DVIG, VEKTOR)))
PY = [sys.executable, '-I', '-S', '-B', '-X', 'utf8']
TOCKE = """from pathlib import Path
from itertools import combinations
r=Path('kapa236.txt').read_text('ascii').splitlines()
assert all(len(u)==7 and set(u)<=set('012') for u in r)
T={tuple(map(int,u)) for u in r}
assert len(T)==len(r)==236
for x,y in combinations(T,2):
    assert tuple((-a-b)%3 for a,b in zip(x,y)) not in T
print(len(T))"""
HIST = """import os,sys
sys.path.insert(0,os.getcwd())
import inputs
h=inputs.generate()
assert h==inputs.read()
print({k:len(v) for k,v in h.items()})"""


def pripravi(koren):
    # V klonu zadostujejo objekti obeh commitov. Omrežnih klicev ni.
    for rev, _ in PAKETA:
        subprocess.run(['git', 'cat-file', '-e', rev+'^{commit}'], check=True)
    koren.mkdir(exist_ok=False)
    for i, (rev, poti) in enumerate(PAKETA):
        arhiv = koren / ('sence.tar' if i else 'astra.tar')
        subprocess.run(['git', '-c', 'core.autocrlf=false', 'archive', '--format=tar',
                        '--output='+str(arhiv), rev, *poti], check=True)
        subprocess.run(['tar', '-xf', str(arhiv), '-C', str(koren)], check=True)
        # Preveri vsako izvoženo vhodno datoteko glede na njen objekt v Gitu.
        drevo = subprocess.check_output(['git', 'ls-tree', '-rz', rev, '--', *poti])
        n = 0
        for vrstica in drevo.split(b'\0'):
            if not vrstica:
                continue
            opis, ime = vrstica.split(b'\t', 1)
            _, tip, oid = opis.split()
            f = koren / ime.decode('utf8')
            vsebina = f.read_bytes()
            glava = b'blob %d\0' % len(vsebina)
            if tip != b'blob' or hashlib.sha1(glava+vsebina).hexdigest() != oid.decode('ascii'):
                raise ValueError(f'Izvoz se razlikuje od Gita pri {f}')
            n += 1
        print(rev, 'preverjenih datotek', n, flush=True)


Z = '../../X-20261220-kape-zunaj'
SEL = '../../X-20261220-kape-skupna-forma/izbor361.json'
CHECKS = """import sys
sys.path.insert(0,'.')
from ista import multiplicities
from sredina101 import enumerate101
multiplicities()
h,rows,_=enumerate101()
if len(rows)!=36253: raise ValueError('Histogrami pri 101')
print('Označenih histogramov pri 101',len(rows))"""


def programi(delavci, msvc):
    j=str(delavci)
    def py(sklop, pot, *args):
        return sklop,pot,PY+list(args)

    def cpp(sklop, pot, ime):
        if msvc:
            cmd=['cl.exe','/nologo','/O2','/EHsc','/utf-8','/std:c++17','/arch:AVX2']
            if ime=='stikpqr':
                cmd.append('/I'+Z)
            cmd.append(ime+'.cpp')
        else:
            cmd=['g++','-O3','-std=c++17','-pthread']
            if ime=='stikpqr':
                cmd.append('-I'+Z)
            cmd.extend((ime+'.cpp','-o',ime+'.exe'))
        return sklop,pot,cmd

    a,s=ASTRA,ZUNAJ
    yield py('osnove',a,'uvozi262.py')
    yield py('osnove',a,'-c',TOCKE)
    yield py('osnove',a,'rez40.py')
    yield py('osnove',a,'od40.py','--zunaj',Z)
    yield py('osnove',a,'stikpqr.py','--izbor',SEL,'--python','--vzorec')

    # Ta skupina pokrije tudi poravnave in osi že pri pregledu glav.
    yield py('glave',a,'modeli40.py')
    yield py('glave',a,'ozki100.py',Z,'--glave',j,'16','15','10')
    yield py('glave',a,'stikpqr.py','--izbor',SEL)
    yield py('glave',a,'veriga261.py','--seznam')

    yield cpp('modeli',a,'zgradi40')
    yield py('modeli',a,'modeli40.py','./zgradi40.exe',j)
    yield py('modeli',a,'od40.py','--zunaj',Z,'--obnovi')
    yield py('modeli',POGLEDI,'-c',HIST)
    yield py('modeli',s,'modeli.py')
    yield py('modeli',a,'stars.py',j)

    for ime in ('presek','izbrisa','izjemna','lega41','rez17_101'):
        yield cpp('geometrija',s,ime)
    yield py('geometrija',s,'izbrisa.py','izbrisa.exe','98')
    yield py('geometrija',s,'izjemna.py','lega41.exe','izjemna.exe','98')
    yield py('geometrija',s,'smeri98.py','presek.exe',j)
    yield py('geometrija',a,'ozki100.py',Z,Z+'/presek.exe',j,'16','15','10')
    yield py('geometrija',s,'stik101.py','presek.exe',j)
    yield py('geometrija',s,'cena101.py')
    for ime in ('mesani','ostali'):
        yield py('geometrija',s,ime+'.py','presek.exe',j)
    for razred in ('5','r'):
        yield py('geometrija',s,'ozki101.py','presek.exe',razred,j)
    yield py('geometrija',s,'pregled101.py','rez17_101.exe',j)

    yield cpp('stiki',a,'stikpqr')
    yield py('stiki',a,'stikpqr.py','--izbor',SEL,'--cpp','./stikpqr.exe','-j',j)

    # Samo lokalne leme. Številčni izidi starih 7D programov niso predpostavke.
    for ime in ('overi','blizu','presek','dalje','razmik','legasest','odboj'):
        args=[j] if ime in ('overi','presek','dalje') else []
        yield py('lokalno',a,ime+'.py',*args)
    yield py('lokalno',a,'-c',CHECKS)
    yield py('lokalno',a,'nad101.py')
    yield py('zakljucek',a,'veriga261.py','-j',j)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mapa',type=Path,help='nova, še neobstoječa mapa za izvoz')
    parser.add_argument('obseg',choices=['seznam','osnove','glave','modeli','geometrija',
                                       'stiki','lokalno','zakljucek','celota'])
    parser.add_argument('-j',type=int,default=3,choices=range(1,17))
    args=parser.parse_args()
    koren=args.mapa.resolve()
    pripravi(koren)
    for var in ('TEMP','TMP','TMPDIR'):
        os.environ[var]=str(koren)
    vse=list(programi(args.j,os.name=='nt'))
    for i,(sklop,pot,cmd) in enumerate(vse,1):
        mapa=koren/pot
        for arg in cmd:
            if arg.endswith(('.py','.cpp','.json')) and not (mapa/arg).is_file():
                raise FileNotFoundError(mapa/arg)
        if args.obseg not in ('seznam','celota',sklop):
            continue
        print(f'[{i}/{len(vse)}] {sklop}  {pot}  {shlex.join(cmd)}',flush=True)
        if args.obseg=='seznam':
            if sklop=='zakljucek':
                subprocess.run(PY+['veriga261.py','--seznam'],cwd=mapa,check=True)
            continue
        if sklop!='zakljucek':
            subprocess.run(cmd,cwd=mapa,check=True)
            continue
        p=subprocess.run(cmd,cwd=mapa,stdout=subprocess.PIPE,check=True)
        izpis=p.stdout.decode('utf8').replace('\r\n','\n')
        print(izpis,end='')
        ref=(mapa/'rezultati/veriga261.txt').read_text('utf8')
        if izpis!=ref:
            raise ValueError('Izpis se razlikuje od referenčnega.')
        print('Enakih vseh',len(izpis.splitlines()),'vrstic.')
    print('Uspešen obseg',args.obseg)


if __name__=='__main__':
    main()
