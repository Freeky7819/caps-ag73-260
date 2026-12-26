"""Geometrija 361 izbranih stikov. Recept, vhodi in dokaz v STIKPQR.md."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor,as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from poravnave40 import blocks,encode,check
from osi40 import axes,counts,data

SAMPLE={(474,8,10),(474,9,10),(577,9,10),(743,9,10),
        (580,8,10),(748,5,8),(795,7,7),(898,6,7),(903,5,6),(911,3,7),(912,6,6)}
DIGEST='7d2d9fdb22f56cdc103a929b71aa680b81e5f2204460c514912e58ab0a9256a9'


def normalize(t):
    i,j,a,b,c,d=t
    check(0<=i<=j<=2 and 16<=a<=20 and (i<j or b<=c))
    u,v=40-i,40-j
    B=[[a,b,40-a-b],[c,d,u-c-d],[40-a-c,v-b-d,a+b+c+d+21-u-v]]
    check(all(0<=n<=20 for r in B for n in r))
    check(list(map(sum,B))==[40,u,61-u])
    check(list(map(sum,zip(*B)))==[40,v,61-v])
    if B[0][1]<=B[0][2]:
        for r in B:
            r[1],r[2]=r[2],r[1]
    if B[1][0]<=B[2][0]:
        B[1],B[2]=B[2],B[1]
    if (B[0][2],B[1][2])>(B[2][0],B[2][1]):
        B=list(zip(*B))
    key=(a,B[0][2],B[2][0])
    inside=(B[1][1],B[1][2],B[2][1],B[2][2])
    check(sum(inside)==a+21)
    return key,inside


def groups(labels):
    out=defaultdict(set)
    for t in labels:
        check(len(t)==6 and all(type(z) is int for z in t))
        key,inside=normalize(t)
        out[key].add(inside)
    check(len(labels)==361 and len(out)==76 and sum(map(len,out.values()))==361)
    return {k:sorted(v) for k,v in sorted(out.items())}


def selection(path):
    v=json.loads(path.read_bytes())
    check(len(v['P']['keep'])==185 and len(v['QR']['keep'])==176)
    return sorted(v['P']['keep']+v['QR']['keep'])


def task(c,p,q):
    lp,rp=c[p]
    lq,rq=c[q]
    if lq*rp<lp*rq:
        return q,p,lq,rp
    return p,q,lp,rq


def expected(table,D):
    # Ena vrstica za vsak neprazen produkt. Usmeritev sledi manjši ceni.
    info=json.loads((ROOT/'poravnave40.json').read_bytes())
    sizes=[len(bytes.fromhex(t)) for t in info['templates']]
    check(len(sizes)==len(table))
    for j,(a,c) in enumerate(zip(sizes,table)):
        check(len(c)==1+(40-a)//2)
        for (u,p,q),V in D.items():
            if u!=a:
                continue
            z,w,l,r=task(c,p,q)
            if l*r:
                yield (j,p,q),[a,z,w,len(V),l,r,r]


def validate(cert,D,table):
    rows={}
    needs=dict(expected(table,D))
    for record in cert['rows']:
        check(len(record)==13 and all(type(v) is int and v>=0 for v in record))
        j,a,u,v,k,l,r,n,passed,grids,nodes,near,opened=record
        key=(j,min(u,v),max(u,v))
        check(needs.get(key)==record[1:8] and key not in rows)
        check(passed<=l*r and passed<=grids<=passed*k and nodes>=grids+near)
        check(near<=grids and opened==0)
        rows[key]=record[1:]
    check(len(rows)==len(needs)==15666)
    check(len({j for j,p,q in rows})==902)
    check(sum(r[4]*r[5] for r in rows.values())==4032884699)
    return rows


def show(rows):
    totals=defaultdict(lambda:[0]*7)
    for (j,p,q),r in rows.items():
        a,z,w,k,l,h,n,passed,grids,nodes,near,opened=r
        totals[a]=[x+y for x,y in zip(totals[a],(1,l*h,passed,grids,nodes,near,opened))]
    print('a bloki pari po_situ mreze vozlisca price112 odprto')
    for a,row in sorted(totals.items()):
        print(a,*row)
    print('Skupaj',*map(sum,zip(*totals.values())))


def commands(j,items,rows):
    # Za dolge produkte razdelimo desni seznam na disjunktne ostanke.
    small=[]
    for p,q,V in items:
        row=rows[j,p,q]
        n=row[4]*row[5]
        if n<1200000:
            small.append((p,q,V,0,1))
            continue
        parts=min(row[5],1+n//6000000)
        for part in range(parts):
            yield [(p,q,V,part,parts)]
    if small:
        yield small


def run(exe,buf,cmds):
    h=[len(cmds)]
    for p,q,V,s,t in cmds:
        h.extend((p,q,len(V),s,t))
        for k in V:
            h.extend(k)
    buf=buf+(' '.join(map(str,h))+'\n').encode('ascii')
    z=subprocess.run([exe],input=buf,capture_output=True,check=True)
    if z.stderr:
        raise ValueError(z.stderr[:500])
    out=[list(map(int,l.split())) for l in z.stdout.splitlines()]
    check(len(out)==len(cmds))
    return out


def fast(exe,workers,work,rows):
    total={}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures={}
        for _,j,buf,cmds in sorted(work,key=lambda w:-w[0]):
            f=pool.submit(run,exe,buf,cmds)
            futures[f]=(j,cmds)
        for f in as_completed(futures):
            j,cmds=futures[f]
            for (p,q,V,s,t),r in zip(cmds,f.result()):
                key=j,p,q
                ref=rows[key]
                check(len(r)==12 and r[:6]==ref[:6])
                check(r[6]==len(range(s,ref[5],t)) and r[-1]==0)
                data=total.setdefault(key,[0]*6)
                for i,x in enumerate(r[6:]):
                    check(x>=0)
                    data[i]+=x
    check(total=={k:r[6:] for k,r in rows.items()})


def verify(args):
    cert=json.loads((ROOT/'stikpqr.json').read_bytes())
    labels=cert['labels']
    if args.izbor:
        check(sorted(labels)==selection(args.izbor))
        print('Izbor Senc je isti, P 185 in QR 176.')
    else:
        print('Pogojni vhod je izbor v stikpqr.json.')
    D=groups(labels)
    table=data()
    rows=validate(cert,D,table)
    print('Šestork',len(labels),'skupin',len(D),'predlog s pari',len({j for j,p,q in rows}))
    sample=SAMPLE if args.vzorec else ({tuple(args.primer)} if args.primer else None)
    if sample:
        check(sample<=rows.keys())
        rows={k:rows[k] for k in sorted(sample)}
        print('Samo izbrani bloki',sorted(sample))
    show(rows)
    by_j=defaultdict(list)
    for j,p,q in sorted(rows):
        by_j[j].append((p,q,D[rows[j,p,q][0],p,q]))
    work=[]
    digest=sha256()
    tested=set()
    for j,x,G,legs in blocks():
        if sample and j not in by_j:
            continue
        buf=encode(x,G,legs)
        digest.update(buf)
        check(counts(*axes(x,G,legs))==table[j])
        tested.add(j)
        items=by_j.get(j,[])
        if args.cpp:
            for cmds in commands(j,items,rows):
                size=sum(rows[j,p,q][4]*len(range(s,rows[j,p,q][5],t)) for p,q,V,s,t in cmds)
                work.append((size,j,buf,cmds))
        if args.python and items:
            from pocasi361 import repeat
            for (p,q,V),r in zip(items,repeat(x,G,legs,items),strict=True):
                if rows[j,p,q]!=r:
                    raise ValueError((j,p,q,rows[j,p,q],r))
    if not sample:
        check(tested==set(range(913)) and digest.hexdigest()==DIGEST)
    check(by_j.keys()<=tested)
    print('Preverjene tabele osi',len(tested),flush=True)
    if args.cpp:
        fast(args.cpp.resolve(strict=True),args.j,work,rows)
    if args.cpp or args.python:
        print('Ponovljena geometrija',('C++' if args.cpp else 'Python'),'bloki',len(rows))
        if not sample:
            print('Vseh 361 stikov izključenih za oddaljeno 101-kapo ob vhodu MODELI40.')
    else:
        print('Preverjeno pokritje in seštevki. Geometrijski spust je prevzeti vhod.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--izbor',type=Path)
    opt=parser.add_mutually_exclusive_group()
    opt.add_argument('--cpp',type=Path)
    opt.add_argument('--python',action='store_true')
    parser.add_argument('-j',type=int,choices=range(1,17),default=1)
    sub=parser.add_mutually_exclusive_group()
    sub.add_argument('--vzorec',action='store_true')
    sub.add_argument('--primer',type=int,nargs=3,metavar=('j','p','q'))
    verify(parser.parse_args())


if __name__=='__main__':
    main()
