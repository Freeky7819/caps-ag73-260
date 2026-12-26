"""Parsevalova cena za incidenco Z v vseh smereh H. Glej RAZPRSENOST261.md."""
from pathlib import Path
from functools import lru_cache
from itertools import permutations,product
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from snop261 import check,ALL,v,m
from forme261 import types,COEFF
from obrobje261 import start
from devet261 import verify as nine

H=(100,100,61)
N,C=261,61
R=range(3)


@lru_cache(None)
def layouts(zero):
    X,Y,Z=v.full_rows(H,'D','D')
    # En bit je ena urejena vrstica z. Dodatna deljivost je le pri S=0.
    bits=[[0]*46 for j in R]
    ds=[0]*3
    for j,z in enumerate(Z):
        for i,k in enumerate(z):bits[i][k]|=1<<j
        ds[(z[1]-z[2])%3]|=1<<j
    ok=[]
    for i in R:
        U=[[0]*46 for _ in range(46)]
        for a,b in product(range(46),repeat=2):
            for d,mask in enumerate(bits[i]):
                n=a+b+d
                if n<=100 or n<=112 and m.fits6((a,b,d),'hill',False):
                    U[a][b]|=mask
        ok.append(U)
    return X,Y,Z,ok,ds


def grids(zero,bad):
    X,Y,Z,(B0,B1,B2),ds=layouts(zero)
    T=[[False]*113 for _ in range(113)]
    for p in ALL:
        if p in bad:continue
        for r,s,_ in permutations(p):T[r][s]=True
    for x in X:
        a,b,c=x
        for y in Y:
            d,e,f=y
            alive=B0[a][d]&B1[b][e]&B2[c][f]&B2[a][e]&B0[b][f]&B1[c][d]&B1[a][f]&B2[b][d]&B0[c][e]
            if zero:alive&=ds[(c-b+f-e)%3]
            if not alive:continue
            u0,u1,v0,v1,w0,w1=a+d,b+e,a+e,b+f,a+f,b+d
            while alive:
                bit=alive&-alive
                alive-=bit
                z=Z[bit.bit_length()-1]
                g,h,l=z
                if not (T[u0+g][u1+h] and T[v0+l][v1+g] and T[w0+h][w1+l]):continue
                ps=((u0+g,u1+h,c+f+l),(v0+l,v1+g,c+d+h),(w0+h,w1+l,c+e+g))
                count=gram=0
                for j,p in enumerate(ps):
                    if 100 in p and C in p:
                        # Vsak H, tudi prečni, ima tip DD.
                        count+=1
                        gram+=N*z[(p.index(C)-j)%3]-C*C
                        for i,q in enumerate(p):
                            if q==100 and (x[i]>=42)+(y[(i+j)%3]>=42)+(z[(i-j)%3]>=42)>1:break
                        else:continue
                        break
                else:
                    yield x,y,z,ps,1+364*count,C*(N-C)+364*gram


def fields(table):
    for rec in table:
        check(len(rec)==7 and all(type(w)==int for w in rec) and 0<=rec[0]<13 and min(rec[4:])>=0)
        low=min(sum(i*j for i,j in zip(rec[1:],row,strict=True)) for row in types(H))
        check(low>=0,(rec[0],low))
        print('  Forma',COEFF[rec[0]],'minimum',low,flush=True)

    @lru_cache(None)
    def weight(qx,qy,qz):
        d=e=f=g=0
        for i,u,v0,w,l,j,k in table:
            r,s,h=COEFF[i]
            q=(r*qx+s*qy+h*qz)%3
            d+=w
            if q==1:d+=v0
            if q==0:
                d+=u
                e+=l
                f+=j
                g+=k
        return d,e,f,g
    return weight


def variance(bt,bad):
    beta={}
    for raw,coef in bt:
        p=tuple(raw)
        check(p in ALL and p not in beta and p not in bad and len(coef)==3)
        check(all(type(x)==int for x in coef))
        for order in permutations(R):
            tag=tuple(p[i] for i in order)
            b=tuple(coef[i] for i in order)
            check(beta.setdefault(tag,b)==b,'neujemanje enakih nivojev')
    const={p:sum(a*(2*C*n+a) for a,n in zip(b,p,strict=True)) for p,b in beta.items()}
    at=beta.get(H,(0,0,0))[2]
    base=2*at*N*C-const.get(H,0)

    def pay(z,ps):
        total=0
        for i,p in enumerate(ps):
            if p not in beta:continue
            a,b,c=beta[p]
            total+=2*N*(a*z[-i]+b*z[1-i]+c*z[2-i])-const[p]
        return base+364*total
    return pay


