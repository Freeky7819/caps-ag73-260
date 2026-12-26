"""Nadaljevalen zagon A/dalje.py: ista funkcija part() na istih blokih, vsak koncan blok se shrani. python dalje_po_delih.py <mapa A> <delavci> <datoteka stanja>"""
import sys,json,time
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import dalje
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
def run(a): j,b=a; d,bad=dalje.part(b); return j,dict(d),bad
if __name__=='__main__':
    dalje.costs(); ns=list(map(int,(dalje.DIR/'oblike.txt').read_text('ascii').split()))
    assert dalje.triple()==5; assert dalje.certify(ns)==3219981336
    ns.reverse(); ns.sort(key=lambda x:x!=10446004296)
    B=[[n] for n in ns[:1]]+[ns[j:j+32] for j in range(1,len(ns),32)]; assert sum(map(len,B))==len(ns)==len(set(ns))
    f=Path(sys.argv[3]); done={}
    if f.exists():
        for l in f.read_text().splitlines():
            try: j,d,bad=json.loads(l); done[j]=(d,bad)
            except ValueError: pass
    print('blokov',len(B),'ze koncanih',len(done),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as p, f.open('a') as o:
        for x in as_completed([p.submit(run,(j,b)) for j,b in enumerate(B) if j not in done]):
            j,d,bad=x.result(); done[j]=(d,bad); o.write(json.dumps([j,d,bad])+'\n'); o.flush()
    S=Counter(); E=[]
    for d,bad in done.values(): S+=Counter(d); E+=bad
    assert len(done)==len(B) and sum(S.values())==len(ns)*len(dalje.cases())
    print('Vseh parov',sum(S.values()),S); print('Odprte veje',len(E),E[:12]); assert not E
    for e in range(11,22):
        gap=11+e if e in(15,16) else (15 if e<=14 else 22)+max(dalje.expensive(e,a,h) for a in range((e+1)//2,e+1) for h in ([0] if False else [5]))
        print('Izbrisi',e,'najvec',gap); assert 224-e+gap<(236 if e<=16 else 268)
    print('KONCANO')
