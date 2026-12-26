"""Preseki 41/41 v oddaljeni 100-kapi. Vhodi in ukazi v OZKI100.md."""
import sys
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from hashlib import sha256
from functools import partial

ROOT=Path(__file__).resolve().parent
MODES=('16','15','10','5','r')
FILES={
    'presek.cpp':'b94fcff7302d3645dac735ce4bfa6b942daaea3e5fa70b80d4fae6e013b71724',
    'ozki101.py':'6ca7d6cbbb295d6f68e51cb7ca97758ce7b2c441fe58f3ab6e11017939e8c007',
    'stik102.py':'058ad363222ed9a41f84b1b717f686fb7eb3f0838eaf9317edd2260e46d0377a',
    'ostali.py':'857456e2c6670dd21de9ab2513c0cfe1a7cbacd8a1a4b6ba20615d6f85f9edd1',
    'oba41.py':'a9607e8ea123aa06e0eae179b3d03d24e54bfaa5ea4085038462e48aad7214eb',
    'stik.py':'b2f329e04e769bcbb8d22cc47c84eee09b695f608a657ad8aa2f19f5d4a6977c'
}

def check(ok,why='ozki100'):
    if not ok:
        raise ValueError(why)


def repeat(S,exe,mode,workers,bank):
    # Uporabimo enake sezname leg in iste meje blokov kot ozki101.
    from ozki101 import jobs
    from stik102 import solve
    ref=(S/'rezultati'/('ozki101_'+mode+'.txt')).read_text('ascii')
    header=sorted(list(map(int,t.split()[:6])) for t in ref.splitlines())
    check(header==[r[:6] for r in bank])
    done=[]
    if not exe:
        done=sorted(list(t[:6]) for t in jobs(mode,workers))
        check(done==header)
        return
    with ThreadPoolExecutor(workers) as pool:
        running=set()
        f=partial(solve,target='100')
        for q in jobs(mode,workers):
            running.add(pool.submit(f,(exe,q)))
            if len(running)>=2*workers:
                r=next(as_completed(running))
                running.remove(r)
                done.append(r.result())
        for r in as_completed(running):
            done.append(r.result())
    check(sorted(done)==bank)


def main():
    data=json.loads((ROOT/'ozki100.json').read_text('ascii'))
    check(set(data)==set(MODES))
    S=exe=None
    modes=MODES
    if len(sys.argv)>1:
        check(len(sys.argv)>=3,'ozki100.py imenik_S --glave|EXE [delavci [načini]]')
        S=Path(sys.argv[1]).resolve(strict=True)
        for f,h in FILES.items():
            body=(S/f).read_bytes().replace(b'\r\n',b'\n')
            check(sha256(body).hexdigest()==h,f)
        sys.path.insert(0,str(S))
        if sys.argv[2]!='--glave':
            exe=str(Path(sys.argv[2]).resolve(strict=True))
        workers=int(sys.argv[3]) if len(sys.argv)>3 else 1
        check(1<=workers<=16)
        modes=tuple(sys.argv[4:]) or MODES
        check(len(set(modes))==len(modes) and set(modes)<=set(MODES))
    allrows=[]
    print('Razred, bloki, pari leg, po prvih mejah, vozlišča, s pričo, odprto')
    for mode in MODES:
        bank=data[mode]
        check(bank and sorted(bank)==bank)
        check(len({tuple(r[:6]) for r in bank})==len(bank))
        for r in bank:
            check(len(r)==11 and all(type(k)==int and k>=0 for k in r))
            check(r[1]==4141 and r[6]==r[4]*r[5]>0 and r[6]>=r[7]>=r[9] and r[8]>=r[7] and r[10]==0)
            check(r[2] in {'16':range(16,21),'15':(15,),'10':range(10,15),'5':range(5,10),'r':range(4,10)}[mode])
        if S and mode in modes:
            repeat(S,exe,mode,workers,bank)
            print('Ponovljeno',mode,'vse vrstice' if exe else 'glave blokov',flush=True)
        allrows.extend(bank)
        print(mode,len(bank),*[sum(r[i] for r in bank) for i in range(6,11)],flush=True)
    print('Vse',len(allrows),*[sum(r[i] for r in allrows) for i in range(6,11)])
    check(100-2*41+1>4 and 3*41>100)
    if not exe or set(modes)!=set(MODES):
        print('Pogojno ob popolnosti in pravilnosti neponovljenih pregledov.')
    print('Smeri z nivojem 41 največ 1. Takšnih nivojev največ',100//41)
    print('Ob OD98 nivojev 41+ največ',100//41+1)
    print('Ob STIKH v vsakem H obe 100-kapi oddaljeni.')


if __name__=='__main__':
    main()
