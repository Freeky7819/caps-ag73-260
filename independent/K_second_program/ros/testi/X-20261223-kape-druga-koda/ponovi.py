#!/usr/bin/env python3
"""Ponovni pregled shranjenih kontrol in izračun ocene iz posameznih intervalov."""
import re
import random
from pathlib import Path
from bisect import bisect_right
from itertools import combinations
from collections import Counter
from zgradi import search
from preveri import checked
from zagon import schedule,parse,check
from vhod import tables

def positives():
    h=search()
    code=Path('razdalja.hpp').read_text().split('const Points H = {')[1].split('};')[0]
    check(h==list(map(int,code.split(','))),'Konstante H')
    pts=checked(h,112)
    print('Konstrukcija in C++ | 112 točk, enakost OK')
    done=set()
    for line in Path('rezultati/pozitivne.txt').read_text().splitlines():
        if line.startswith('m='):
            m,r,s,a,b=map(int,re.findall('[0-9]+',line)[:5])
        if not line.startswith('T '):
            continue
        def digits(v):
            return [(v//3**j)%3 for j in range(6)]
        u,v=digits(r),digits(s)
        pair=max((i,j) for i,j in combinations(range(6),2) if (u[i]*v[j]-u[j]*v[i])%3)
        def project(p):
            x=(a+sum(l*z for l,z in zip(p,u)))%3
            y=(b+sum(l*z for l,z in zip(p,v)))%3
            return tuple(p[j] for j in range(6) if j not in pair)+(x,y)
        t=checked(list(map(int,line.split()[1:])),101)
        check(t<set(map(project,pts)),'Ni podkapa H')
        counts=Counter(3*p[4]+p[5] for p in t)
        check([counts[i] for i in range(9)]==tables()[m],'Tabela')
        done.add(m)
        print(f'Tabela {m} | 101 točka, brez premic, podmnožica slike H')
    check(len(done)>=2,'Premalo tabel')

def samples():
    series,groups,_=schedule()
    starts=[p.lo for p in groups]
    total=groups[-1].hi
    counts=[0]*8
    cpu=0
    intervals=[]
    for seed in range(260,263):
        log=Path(f'rezultati/vzorec{seed}.txt').read_text()
        check(series in log,'Druga serija')
        lines=sorted(parse(x)[0] for x in log.splitlines() if x and x[0].isdigit() and len(x.split())>=11)
        rng=random.Random(seed)
        check(len(lines)==1024,'Okna')
        for i,row in enumerate(lines):
            a=rng.randrange(total*i//1024,total*(i+1)//1024-256+1)
            check(row[:3]==[i,a,a+256],'Meje vzorca')
            intervals.append((a,a+256))
            pos=a
            expected=0
            while pos<a+256:
                group=groups[bisect_right(starts,pos)-1]
                end=min(group.hi,a+256)
                expected+=(end-pos)*len(group.ids)
                pos=end
            check(row[3]==expected,'Primeri v oknu')
            for j,value in enumerate(row[3:]):
                counts[j]+=value
        cpu+=float(re.search(r'cpu_s=([.0-9]+)',log)[1])
    intervals.sort()
    size=256*len(intervals)
    distinct=last=0
    for a,b in intervals:
        distinct+=max(0,b-max(a,last))
        last=max(last,b)
    projected=cpu*total/size
    print(f'Pari {size}, različnih {distinct}, delež pregledov {100*size/total:.6f} %')
    print('primeri masa domene vozlišča listi razdalje izčrpne priče')
    print(*counts)
    print(f'CPU {cpu:.6f} s | linearno {projected/3600:.3f} CPU h')
    for n in (64,32,16):
        print(f'Pri efektivnem faktorju {n} | {projected/n/60:.2f} min')

if __name__=='__main__':
    positives()
    samples()
