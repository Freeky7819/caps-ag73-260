#!/usr/bin/env python3
"""Samostojen vmesnik JSONL za slepi preizkus. Bere in izpiše po eno vrstico."""
import json
import subprocess
import sys
from pathlib import Path

def integer(x):
    if type(x) is not int:
        raise ValueError('Pričakovano celo število')
    return x

def encode(row):
    d=row['d']
    values=[729 if d is None else min(729,max(-1,integer(d)))]
    for name in ('X','Y','Z','U','V'):
        cell=row[name]
        if (not isinstance(cell,list) or any(not 0<=integer(x)<81 for x in cell)
                or len(cell)!=len(set(cell))):
            raise ValueError(f'Neveljavna celica {name}')
        values.extend((len(cell),*cell))
    k=row['k']
    if not isinstance(k,list) or len(k)!=4 or any(integer(x)<0 for x in k):
        raise ValueError('Neveljavne kvote')
    values.extend(min(x,82) for x in k)
    return ' '.join(map(str,values))

def main():
    binary=Path(__file__).resolve().parent/'.build'/'druga'
    with open(sys.argv[1] if len(sys.argv)>1 else 'testi.jsonl',encoding='utf-8-sig') as f, \
         subprocess.Popen([binary,'jedro'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                          text=True,encoding='utf-8') as p:
        for i,line in enumerate(f,1):
            if not line.strip():
                continue
            row=json.loads(line)
            print(encode(row),file=p.stdin,flush=True)
            out=iter(p.stdout.readline().split())
            status=next(out,None)
            if status not in ('obstaja','ne'):
                raise RuntimeError(f'Jedro se je ustavilo pri vrstici {i}')
            result={'id':row['id'],'odgovor':status}
            if status=='obstaja':
                witness={}
                for j,k in enumerate(row['k']):
                    if int(next(out))!=k:
                        raise ValueError('Napačna velikost priče')
                    witness[f'S{j}']=[int(next(out)) for _ in range(k)]
                result['prica']=witness
            if next(out,None) is not None:
                raise ValueError('Dodatni podatki jedra')
            print(json.dumps(result,ensure_ascii=False),flush=True)
        p.stdin.close()
        if p.wait():
            raise RuntimeError('Napaka jedra')

if __name__=='__main__':
    main()
