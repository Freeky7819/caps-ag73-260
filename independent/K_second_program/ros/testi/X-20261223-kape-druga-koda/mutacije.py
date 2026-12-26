#!/usr/bin/env python3
"""V začasni kopiji pod .build vključimo vsakič eno samo spremembo."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

mutations=[
    ('polje.hpp','ban[i][j]=bit(third[i][j]);','ban[i][j]=bit(plus4[i][j]);',
     'kontrola','napačen predznak tretje točke','Dopolnilo para'),
    ('vogali.hpp','{-1,3,1,0}','{-1,4,1,0}',
     'kontrola','napačna fiksna celica med S0 in S1','Povezava vogalov'),
    ('polje.hpp','shift(a.z,minus4[0][v])','shift(a.z,v)',
     'kontrola','enak predznak obeh strigov v plasteh','Invarianca striga'),
    ('razredi.hpp','if (wanted[h[b]][h[y]]) {',
     'if (wanted[h[b]][h[y]] && !(sign==2 && h[y]==h[z])) {',
     'pripravi','izpust zamenjave ob enakosti','Razrez 242 × 3 se ne ujema'),
    ('razredi.hpp','for (const auto& g:c.group) verify_map(c.x,g);',
     'if (c.group.size()>1) c.group.pop_back();',
     'pripravi','izgubljen avtomorfizem','Drugo štetje avtomorfizmov'),
    ('vogali.hpp','if (pop(s.free[i])<s.need[i]) return false;',
     'if (pop(s.free[i])<=s.need[i]) return false;',
     'kontrola','izguba veje pri natančni kvoti','Manjkajoča pozitivna priča'),
    ('razdalja.hpp','if (d>=112 || d>=int(t.size())) return false;',
     'if (d>=83 || d>=int(t.size())) return false;',
     'kontrola','napačen rob za d=83','Filter oddaljenosti je sprejel podkapo H'),
    ('deli.hpp','U64 w=(e-z)*rep.count;','U64 w=2*(e-z)*rep.count;',
     'plan','dvojna teža orientacije','Razvita masa'),
]

def main():
    with TemporaryDirectory(dir='.build') as root:
        tmp=Path(root)
        # En prevod, ločeni procesi. Pogoj je vedno enak skozi ves proces.
        for path in [Path('druga.cpp'),*Path('.').glob('*.hpp')]:
            data=path.read_text()
            for i,(name,old,new,*_) in enumerate(mutations,1):
                if path.name!=name:
                    continue
                if old not in data:
                    raise ValueError(f'Mesto spremembe {i} manjka')
                # Pri stavkih, ki odprejo blok, zamenjamo samo pogoj.
                if old.endswith(' {'):
                    expr=f'if (fault=={i} ? ({new[4:-3]}) : ({old[4:-3]})) {{'
                elif old.startswith('U64 w='):
                    expr=f'U64 w=fault=={i} ? ({new[6:-1]}) : ({old[6:-1]});'
                elif old.startswith('{'):
                    expr=old.replace('3','(fault==2?4:3)')
                elif old.startswith('shift(') or old.startswith('ban['):
                    if old.startswith('shift('):
                        expr=f'(fault=={i} ? {new} : {old})'
                    else:
                        expr=f'if (fault=={i}) {{ {new} }} else {{ {old} }}'
                else:
                    expr=f'if (fault=={i}) {{ {new} }} else {{ {old} }}'
                data=data.replace(old,expr,1)
            if path.name=='druga.cpp':
                data='#include <cstdlib>\nconst int fault=std::atoi(std::getenv("FAULT"));\n'+data
            if path.name=='vogali.hpp':
                data=data.replace('constexpr int BETWEEN','const int BETWEEN')
            (tmp/path.name).write_text(data)
        exe=tmp/'napake'
        subprocess.run(['g++','-std=c++17','-O2','-fopenmp',tmp/'druga.cpp','-o',exe],check=True)
        for i,(*_,cmd,label,msg) in enumerate(mutations,1):
            args=[exe,cmd]
            if cmd=='plan':
                args.extend(['.build/podatki','.build/katalog'])
            with open('.build/podatki','rb') as f:
                p=subprocess.run(args,env=dict(os.environ,FAULT=str(i)),stdin=f,
                                 stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=30)
            output=p.stderr.decode().strip().splitlines()[-1]
            print(f'{i}. {label} → {output}',flush=True)
            if p.returncode!=2 or msg not in output:
                raise RuntimeError(f'Kontrola {i} ni zaznala pričakovane napake')
        print(f'Zaznanih {len(mutations)}/{len(mutations)}')

if __name__=='__main__':
    main()
