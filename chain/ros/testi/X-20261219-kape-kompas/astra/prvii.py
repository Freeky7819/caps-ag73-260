"""Profil I kot prvi pri 262 točkah. Primer z dvema oddaljenima rezoma."""
import json
from pathlib import Path
import sys
from itertools import permutations,product

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import center262
import trije263 as v
from meja import check,profiles,vh

I=(100,99,63)


def score(row,index,w,dy,dz):
    n=I[index]
    e,h=vh(row)
    i=str(index)
    ans=w['=v'+i]*(364*e-n*(729-n)//2)+w['=h'+i]*(364*h-n*(729-n*n))
    if index<2:
        ans+=w['big'+i]*(1-364*(max(row)>=42))
    if index==0:
        ans+=w['both']*(3-364*((41 in row)+2*(row.count(41)==2)))
        for j in (0,2,4,5,8):
            level=(row[1]-row[2]+j//3*dy+j%3*dz)%3
            p=row[level]
            f=364*p-121*n
            if j==0:
                ans+=w['f0']*f
            else:
                r=1092*(p*(p-1)//2)-120*(n*(n-1)//2)-(n-1)*f
                ans+=w['t'+str(j)]*((n//2)*(243-f)-r)
    for j,d in enumerate((dy,dz,dy+dz,dy-dz)):
        k=w.get('ker'+i+str(j),0)
        ans+=k*(364*(d%3==0)*(e-n)+121*n-n*(243-n)//2)
    return ans


def targets():
    C=center262.verify()
    check(I in C)
    P={q for q in profiles(262,112) if q not in C or q<=I}
    check((108,96,58) in P)
    return {p[:2] for q in P for p in permutations(q)}


def verify():
    data=json.loads((ROOT/'prvii.json').read_text('ascii'))
    w=data['weights']
    equal={'=v0','=h0','=v1','=h1','=v2','=h2','=cross'}
    other={'big0','big1','f0','both','t2','t4','t5','t8',
           'ker00','ker11','ker20','ker21','ker23'}
    check(set(w)==equal|other and all(type(z)==int for z in w.values()))
    check(all(w[k]>=0 for k in other))
    check(4*41-6*9>100 and 2*41+41-100>2*9 and 3*41>100)
    P=targets()
    X,Y,Z=v.full_rows(I,'D','D')
    # En bit na urejeno tretjo vrstico. Za vseh devet prečnih nivojev
    # potrebujemo ustrezno dovoljenje iz trije263.allowed.
    masks=[[0]*46 for i in range(3)]
    for j,z in enumerate(Z):
        for i,k in enumerate(z):
            masks[i][k]|=1<<j
    flags={(a,b):[sum(row[k] for k in v.allowed(a,b,102)) for row in masks]
           for a,b in product(range(46),repeat=2)}
    prices=[{p:[score(p,i,w,d,e) for d,e in product(range(3),repeat=2)] for p in rows}
            for i,rows in enumerate((X,Y,Z))]
    count=0
    peak=None
    for x in X:
        a,b,c=x
        for y in Y:
            d,e,f=y
            alive=(flags[a,d][0]&flags[b,e][1]&flags[c,f][2]&
                   flags[a,e][2]&flags[b,f][0]&flags[c,d][1]&
                   flags[a,f][1]&flags[b,d][2]&flags[c,e][0])
            if not alive:
                continue
            ij=3*((e-f)%3)
            co=(a*d+b*f+c*e,a*f+b*e+c*d,a*e+b*d+c*f)
            base=[prices[0][x][j]+prices[1][y][j] for j in range(9)]
            cross=w['=cross']
            while alive:
                bit=alive&-alive
                alive-=bit
                z=Z[bit.bit_length()-1]
                g,h,k=z
                if ((a+d+g,b+e+h) not in P or (a+e+k,b+f+g) not in P
                        or (a+f+h,b+d+k) not in P):
                    continue
                count+=1
                j=ij+(h-k)%3
                r=co[0]*g+co[1]*h+co[2]*k
                price=base[j]+prices[2][z][j]+cross*(1092*r-363*100*99*63)
                check(price<0,(x,y,z,price))
                if peak is None or price>peak:
                    peak=price
    check(count==data['count']==3440164)
    print('I',I,'D,D ob OD98, prečnem pragu 102 in stikih 41/41 pri 100 od 10 navzgor')
    print('Mrež',count,'največja cena',peak,'uteži',len(w))
    print('I z obema oddaljenima rezoma ne more biti prvi.')


if __name__=='__main__':
    verify()
