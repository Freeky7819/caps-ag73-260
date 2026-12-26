"""Neodvisno štetje baze K. Iz Codexove kode uporabi samo datoteko načrta; brez uvoza zagon.py."""
import sqlite3,hashlib,random,sys
from collections import Counter
DB,PLAN,OUT=sys.argv[1:4]; SER='18074da7c831a030ebac0a8b5e0e41a106f5bc22acf511d71bd3ee7eb696b6bd'
G=[list(map(int,l.split())) for l in open(PLAN)]
assert G[0][0]==0 and all(x[1]==y[0] for x,y in zip(G,G[1:]))
d=sqlite3.connect(f'file:{DB}?mode=ro',uri=True)
assert d.execute('select key,part,n from meta').fetchall()==[(SER,0,1)]
R=[]
for i,l,h in d.execute('select id,line,hash from done order by id'):
    assert hashlib.sha256((SER+' '+l).encode()).hexdigest()==h
    v=list(map(int,l.split())); assert v[0]==i and len(v)==11; R.append(v)
# intervali: natančna razdelitev [0, konec), brez vrzeli in prekrivanj, vsak znotraj ene skupine
assert [r[0] for r in R]==list(range(len(R))) and R[0][1]==0 and R[-1][2]==G[-1][1] and all(a[2]==b[1] for a,b in zip(R,R[1:]))
g=0; pr=Counter(); ma=Counter(); tab=Counter()
for r in R:
    while r[1]>=G[g][1]: g+=1
    assert G[g][0]<=r[1]<r[2]<=G[g][1]
    ids=G[g][7:]; assert r[3]==(r[2]-r[1])*len(ids); pr[g]+=r[3]; ma[g]+=r[4]
    for t in ids: tab[t]+=r[2]-r[1]
assert all(pr[k]==(x[1]-x[0])*len(x[7:]) and ma[k]==x[2] for k,x in enumerate(G))
print('blokov',len(R),'skupin',len(G),'parov',G[-1][1],'primerov',sum(pr.values()),'masa',sum(ma.values()),'tabel',len(tab),'najmanj primerov na tabelo',min(tab.values()))
print('vsote: domene vozlišča listi razdalje izčrpne priče',[sum(r[k] for r in R) for k in range(5,11)])
r=random.Random(20261225); S=set(r.sample(range(len(R)),300))|{x[0] for x in sorted(R,key=lambda x:-x[6])[:20]}
with open(OUT,'w') as f: [f.write(f'{R[i][0]} {R[i][1]} {R[i][2]}\n') for i in sorted(S)]
with open(OUT+'.prav','w') as f: [f.write(' '.join(map(str,R[i]))+'\n') for i in sorted(S)]
print('vzorec za ponovitev',len(S),'delež vozlišč',round(sum(R[i][6] for i in S)/sum(x[6] for x in R),4))
