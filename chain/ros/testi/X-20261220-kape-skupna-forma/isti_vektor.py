"""Stik iz izbora z vektorjem S. Glej ISTI_VEKTOR.md."""

from itertools import product
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from izbor518 import (
    P,
    Q,
    R,
    TYPES,
    F,
    check,
    common,
    grids,
    initial,
    INDEX,
    models,
    lines,
    dot,
    possible,
    canonical,
    group,
    labels,
    gram,
)


def index(row, s):
    i = INDEX[tuple(sorted(row, reverse=True))]
    if not s:
        return i
    c = (row[1] - row[2]) % 3
    return i + 44 + 44 * (row[(c + s) % 3] < row[(c - s) % 3])


def tables(path, fs, direct):
    # models pregleda SHA-256, različnost, kapo in navadne histograme.
    models(path)
    raw = json.loads(Path(path).read_bytes())
    caps = [bytes.fromhex(a) for a in raw["models"]]
    pts = list(product(F, repeat=5))
    normals = [w for w in pts if any(w) and next(x for x in w if x) == 1]
    obs = [bytes(dot(w, x) % 3 for x in pts) + bytes(13) for w in normals]
    # Za vsako 40-kapo neposredno označimo izide pri s=0,1,2.
    choices = {}
    for row in product(range(21), repeat=3):
        if sum(row) == 40:
            choices[row] = tuple(index(row, s) for s in F)
    code = {a: i for i, a in enumerate(sorted(set(choices.values())))}
    ids = {r: code[z] for r, z in choices.items()}
    select = []
    for B in caps:
        l = []
        for w in obs:
            y = B.translate(w)
            a, b = y.count(0), y.count(1)
            l.append(ids[a, b, 40 - a - b])
        select.append(bytes(l))
    check(len(select) == 6326 and len(normals) == 121 and len(pts) == 243, "mere")
    print("Označenih primerov na tabelo", len(select) * len(pts), flush=True)

    def verify(f):
        check(len(f) == 132 and all(type(x) == int for x in f), "tabela")
        prices = [tuple(f[x] for x in r) for r in code]
        if direct:
            # Dodatna pot brez zlaganja koordinat v večje celo število.
            vals = [[tuple(p[t] for t in w[:243]) for p in prices] for w in obs]
            low = None
            for row in select:
                sums = map(sum, zip(*(v[i] for v, i in zip(vals, row))))
                mn = min(sums)
                low = mn if low is None else min(low, mn)
        else:
            # 243 ločenih 64-bitnih mest, vse z nenegativnimi števkami.
            # Po seštevanju 121 prispevkov prenos v sosednje mesto ni mogoč.
            shift = min(f)
            check(121 * (max(f) - shift) < 2**64, "velikost števke")
            pack = struct.Struct("<243Q")
            vals = []
            for w in obs:
                masks = [sum(1 << (64 * i) for i in range(243) if w[i] == t) for t in F]
                vals.append([dot(masks, [x - shift for x in p]) for p in prices])
            low = None
            for row in select:
                acc = sum(v[i] for v, i in zip(vals, row))
                mn = min(pack.unpack(acc.to_bytes(pack.size, "little"))) + 121 * shift
                low = mn if low is None else min(low, mn)
        print("Spodnja vsota na vseh modelih in vektorjih", low, flush=True)
        check(low >= 0, "označena cena")

    for f in fs:
        verify(f)


def validate(cert, first):
    w, f, G = cert["w"], cert["f"], cert["gram"]
    check(
        len(w) == (1 if first else 2) and len(f) == 2 and (not first or not G), "mere"
    )
    for row in w:
        check(
            len(row) == 61 and all(type(x) == int for x in row) and min(row[7:]) >= 0,
            "cena",
        )
    for k, d in G:
        check(
            type(k) == int
            and k >= 0
            and len(d) == 4
            and all(type(x) == int for x in d),
            "kvadrat",
        )
    keep = {tuple(t) for t in cert["keep"]}
    check(len(keep) == len(cert["keep"]), "ponavljanje")
    for t in keep:
        check(
            all(type(x) == int for x in t)
            and t == canonical(*t)
            and 0 <= t[0] <= t[1] <= 2
            and 16 <= t[2] <= 20,
            "šestorka",
        )
    return keep


def local(cert, t, B, large):
    f, s = common(t, B, large)
    i = int(t == R)
    value = dot(cert["w"][i], f[:7] + f[12:39] + f[48:74] + [f[10]])
    for j in range(2 if t == P else 1):
        value += cert["f"][i + j][index(B[j], s)]
    return value


def scan(t, cert, keep):
    n = skip = 0
    peak = None
    seen = set()
    for B, b, _, _ in grids(t):
        if not possible(B):
            continue
        views = [(t, B, (0, 0, 0, 1, 1, 1, 2, 2, 2)), *lines(B)]
        if any(s > t for s, _, _ in views):
            continue
        if len(views) > 1:
            hits = keep.intersection(labels(B, views))
            if hits:
                seen.update(hits)
                skip += 1
                continue
        if t == P:
            x = local(cert, t, B, b)
        else:
            x = sum(local(cert, s, W, b) for s, W, _ in views) + gram(cert, B, views)
        check(x < 0, (t, B, x))
        peak = x if peak is None else max(peak, x)
        n += 1
    print(t, "brez izbire", n, "z izbiro", skip, "največ", peak, flush=True)
    return n, peak, seen


def main(path, certpath=ROOT / "izbor361.json", direct=False):
    initial()
    certs = json.loads(certpath.read_text(encoding="utf-8"))
    tables(path, certs["P"]["f"] + certs["QR"]["f"], direct)
    alltags = set()
    for name, types in (("P", (P,)), ("QR", (Q, R))):
        cert = certs[name]
        keep = validate(cert, name == "P")
        n = 0
        peak = None
        seen = set()
        for t in types:
            count, k, found = scan(t, cert, keep)
            seen.update(found)
            n += count
            peak = max(k, peak) if peak is not None else k
        check([n, peak] == cert["expected"], ("pokritje", n, peak))
        check(seen == keep, ("neuporabljene", len(keep - seen)))
        print(name, len(keep), "šestork")
        alltags.update(keep)
    keys = set(map(group, alltags))
    print("Zveza", len(alltags), "skupin", len(keys))
    print("OK")


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if x != "--direct"]
    path = (
        args[0]
        if args
        else ROOT.parents[0] / "X-20261219-kape-kompas" / "astra" / "modeli40.json"
    )
    cert = Path(args[1]) if len(args) > 1 else ROOT / "izbor361.json"
    main(path, cert, "--direct" in sys.argv)
