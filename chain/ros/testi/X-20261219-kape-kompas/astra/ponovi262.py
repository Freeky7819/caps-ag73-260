"""Ponovitev v prazni mapi. Ukazi in matematični vhodi so v VERIGA262.md."""
from pathlib import Path
import argparse
import os
import shlex
import subprocess
import sys
import hashlib

A = '1fcfb3c56332ce46dc11c5551ff67f638ec1c802'
S = '5a04310bf8a88be7e90f310208afb6f7504d41bf'
ASTRA = 'ros/testi/X-20261219-kape-kompas/astra'
ZUNAJ = 'ros/testi/X-20261220-kape-zunaj'
DVIG = 'ros/testi/X-20261220-kape-isti-dvig'
POGLEDI = 'ros/testi/X-20261219-kape-pogledi'
ZNOTRAJ = 'ros/testi/X-20261219-kape-sence/znotraj'
PAKETA = ((A, (ASTRA, POGLEDI)), (S, (ZUNAJ, ZNOTRAJ, DVIG)))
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


def nacrt(delavci, msvc):
    # Oznake razdelkov so tudi točke za primerjavo z ročnimi ukazi v poročilu.
    def py(mapa, *s):
        return mapa, PY+list(s)

    def cpp(ime):
        if msvc:
            cmd = ['cl.exe', '/O2', '/EHsc', '/utf-8', '/std:c++17', '/arch:AVX2', ime+'.cpp']
        else:
            cmd = ['g++', '-O3', '-std=c++17', '-pthread', ime+'.cpp', '-o', ime+'.exe']
        return ZUNAJ, cmd

    a, s = ASTRA, ZUNAJ
    yield 'osnove', py(a, 'uvozi262.py')
    yield 'osnove', py(a, '-c', TOCKE)
    yield 'osnove', py(a, 'stik40_astra.py', '2')
    yield 'osnove', py(a, 'skupaj102.py', 'manj102.json')
    yield 'osnove', py(s, 'most64.py')

    yield 'modeli', py(a, 'preveri.py', '3', '--razsiritev', '--odboji')
    for ukaz in ('par102.py 3', 'par100.py 3', 'delta102.py', 'par99.py 2',
                 'nujni102.py 3', 'legasest.py', 'odboj.py', 'tipi41.py'):
        yield 'modeli', py(a, *ukaz.split())
    yield 'modeli', py(POGLEDI, '-c', HIST)
    yield 'modeli', py(s, 'modeli.py')

    for ime in ('presek', 'izbrisa', 'izjemna', 'lega41', 'os43', 'rez17_101', 'stik40'):
        yield 'prevajanje', cpp(ime)
    for ukaz in ('stik101.py presek.exe 3', 'cena101.py', 'ena101.py presek.exe 2',
                 'mesani.py presek.exe 2', 'ostali.py presek.exe 2'):
        yield 'geometrija', py(s, *ukaz.split())
    for velikost in ('16','15','10','5','r'):
        yield 'geometrija', py(s, 'ozki101.py', 'presek.exe', velikost,
                               '2' if velikost in ('5','r') else '3')
    for ukaz in ('cena102.py', 'tocke41.py', 'os43.py os43.exe 4', 'cista43.py',
                 'izbrisa.py izbrisa.exe 98', 'izjemna.py lega41.exe izjemna.exe 98'):
        yield 'geometrija', py(s, *ukaz.split())
    yield 'geometrija', py(a, 'kratek103.py')
    yield 'geometrija', py(ZNOTRAJ, 'tezisce.py')
    yield 'geometrija', py(s, 'pregled101.py', 'rez17_101.exe', '3')
    yield 'geometrija', py(s, 'smeri98.py', 'presek.exe', '3')

    yield 'stiki', py(s, 'primer16.py')
    yield 'stiki', py(s, 'prelet.py')
    yield 'stiki', py(a, 'masa64.py')
    for velikost in ('17','18','19'):
        for ime in ('stik40.py','dodatne40.py','qq40.py','vec40.py PQ'):
            yield 'stiki', py(s, *ime.split(), 'stik40.exe', velikost, '3')
    yield 'stiki', py(s, 'vec40.py', 'PP', 'stik40.exe', '18', '3')
    yield 'stiki', py(s, 'vec40.py', 'PP', 'stik40.exe', '17', '2', '--rob')
    yield 'stiki', py(s, 'vec40.py', 'PP', 'stik40.exe', '17', '3')
    yield 'stiki', py(s, 'stik16.py', 'stik40.exe', '16', '6')
    yield 'stiki', py(s, 'most64.py')
    yield 'zakljucek', py(a, 'veriga262.py', '../../X-20261220-kape-isti-dvig', str(delavci))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mapa', type=Path, help='nova, še neobstoječa mapa za izvoz')
    parser.add_argument('obseg', choices=['seznam', 'osnove', 'zakljucek', 'celota'])
    parser.add_argument('--presek98', type=int, default=1, help='delavci samo za presek98')
    args = parser.parse_args()
    if args.presek98 < 1:
        parser.error('Število delavcev mora biti pozitivno.')
    koren = args.mapa.resolve()
    pripravi(koren)
    for k in ('TEMP','TMP','TMPDIR'):
        os.environ[k] = str(koren)
    vsi = list(nacrt(args.presek98, os.name=='nt'))
    obseg = {'osnove':{'osnove'}, 'zakljucek':{'zakljucek'}}.get(args.obseg)
    for i,(sklop,(pot,cmd)) in enumerate(vsi,1):
        mapa = koren / pot
        for arg in cmd:
            if arg.endswith(('.py','.cpp')) and not (mapa/arg).is_file():
                raise FileNotFoundError(mapa/arg)
        if obseg and sklop not in obseg:
            continue
        print(f'[{i}/{len(vsi)}] {pot}  {shlex.join(cmd)}',flush=True)
        if args.obseg=='seznam':
            continue
        if sklop!='zakljucek':
            subprocess.run(cmd,cwd=mapa,check=True)
            continue
        p=subprocess.run(cmd,cwd=mapa,stdout=subprocess.PIPE,check=True)
        izpis=p.stdout.decode('utf8').replace('\r\n','\n')
        print(izpis,end='')
        ref=(mapa/'rezultati/veriga262.txt').read_text('utf8')
        if izpis!=ref or len(izpis.splitlines())!=297:
            raise ValueError('Izpis se razlikuje od referenčnih 297 vrstic.')
        print('Enakih vseh 297 vrstic.')
    print('Uspešen obseg',args.obseg)


if __name__=='__main__':
    main()
