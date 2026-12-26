"""Pri 98 je drugi sloj nevsebovan. Geometrijski vhodi v OBE98_261.md."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import one,check
from obe261 import mirror

SIZES=range(101,105)


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    need={(n,k) for n in SIZES for k in ('M','B') if k=='M' or n<=103}
    counts=[]
    for a,k,size,w,rev,f in data:
        check(type(a)==int and (a,k) in need)
        need.remove((a,k))
        t=(a,98,163-a)
        row=[list(t),k,'M',size,w,[],f,[],True]
        counts.append(one(row,set(),bonus=mirror(t,k,'M',rev)))
    check(not need and len(counts)==7)
    print('Mrež',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Nevsebovanost 98 pri velikostih X',list(SIZES))


if __name__=='__main__':
    verify()
