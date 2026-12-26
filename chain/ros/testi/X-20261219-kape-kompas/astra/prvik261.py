"""Prvi (99,99,63) pri 261 točkah. Vhodi geometrije so v PRVIK261.md."""
import json
from itertools import permutations, product
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import meja as m
from meja import check,vh
import trije263 as v

K=(99,99,63)
R=range(3)
CASES={'NN':((),(),()),'ND':((3,),(1,5,9),(3,)),
       'DD':((1,9,12,15),(1,3,12,15),())}


def targets():
    profiles=m.profiles(261,112)
    C=set(m.critical(261,112,7,profiles))-{(105,96,60),(101,97,63),(99,98,64)}
    cert=json.loads((ROOT/'mod9_261.json').read_bytes())
    check(len(C)==136 and sorted(C,reverse=True)==list(map(tuple,cert['keep'])))
    check(min(C)==K)
    # Ena pomeni drug pogled K, nič poljuben drug dovoljen profil.
    return {p[:2]:int(q==K) for q in profiles if q not in C or q==K for p in permutations(q)}


def weights(tag,w):
    keys={'=v0','=h0','=v1','=h1','=v2','=h2','=cross'}
    for j,c in enumerate(tag):
        i=str(j)
        if c=='N':keys.update(('=sp'+i,'loss'+i,'cen'+i))
        if c=='D':keys.add('big'+i)
    if tag=='DD':
        keys.update(('double0','double1','gram'))
        for a,b in [(k+'0',k+'1') for k in ('=v','=h','big','double')]+[
                ('kl0.'+str(i),'kl1.'+str(j)) for i,j in [(1,1),(9,3),(12,12),(15,15)]]:
            check(w[a]==w[b])
    for j,L in enumerate(CASES[tag]):
        keys.update('kl%d.%d'%(j,i) for i in L)
    check(set(w)==keys and all(type(z)==int and (k.startswith('=') or z>=0)
                              for k,z in w.items()))


def delta(row):
    return (row[1]-row[2])%3


def rowprice(tag,w,j,row,signal):
    n=K[j]
    i=str(j)
    u,h=vh(row)
    cost=w['=v'+i]*(364*u-n*(729-n)//2)+w['=h'+i]*(364*h-n*(729-n*n))
    if j<2:
        a,b,c=sorted(row,reverse=True)
        if tag[j]=='N':
            cost+=w['=sp'+i]*(364*(c<=22)-56)
            cost+=w['loss'+i]*(364*max(0,22-c)-11*(112-n)+9)
            cost+=w['cen'+i]*(364*(c if c<=22 else a)-121*n)
        else:
            cost+=w['big'+i]*(1-364*(a>=42))
            if tag=='DD':
                cost+=w['double'+i]*(1-364*(a==b==41))
    x,y,z=signal
    for b in CASES[tag][j]:
        d=(b//9*x+b//3%3*y+b%3*z)%3
        cost+=w['kl%d.%d'%(j,b)]*(364*(d==0)*(u-n)+121*n-n*(243-n)//2)
    return cost


def mix(x,y):
    a,b,c=x
    d,e,f=y
    return (a*d+b*f+c*e,a*f+b*e+c*d,a*e+b*d+c*f)


def other_views(x,y,z):
    for q in R:
        U=[(x[i],y[(i+q)%3],z[(i-q)%3]) for i in R]
        U.sort(key=sum,reverse=True)
        if tuple(map(sum,U))==K:
            yield U


def more(w,x,y,z,k):
    # Le pri več pojavih K. Upoštevamo vse usmeritve prek simetrije uteži.
    extra=list(other_views(x,y,z))
    check(len(extra)==k)
    rows=[(x,y,z),*extra]
    plus=0
    for r,U in enumerate(rows):
        if any(sorted(row)[1]>41 for row in U[:2]):
            return None
        a,b,c=U
        if r:
            sig=tuple(map(delta,U))
            plus+=sum(rowprice('DD',w,j,row,sig) for j,row in enumerate(U))
            plus+=w['=cross']*(1092*sum(i*l for i,l in zip(mix(a,b),c))-363*99*99*63)
            plus+=w['gram']*63*198
        other=list(other_views(a,b,c))
        check(len(other)==k)
        plus+=w['gram']*364*sum(261*D[2][2]-63**2 for D in other)
    return plus


def run(tag,w,P,flags,Z):
    weights(tag,w)
    X,Y,_=v.full_rows(K,*['A' if c=='N' else 'D' for c in tag])
    if tag[0]=='N':X=[x for x in X if m.fits6(x,'hill',False)]
    if tag[1]=='N':Y=[y for y in Y if m.fits6(y,'hill',False)]
    T=[{p:[rowprice(tag,w,i,p,t) for t in product(R,repeat=3)] for p in rows}
       for i,rows in enumerate((X,Y,Z))]
    count=bad=0
    peak=None
    dist=[0]*4
    grouped,w2=tag=='DD',w.get('gram',0)*63*198
    cross=w['=cross']
    for x in X:
        a,b,c=x
        for y in Y:
            d,e,f=y
            alive=(flags[a,d][0]&flags[b,e][1]&flags[c,f][2]&
                   flags[a,e][2]&flags[b,f][0]&flags[c,d][1]&
                   flags[a,f][1]&flags[b,d][2]&flags[c,e][0])
            if not alive:continue
            u,vv,ww=mix(x,y)
            ij=9*delta(x)+3*delta(y)
            base=[T[0][x][j]+T[1][y][j]+w2 for j in range(ij,ij+3)]
            while alive:
                bit=alive&-alive
                alive-=bit
                z=Z[bit.bit_length()-1]
                g,h,l=z
                p=P.get((a+d+g,b+e+h))
                if p is None:continue
                q=P.get((a+e+l,b+f+g))
                if q is None:continue
                r=P.get((a+f+h,b+d+l))
                if r is None:continue
                count+=1
                k=p+q+r
                j=(h-l)%3
                price=base[j]+T[2][z][ij+j]+cross*(1092*(u*g+vv*h+ww*l)-363*99*99*63)
                if grouped and k:
                    add=more(w,x,y,z,k)
                    if add is None:
                        bad+=1
                        continue
                    price+=add
                dist[k]+=1
                check(price<0,(tag,x,y,z,price))
                if peak is None or price>peak:peak=price
    check(count==sum(dist)+bad and count>0)
    print(tag,'mreže',count,'odpade po OD98 pri drugem K',bad,'po številu drugih K',dist,
          'največja cena',peak,'uteži',len(w),flush=True)
    return [count,bad,dist,peak]


def verify():
    data=json.loads((ROOT/'prvik261.json').read_bytes())
    P=targets()
    check(len(P)==sum(len(set(permutations(p))) for p in m.profiles(261,112)
                      if p[:2] in P))
    Z=v.full_rows(K,'A','A')[2]
    masks=[[0]*46 for i in R]
    for j,z in enumerate(Z):
        for i,k in enumerate(z):masks[i][k]|=1<<j
    flags={}
    for a,b in product(range(46),repeat=2):
        ok=[c for c in range(46) if a+b+c<104 or
            (a+b+c<=112 and m.fits6((a,b,c),'hill',False))]
        flags[a,b]=[sum(row[k] for k in ok) for row in masks]
    for tag in CASES:
        out=run(tag,data['weights'][tag],P,flags,Z)
        check(out==data['results'][tag])
    print('Ob vhodih PRVIK261.md K ne more biti prvi. Za izbiro ostane',136-1,'profilov.')


if __name__=='__main__':
    verify()