def make(record,zero,bad,low,high):
    n,k,w,bt,table=record
    check(type(n)==int and n>0 and type(k)==int and k in (low,high))
    names={'=cross'}|{name+str(j) for name in ('=v','=h') for j in R}
    if not zero:names.add('=d')
    anchors=[[] for j in R]
    good={'gramz','price','hlo','hhi'}
    for i in R:
        if i<2:good.update(p+str(i) for p in ('big','single','dupl'))
        if not zero:good.update(('ker'+str(i),'ku'+str(i)))
        for j in range(1 if zero else 3):
            ks=[p+str(i)+str(j) for p in ('U','u','R','r','J','j')]
            good.update(ks)
            if any(p in w for p in ks):anchors[i].append((j,*(w.get(p,0) for p in ks)))
    check(set(w)<=names|good,(set(w)-names-good))
    check(all(type(v0)==int and (p in names or v0>=0) for p,v0 in w.items()))
    if 'hhi' in w and 'price' not in w:check(k==high)
    if 'hlo' in w or 'price' in w:check(k==low)
    check(bool(bt)==bool(w.get('price',0)))
    fg=variance(bt,bad) if bt else None
    get=fields(table)
    cross=w.get('=cross',0)
    diag=w.get('=d',0)
    zg=w.get('gramz',0)
    lp=w.get('hlo',0)
    hp=w.get('hhi',0)
    pv=w.get('price',0)

    @lru_cache(None)
    def row(j,x,d):
        a=H[j]
        V,W=m.vh(x)
        v0=(364*V-a*(729-a)//2)*w.get('=v'+str(j),0)
        v0+=(364*W-a*(729-a*a))*w.get('=h'+str(j),0)
        pairs=364*(d==0)*(V-a)+121*a-a*(243-a)//2
        v0+=pairs*w.get('ker'+str(j),0)
        # le pri S različnem od nič. VLAKNA, kadar je j=0 ali 1.
        v0+=(243*(37 if j<2 else 30)-pairs)*w.get('ku'+str(j),0)
        if j<2:
            v0+=(1-364*(max(x)>=42))*w.get('big'+str(j),0)
            v0+=(1-364*(x.count(41)==2))*w.get('dupl'+str(j),0)
            v0+=(1-364*(41 in x))*w.get('single'+str(j),0)
        u=(x[1]-x[2])%3
        z=[]
        for t,f1,f2,r1,r2,g1,g2 in anchors[j]:
            pos=(u+t*d)%3
            p=x[pos]
            F=364*p-121*a
            L=1092*(p*(p-1)//2)-120*(a*(a-1)//2)-(a-1)*F
            mn=min(H[(j+1)%3],H[(j+2)%3])
            v0+=f1*F+f2*(243-F)+r1*L+r2*((a//2)*(243-F)-L)+g2*mn*(243-F)
            if g1!=g2:z.append((pos,g1-g2))
        return v0,V,(a-x[u])%3,z

    def value(x,y,z,ps,hh,gram):
        d=(x[1]-x[2]+y[1]-y[2]+z[1]-z[2])%3
        a,va,qa,ua=row(0,x,d)
        b,vb,qb,ub=row(1,y,d)
        c,vc,qc,uc=row(2,z,d)
        q,e,f,g=get(qa,qb,qc)
        v0=a+b+c+q+e*va+f*vb+g*vc+diag*(364*(d==0)-121)
        v0+=zg*gram+lp*(hh-low)+hp*(high-hh)
        if pv:v0+=pv*(729*N*gram-k*fg(z,ps))
        # P_i = sum_j y_j z_{-i-j}
        u=y[0]*z[0]+y[1]*z[2]+y[2]*z[1]
        r=y[0]*z[2]+y[1]*z[1]+y[2]*z[0]
        s=y[0]*z[1]+y[1]*z[0]+y[2]*z[2]
        v0+=cross*(1092*(x[0]*u+x[1]*r+x[2]*s)-363*100*100*C)
        for i,wt in ua:v0+=wt*(364*(u,r,s)[i]-121*100*C)
        for i,wt in ub:v0+=wt*(364*(x[0]*z[-i]+x[1]*z[-i-1]+x[2]*z[(-i-2)%3])-121*100*C)
        for i,wt in uc:v0+=wt*(364*(x[0]*y[-i]+x[1]*y[-i-1]+x[2]*y[(-i-2)%3])-121*100*100)
        return v0
    return value


def group(data,zero,bad,intervals):
    check(len(data)==len(intervals))
    costs=[make(rec,zero,bad,lo,hi) for rec,(lo,hi) in zip(data,intervals,strict=True)]
    peaks=[None]*len(costs)
    n=0
    for g in grids(zero,bad):
        n+=1
        for j,cost in enumerate(costs):
            p=cost(*g)
            if p>=0:raise ValueError((j,p,g))
            if peaks[j] is None or p>peaks[j]:peaks[j]=p
    check(n and all(rec[0]==n for rec in data),(n,[rec[0] for rec in data]))
    for (lo,hi),p in zip(intervals,peaks,strict=True):
        print('S=0' if zero else 'S≠0','h',lo,hi,'mrež',n,'maksimum',p,flush=True)
    return n


def verify():
    data=json.loads(Path(__file__).with_suffix('.json').read_bytes())
    nine()
    B=start()
    check(len(B)==137 and H not in B)
    group(data,True,B,[(1,44),(45,1093)])
    print('V 261-kapi je vsota točk neničelna.')
    print('Smeri z vsemi ostanki različnimi',729)


if __name__=='__main__':
    verify()
