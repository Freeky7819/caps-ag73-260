"""Pri N=262 in brez E omejimo drugo vrstico ob 103 in 102. Glej PAS103.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from pas85 import before,center262,check,earlier

E=(101,101,60)
T103=[(103,b,159-b) for b in (96,95,94)]
T102=[(102,b,160-b) for b in (97,96)]


def verify():
    B=before(center262.verify())
    check(not B.intersection(T103+T102+[E]))
    data=json.loads((ROOT/'pas103.json').read_text('ascii'))
    jobs=[(t,k) for t in T103 for k in ('B','M')]+[(t,'B') for t in T102]
    out=[]
    for (t,k),r in zip(jobs,data,strict=True):
        check(tuple(r[0])==t and r[1:4]==[k,'A',2] and r[6:8]==[0,None])
        check(k=='M' or not r[9])
        out.append(earlier.branch(r,B|{E}))
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Brez E odpadejo',T103)
    print('Brez E mora biti pri',T102,'prva vrstica v 112-kapi.')


if __name__=='__main__':
    verify()
