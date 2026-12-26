"""Če manjkata večji smeri, prvi 101 ne more biti blizu. Vhodi v PRVI101.md."""
from pathlib import Path
import sys
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from pas85 import before,center262,check,earlier

E,F,G,L=[(101,b,161-b) for b in (101,100,99,98)]


def verify():
    C=center262.verify()
    B=before(C)
    check(all(t in C and t not in B for t in (E,F,G,L)))
    data=json.loads((ROOT/'prvi101.json').read_text('ascii'))
    jobs=[(G,'M','M',()),(G,'M','B0',()),(G,'B','M',()),(G,'B','B0',()),(G,'B','D',()),
          (L,'B','M',()),(G,'M','D',(E,)),(L,'M','A',(E,F)),(L,'B','A',(E,))]
    out=[]
    for (t,k,l,more),r in zip(jobs,data,strict=True):
        check(tuple(r[0])==t and r[1:4]==[k,l,2] and r[6:8]==[0,None])
        check(k=='M' or not r[9])
        out.append(earlier.branch(r,B|set(more)))
    print('Vej',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    print('Ob vsakem G z bližnjim X ostane le M,D in nujno obstaja E.')
    print('Pri L z bližnjim X obstaja E ali F. Pri B je nujna E in Y ni v 112.')
    print('Ob vhodih PRVI101 mora biti X pri vsaki prvi G ali L oddaljen.')


if __name__=='__main__':
    verify()
