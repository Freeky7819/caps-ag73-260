"""Obvezni seznam pri 261 točkah. Brez geometrijskih pregledov. Glej MOD9_261.md."""
from functools import lru_cache
from itertools import product
from math import factorial,prod
from pathlib import Path
import json


def check(ok):
    if not ok:
        raise ValueError('napaka pri seznamu')


def kind(p):
    return p[0]%3 if p[0]%3==p[1]%3 else 3


def vh(p):
    a,b,c=p
    return (a*a+b*b+c*c-a*b-b*c-a*c,prod(3*t-261 for t in p))


@lru_cache(None)
def support(k,d):
    # Glej dokaz z vodilnim koeficientom.
    if not k:
        return 1
    return min((3-i)*support(k-1,d-i) for i in range(min(2,d)+1))


def lifts():
    # Preverimo odčitka na vseh ostankih in stopnjo po x^3=x na {-1,0,1}.
    for t in range(9):
        check((t**3-(t%3==1)+(t%3==2))%9==0)
        check((1-t**6-(t%3==0))%9==0)
    for n in (3,6):
        high=0
        for powers in product(range(3),repeat=7):
            if sum(powers)!=n:
                continue
            c=factorial(n)//prod(factorial(i) for i in powers)
            if n==6:
                check(c%9==0)
                high+=1
        if n==6:
            check(high>0)
    check((261-87)//3%3==1)


def quadratic(k):
    # Diagonalni koeficienti so ±1 in 0. En par nasprotnih predznakov
    # pri r=2 daje podprostor ničel s pogojem x1=x2.
    for r in range(1,k+1):
        for i in range(r+1):
            vals=[(sum(x[:i])-sum(x[i:]))%3 for x in product((0,1,1),repeat=r)]
            m,n=[vals.count(j)*3**(k-r) for j in (1,2)]
            check(m%2==n%2==0)
            yield (r,i),m//2,n//2


def profiles():
    return [(x,y,261-x-y) for x in range(112,86,-1)
            for y in range(x,0,-1) if 0<=261-x-y<=y]


def verify():
    cert=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    l,d=cert['coefficients']
    check(type(l)==type(d)==int and d>0)
    P=profiles()
    check(len(P)==507)
    v=261*(2187-261)//2
    h=261*(2187-261**2)
    total=l*v+d*h
    base={t for t in P if vh(t)[0] and vh(t)[1]*v<=vh(t)[0]*h}
    skip={tuple(t) for t in cert['skip']}
    check(len(base)==139 and len(skip)==3 and skip<=base)
    C=base-skip
    check(sorted(C,reverse=True)==[tuple(t) for t in cert['keep']])
    def price(t):
        a,b=vh(t)
        return l*a+d*b
    ok=[t for t in P if t not in C]
    values=[min(price(t) for t in ok if kind(t)==i) for i in range(4)]
    check(values[0]==0 and min(values[1:])>0)
    three=min(price(t) for t in ok if kind(t)==0 and len({z%9 for z in t})==3)
    four=min(price(t) for t in ok if kind(t)==0 and {z%9 for z in t} in ({0},{3}))
    check(three>0 and four>0)
    check(all(len({z%9 for z in t}) in (1,3) for t in P if kind(t)==0))
    lifts()
    print('Profilov',len(P),'prej',len(base),'ostane',len(C),'ob S=0',sum(kind(t)!=3 for t in C))
    print('Iz izbire izpustimo',sorted(skip))
    print('Skupna cena',total,'minimumi',values,'tretji in četrti red',three,four)
    low=sorted(t for t in C if t[0]<=100)
    check(len(low)==4)
    for k in (6,7):
        trans=(1093-(3**k-1)//2)*values[3]
        rows=list(quadratic(k))
        generic=min(m*values[1]+n*values[2] for ri,m,n in rows if k==7 or ri!=(2,1))
        cases=[('q običajna',generic,0)]
        def zero(tag,sub,base):
            n=support(sub,3)//2
            m=(support(sub,4)-1)//2
            check(n==3**(sub-2) and m==(3**(sub-2)-1)//2)
            cases.extend([(tag+' C',base+n*three,3),(tag+' F',base+m*four,4)])
        zero('q=0',k,0)
        if k==6:
            check(((2,1),81,81) in rows)
            zero('q razcepljena ranga 2',5,81*sum(values[1:3]))
        bounds=[]
        for tag,cost,order in cases:
            value=trans+cost
            check(value>total)
            def deficit(t):
                b=values[kind(t)]
                if kind(t)==0:
                    if order==3 and len({z%9 for z in t})==3:
                        b=max(b,three)
                    if order==4 and {z%9 for z in t} in ({0},{3}):
                        b=max(b,four)
                return max(0,b-price(t))
            check(all(deficit(t)==0 for t in ok))
            vec=[]
            for last in low:
                vmax=max(deficit(t) for t in low if t<=last and (k==6 or kind(t)!=3))
                check(vmax>0)
                vec.append((value-total+vmax-1)//vmax)
            print('dim',k,tag,'spodnja vsota',value,'presežek',value-total,'štetja',vec)
            bounds.append(vec)
        print('dim',k,'najmanj smeri v C pri zgornjih pragovih',low,list(map(min,zip(*bounds))))
    print('Nujen profil s seznama',len(C),'ob a(6) <= 112.')


if __name__=='__main__':
    verify()
