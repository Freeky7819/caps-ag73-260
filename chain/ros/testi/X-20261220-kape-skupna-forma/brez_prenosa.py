"""Kontrola vzorca blokov s ponastavitvijo omejitve pred vsako četverico."""

from pathlib import Path
import sys
import argparse
import json
from collections import defaultdict, Counter

HERE = Path(__file__).resolve().parent
A = HERE.parent / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(A))
from stikpqr import run, groups, check
from poravnave40 import blocks, encode


def prepare(path):
    s = (A / "stikpqr.cpp").read_text(encoding="utf-8-sig")
    before = "if(s.fit(pool,k,cut)){"
    check(s.count(before) == 1 and s.count("if(!s.fit(pool,k,cut))continue;") == 1)
    # Prvi klic za vsak k začne od nič. Drugi klic še vedno uporabi novo pričo.
    s = s.replace(before, "if(s.fit(pool,k,0)){")
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(s)


def selected(r):
    # Vse vrstice s pričo in največ 20 milijoni vozlišč v izvirniku,
    # vse s pričo in obratom ter najmanjši blok s pričo pri a=17.
    return r[11] > 0 and (
        r[10] <= 20_000_000 or r[2] > r[3] or (r[0] == 778 and r[2:4] == [8, 8])
    )


def verify(path):
    exe = path.resolve(strict=True)
    data = json.loads((A / "stikpqr.json").read_bytes())
    D = groups(data["labels"])
    jobs = defaultdict(list)
    for r in data["rows"]:
        if selected(r):
            jobs[r[0]].append(r)
    old = Counter()
    new = Counter()
    visited = set()
    for j, x, G, legs in blocks():
        if j not in jobs:
            continue
        cmds = []
        for r in jobs[j]:
            u, v = sorted(r[2:4])
            cmds.append((u, v, D[r[1], u, v], 0, 1))
        actual = run(exe, encode(x, G, legs), cmds)
        for t, r in zip(actual, jobs[j], strict=True):
            check(len(t) == 12 and t[:9] == r[1:10] and t[-1] == 0)
            check(t[10] >= r[11])
            key = (j, *sorted(r[2:4]))
            check(key not in visited)
            visited.add(key)
            for tally, a in [(old, r[1:]), (new, t)]:
                tally["obrati"] += a[1] > a[2]
                tally["pari"] += a[4] * a[5]
                tally["četverice"] += a[8]
                tally["vozlišča"] += a[9]
                tally["priče"] += a[10]
                tally["odprto"] += a[11]
        if len(visited) == sum(map(len, jobs.values())):
            break
    check(len(visited) == 297 and new["obrati"] == 20)
    print("Ponovljeni bloki", len(visited))
    print("Z ohranjanjem priče", sorted(old.items()))
    print("Vedno znova", sorted(new.items()))
    print("OK")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("pripravi", "overi"))
    p.add_argument("path", type=Path)
    args = p.parse_args()
    (prepare if args.mode == "pripravi" else verify)(args.path)
