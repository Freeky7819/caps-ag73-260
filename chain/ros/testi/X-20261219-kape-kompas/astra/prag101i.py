"""Pri prvem I je (101,97,63) povsod prepovedan. Vhodi v PRAG101I.md."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import first,check,one


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    check(len(data)==2)
    print('Ob največjem profilu iz C do vključno (100,99,62)')
    counts=[]
    for row,k,p in zip(data,('M','B'),((100,99,62),(100,100,61)),strict=True):
        check(row[:3]==[[101,97,63],k,'A'] and p in C)
        # PRAG105 je uporaben v obeh primerih.
        bad={q for q in C if q>p}|{(105,96,60)}
        print('Vrsta',k,'prag',p,'prepovedanih',len(bad),flush=True)
        counts.append(one(row,bad))
    print('Skupaj mrež',sum(n for n,v in counts),'maksimum',max(v for n,v in counts))
    print('Ob (101,97,63) mora biti v C vsaj (100,100,61).')
    print('Če je 101 z eno izjemo, mora biti v C vsaj (101,98,62).')


if __name__=='__main__':
    verify()
