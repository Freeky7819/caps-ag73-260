"""Ponovitev v prazni mapi. Ukazi in matematični vhodi so v VERIGA260.md."""
from pathlib import Path
import argparse
import os
import shlex
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import ponovi261 as old

A='2194e81ce66ca6b2869836db5cdf84af9cb3f63b'
S='b6aaba65a778a1273ca1e0c42fd3c1c50821f299'
SMERI='ros/testi/X-20261220-kape-smeri-261'
PAKETA=((A,(old.ASTRA,old.POGLEDI)),(S,(old.ZUNAJ,old.ZNOTRAJ,old.DVIG,old.VEKTOR,SMERI)))
PY=old.PY


def pripravi(koren):
    prvotni=old.PAKETA
    try:
        old.PAKETA=PAKETA
        old.pripravi(koren)
    finally:
        old.PAKETA=prvotni
    p=koren/old.ASTRA
    if (p/'ponovi261.py').read_text('utf8')!=(ROOT/'ponovi261.py').read_text('utf8'):
        raise ValueError('Napačna različica ponovi261.py.')
    if (p/'veriga260.py').exists():
        raise FileExistsError('Prekrivanje z izvozom')
    shutil.copyfile(ROOT/'veriga260.py',p/'veriga260.py')


def programi(j,msvc):
    # Prvih 42 korakov ima enako oštevilčenje kot v VERIGA261.
    for i,(sklop,pot,cmd) in enumerate(old.programi(j,msvc),1):
        if i in (7,24):
            if 'ozki100.py' not in cmd or cmd[-3:]!=['16','15','10']:
                raise ValueError(cmd)
            cmd=cmd[:-3]  # Vseh pet razredov.
        if i==9:
            if cmd[-2:]!=['veriga261.py','--seznam']:
                raise ValueError(cmd)
            cmd=PY+['veriga260.py','--seznam']
        if i==43:
            if sklop!='zakljucek':
                raise ValueError(cmd)
            break
        yield sklop,pot,cmd
    for ime in ('osem_std','dva_std'):
        if msvc:
            cmd=['cl.exe','/utf-8','/std:c++17','/EHsc','/O2','/W4','/nologo',ime+'.cpp']
        else:
            cmd=['g++','-O3','-std=c++17','-o',ime+'.exe',ime+'.cpp']
        yield 'para',SMERI,cmd
        yield 'para',SMERI,PY+[ime+'.py','./'+ime+'.exe']
    yield 'zakljucek',old.ASTRA,PY+['veriga260.py','-j',str(j)]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mapa',type=Path,help='nova, še neobstoječa mapa za izvoz')
    parser.add_argument('obseg',choices=['seznam','osnove','glave','modeli','geometrija',
                                       'stiki','lokalno','para','zakljucek','celota'])
    parser.add_argument('-j',type=int,default=3,choices=range(1,17))
    parser.add_argument('--gcc',action='store_true',help='g++ tudi na Windows')
    args=parser.parse_args()
    koren=args.mapa.resolve()
    pripravi(koren)
    for var in ('TEMP','TMP','TMPDIR'):
        os.environ[var]=str(koren)
    vse=list(programi(args.j,os.name=='nt' and not args.gcc))
    if len(vse)!=47:
        raise ValueError('Število korakov')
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
                subprocess.run(PY+['veriga260.py','--seznam'],cwd=mapa,check=True)
            continue
        if sklop=='zakljucek':
            dat=ROOT/'rezultati/veriga260.txt'
        elif sklop=='para' and cmd[:len(PY)]==PY:
            dat=mapa/'rezultati'/(Path(cmd[-2]).stem+'.txt')
        else:
            subprocess.run(cmd,cwd=mapa,check=True)
            continue
        p=subprocess.run(cmd,cwd=mapa,stdout=subprocess.PIPE,check=True)
        izpis=p.stdout.decode('utf8').replace('\r\n','\n')
        print(izpis,end='')
        if izpis!=dat.read_text('utf8'):
            raise ValueError('Izpis se razlikuje od '+str(dat))
        print('Enakih vseh',len(izpis.splitlines()),'vrstic.')
    print('Uspešen obseg',args.obseg)


if __name__=='__main__':
    main()
