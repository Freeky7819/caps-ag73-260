"""Kratek preizkus na prvih šestih dejanskih blokih. Ne dovoli celega računa."""
import contextlib
import io
import sqlite3
import tempfile
from pathlib import Path
from types import SimpleNamespace
from zagon import schedule, part, partpath, audit, checksum, check, closing

def exercise():
    series,groups,blocks=schedule()
    check(len(blocks)>6 and [b[2] for b in blocks[:6]]==list(range(6)),
          'Prvih šest skupin mora imeti po en blok')
    with tempfile.TemporaryDirectory(dir='.build') as d:
        path=Path(d).resolve()
        for i,k in ((0,1),(0,2),(1,3),(0,0)):
            args=SimpleNamespace(mapa=path,delitev=f'{i}/2',najvec=k,niti=2)
            part(args,series,groups,blocks)
        # Tukaj omejimo SAMO pregled na šest skupin. Zadnja vrstica
        # splošnega pregleda ne sme postati sodba o K.
        out=io.StringIO()
        with contextlib.redirect_stdout(out):
            check(audit(path,2,series,groups[:6],blocks[:6]),'Izsek ni popoln')
        print('LOČENA VAJA | samo prvih šest skupin | '+out.getvalue().splitlines()[0])
        with closing(sqlite3.connect(partpath(path,0,2))) as db:
            line=db.execute('select line from done where id=0').fetchone()[0]
            vals=line.split()
            vals[4]=str(int(vals[4])+1)
            bad=' '.join(vals)
            with db:
                db.execute('update done set line=?,hash=? where id=0',(bad,checksum(series,bad)))
        try:
            audit(path,2,series,groups[:6],blocks[:6])
        except ValueError as err:
            check('dvojnega štetja' in str(err),'Nepričakovana napaka')
            print('Vaja s spremenjeno maso in obnovljenim podpisom |',err)
        else:
            raise RuntimeError('Spregledana napaka uteži')
        print('K ostaja NEODLOČENO. Vaja se ne všteva v strežniške rezultate.')

if __name__=='__main__':
    exercise()
