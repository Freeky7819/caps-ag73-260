"""Branje samo obeh dovoljenih JSON. Prevedemo v števila za C++."""
import json
from pathlib import Path

VHOD = Path(__file__).resolve().parent.parent/'X-20261223-kape-geometrija'/'vhodi'

def load(name):
    with (VHOD/(name+'.json')).open(encoding='utf-8') as f:
        return json.load(f)

def tables():
    t = load('mreze361')
    if not (len(t)==361 and all(len(m)==3 and all(len(r)==3 and
            all(type(x) is int for x in r) for r in m) for m in t)):
        raise ValueError('Oblika tabel')
    return [sum(m, []) for m in t]

if __name__ == '__main__':
    data = tables()
    print(len(data))
    for m in data:
        print(*m)
    models = load('kape40')
    print(len(models))
    for row in models:
        if len(row)!=40 or any(type(x) is not int for x in row):
            raise ValueError('Oblika modela')
        print(*row)
