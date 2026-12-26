"""Zaporedne izločitve do prvega profila z vrhom največ 103. Glej VRH5_261.md."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check,first
from obe261 import PAIRS,WEAK
from obe98_261 import SIZES
from vrh2_261 import prev,NEW,NEXT
from vrh3_261 import TOP
from vrh4_261 import previous,U,T
from forme261 import evaluate
from devet261 import verify as nine

SEQ=[(104,98,59),(104,97,60),(103,99,59),(103,98,60),
     (102,99,60),(102,98,61),(101,100,60)]
PART=[(103,97,61),(102,97,62),(101,99,61)]


def base(n):
    check(125<=n<=132)
    return previous()|set(SEQ[:n-125])


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    C=first()
    check(len(base(125))==125 and set(SEQ+PART)<=C-base(125))
    nine()
    counts=[]
    # V prvi veji so dovolj prepovedi brez drugih treh iz VRH4.
    for i,t in enumerate(SEQ):
        n=125+i
        bad=base(n)
        check(len(bad)==n and t not in bad)
        a,b,c=t
        if b>=99:check(t in PAIRS-{WEAK})
        if b==98:check(a in SIZES)
        need={('M','ma'),('M','smal')} if t==(102,98,61) else {('M','')}
        if a<=103:need.add(('B',''))
        print('Profil',t,'predhodnih',n,flush=True)
        for rec in data[i]:
            row,e,f,tab,lin=rec
            k=row[1]
            mode='ma' if 'ma' in e else 'smal' if 'smal' in e else ''
            check(row[0]==list(t) and row[2]==('A' if b==97 else 'D'))
            check((k,mode) in need and (b!=98 or 'med' not in e))
            need.remove((k,mode))
            use=bad
            if i==0:use=prev()|NEW|NEXT|TOP|{T,U}
            if t==(101,100,60) and k=='B':use=prev()|NEW|NEXT
            check(use<=bad)
            counts.append(evaluate(rec,use))
        check(not need)
    check(len(data)==len(SEQ))
    B=base(132)
    check(len(B)==132 and len(C-B)==8)
    print('Mrež s ponovitvami',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('Splošnih prepovedi',len(B),'od tega v C',len(B&C),'preostane',len(C-B))
    print('Preostali v C',sorted(C-B,reverse=True))
    return B


if __name__=='__main__':
    verify()
