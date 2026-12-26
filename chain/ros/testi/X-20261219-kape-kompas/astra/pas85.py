"""Nadaljnjih 40 izključitev zunaj seznama C pri 262. Glej PAS85.md."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))

from plast94 import P,blocked,target,check,center262,earlier


def before(C):
    B=blocked(C)|{p for p in P if target(p)}|{(103,97,62)}
    check(len(B)==156)
    return B


def list40(C):
    B=before(C)
    # Pri a=106 tu ni nove prepovedi.
    low={112:85,111:83,110:83,109:85,108:86,107:92,105:94}
    return [t for t in P if t not in B and t[0] in low and t[1]>=low[t[0]]]


def verify():
    C=center262.verify()
    B=before(C)
    todo=list40(C)
    check(len(todo)==40 and not set(C).intersection(todo))
    data=json.loads((ROOT/'pas85.json').read_text('ascii'))
    out=[]
    for t,r in zip(todo,data,strict=True):
        check(tuple(r[0])==t and r[1:4]==['M','A',2] and r[6:8]==[0,None])
        check(not r[8] or t[0]<=106)
        out.append(earlier.branch(r,B))
        B.add(t)
    print('Dodatnih izločitev',len(out),'mrež',sum(n for n,pk in out),'maksimum',max(pk for n,pk in out))
    check(len(B)==196)
    print('Prepovedi za vsak pojav',len(B))
    for k in range(102,113):
        print('Pri a =',k,'je v poljubni smeri b največ',max(t[1] for t in P if t[0]==k and t not in B))


if __name__=='__main__':
    verify()
