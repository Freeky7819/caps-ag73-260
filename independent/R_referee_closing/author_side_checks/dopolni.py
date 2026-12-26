"""Claude: tri vrzeli recenzije R. (a) katalog 6 izbrisov proti paketu + tranzitivnost; (b) ODBOJ (3): 36-sloj M in 45-kapa imata <=33 skupnih; (c) BLIZU: zunanje tocke M so dve orbiti."""
import sys,itertools
sys.path.insert(0,sys.argv[1])
from pairs import A as AA
from geometry import V
M=[tuple(V[i]) for i in AA]; MS=set(M); th=lambda a,b:tuple((-x-y)%3 for x,y in zip(a,b))
assert len(MS)==112 and all(th(a,b) not in MS for a,b in itertools.combinations(M,2))
# linearni avtomorfizmi M (M=-M, sredisce 0): slike baze iz M, iskanje generatorjev
basis=[]; 
def vrsta(vs):
    R=[list(v) for v in vs]; r=0
    for c in range(6):
        q=next((i for i in range(r,len(R)) if R[i][c]%3),None)
        if q is None: continue
        R[r],R[q]=R[q],R[r]; k=R[r][c]; R[r]=[x*k%3 for x in R[r]]
        for i in range(len(R)):
            if i!=r and R[i][c]: f=R[i][c]; R[i]=[(x-f*y)%3 for x,y in zip(R[i],R[r])]
        r+=1
    return r
for p in M:
    if vrsta(basis+[p])>len(basis): basis.append(p)
    if len(basis)==6: break
pts=list(itertools.product(range(3),repeat=6)); coord={}
for c in pts: coord[tuple(sum(k*b[i] for k,b in zip(c,basis))%3 for i in range(6))]=c
C=[coord[p] for p in M]; lvl=[[c for c in C if max([i for i in range(6) if c[i]],default=0)==i] for i in range(6)]
def aut(first):
    im=[]
    def rec(i):
        if i==6: return True
        for q in ([first] if i==0 else M):
            im.append(q)
            if all(tuple(sum(k*im[j][t] for j,k in enumerate(c[:i+1]))%3 for t in range(6)) in MS for c in lvl[i]) and vrsta(im)==i+1 and rec(i+1): return True
            im.pop()
        return False
    return im[:] if rec(0) else None
gens=[aut(q) for q in M]; assert all(gens)
print('(a) Aut(M) je tranzitivna na 112 tockah: za vsako tocko najdena linearna slika baze')
app=lambda g,p:tuple(sum(k*b[i] for k,b in zip(coord[p],g))%3 for i in range(6))
ext=[p for p in pts if p not in MS]; left=set(ext); orb=[]
while left:
    s=[left.pop()]; n=1
    while s:
        x=s.pop()
        for g in gens:
            y=app(g,x)
            if y in left: left.discard(y); s.append(y); n+=1
    orb.append(n)
print('(c) orbite zunanjih tock:',sorted(orb))
import legasest
mine={tuple(sorted((tuple(map(int,k.split(','))),int(v)) for k,v in (z.rsplit(':',1) for z in l.split()))) for l in open('kat6.txt')}
theirs={tuple(sorted(h.items())) for h in legasest.tables()}
print('(a) katalog 6: moj',len(mine),'paket',len(theirs),'enaka mnozica',mine==theirs)
dot=lambda u,x:sum(a*b for a,b in zip(u,x))%3
n=0; mx=0
for u in pts:
    if not any(u) or next(x for x in u if x)!=1: continue
    L=[[p for p in M if dot(u,p)==j] for j in range(3)]
    if sorted(map(len,L))!=[36,36,40]: continue
    H=[[p for p in pts if dot(u,p)==j] for j in range(3)]
    for j in range(3):
        if len(L[j])!=36: continue
        # stevilo sekant skozi zunanje tocke sloja; po izbrisu 2 tock je tocka prosta, ce so vse sekante zadete
        sec={p:[] for p in H[j]}
        for a,b in itertools.combinations(L[j],2): sec[th(a,b)].append((a,b))
        S=set(L[j]); n+=1
        for d in itertools.combinations(L[j],2):
            D=set(d); fr=sum(1 for p in H[j] if p not in S and all(a in D or b in D for a,b in sec[p])); mx=max(mx,fr)
print('(b) slojev s 36:',n,'; po izbrisu 2 tock najvec prostih zunanjih tock',mx,'-> kapa z >=34 skupnimi ima najvec',34+mx,'<45' if 34+mx<45 else 'NE ZADOSCA')
