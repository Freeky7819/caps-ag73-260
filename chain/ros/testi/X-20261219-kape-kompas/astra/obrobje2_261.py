"""Štiri splošne prepovedi z vrhom 103 ter štiri zahteve po vsebovanosti."""
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check,first
from obrobje261 import start,outer,evaluate,REST

FULL={(103,b,158-b) for b in range(93,97)}
INSIDE={(a,b,261-a-b) for a in (101,102) for b in (95,96)}


def whole():
    return start()|outer()|FULL


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    B=start()
    check(len(B)==137 and not (INSIDE|FULL)&B)
    need={(t,'B') for t in FULL|INSIDE}|{(t,'M') for t in FULL}
    counts=[]
    for rec in data:
        row=rec[0]
        t,k=tuple(row[0]),row[1]
        check((t,k) in need)
        need.remove((t,k))
        counts.append(evaluate(rec,B))
    check(not need and len(counts)==12)
    C=first()
    B=whole()
    check(C-B==REST and len(B)==205)
    print('Mrež',sum(g for g,v in counts),'maksimum',max(v for g,v in counts))
    print('V celoti izločeni',sorted(FULL,reverse=True))
    print('Prvi nivo vsebovan v 112-kapi',sorted(INSIDE,reverse=True))
    print('Z OBROBJE261 splošnih prepovedi',len(B),'zunaj C',len(B-C))
    return B


if __name__=='__main__':
    verify()
