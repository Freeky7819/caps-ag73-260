#!/usr/bin/env python3
"""Ločeno preverjanje priče K. Uporablja samo celoštevilske trojice in H2."""
import sys
from itertools import combinations
from functools import lru_cache
from collections import Counter
import json
from vhod import tables
from zgradi import search

def point(x):
    return tuple((x//3**i)%3 for i in range(6))

def plus(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))

def neg(x):
    return tuple(-a%3 for a in x)

def checked(points,n):
    if len(points)!=n or any(type(x)!=int or not 0<=x<729 for x in points):
        raise ValueError('Napačen zapis točk')
    t={point(x) for x in points}
    if len(t)!=n or any(neg(plus(x,y)) in t for x,y in combinations(t,2)):
        raise ValueError('Ponovitev ali premica')
    return t

@lru_cache(None)
def symmetric():
    h=checked(search(),112)
    if {neg(x) for x in h}!=h:
        raise ValueError('H ni simetrična')
    return h

def line(x):
    return min(x,neg(x))

# Pri možnem središču preiščemo slike neodvisnih premic.
# Utež šteje, koliko obeh predznakov vsebuje T.
def close(weights,linear,need,h):
    if need<=0:
        return True
    left=sum(weights.values())
    while left>=need:
        p=max(weights,key=weights.get)
        w=weights.pop(p)
        left-=w
        old=set(linear.values())
        for q in h-old:
            if len(old)==1 and q!=line(q):
                continue
            extended=dict(linear)
            for x,y in linear.items():
                extended[plus(x,p)]=plus(y,q)
                extended[plus(x,neg(p))]=plus(y,neg(q))
            rest={x:v for x,v in weights.items() if x not in extended}
            hits=w+sum(v for x,v in weights.items() if extended.get(x) in h)
            if close(rest,extended,need-hits,h):
                return True
    return False

def verify(index,points):
    t=checked(points,101)
    m=tables()[index]
    counts=Counter(3*x[4]+x[5] for x in t)
    if index<0 or [counts[i] for i in range(9)]!=m:
        raise ValueError('Napačna tabela')
    h=symmetric()
    centers=Counter(neg(plus(x,y)) for x,y in combinations(t,2))
    origin=point(0)
    for c,count in centers.items():
        if count>=28:
            weights=Counter(line(plus(x,neg(c))) for x in t if x!=c)
            if close(weights,{origin:origin},84,h):
                raise ValueError('Obstaja 112-kapa z vsaj 84 skupnimi točkami')
    print(f'PREVERJENA ODDALJENA PRIČA | tabela {index} | največ parov {max(centers.values())}')

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as f:
        for record in map(json.loads,f):
            verify(record['tabela'],record['T'])
