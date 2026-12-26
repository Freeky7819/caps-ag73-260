"""Priprava in preverjanje vseh osi in oblik za dva_std.cpp. Glej PARA_STD.md."""

from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X-20261220-kape-zunaj"))
import stik
from stars import A, N


def check(ok, why):
    if not ok:
        raise ValueError(why)


def is_cap(c):
    return all(N[A[i][j]] not in c for i, j in combinations(c, 2))


def profile(q):
    return tuple(sorted(q, reverse=True))


def families():
    profiles = set()
    records = []
    lookup = defaultdict(list)
    special = 0
    for model in stik.bank41():
        c = set(model)
        check(len(c) == 41 and is_cap(c), "model")
        ext = set(range(243)) - {N[A[i][j]] for i in c for j in c}
        skip = len(ext) == 4 and is_cap(c | ext)
        special += not skip
        for triple in stik.faces(model):
            profiles.add(profile(map(len, triple)))
            if skip:
                continue
            for i, cell in enumerate(triple):
                if len(cell) < 10:
                    continue
                key = stik.sig(cell)
                for k in lookup[key]:
                    fixed, pairs = records[k]
                    f = next(stik.affine(cell, fixed), None)
                    if f is not None:
                        break
                else:
                    fixed = stik.row(cell)
                    pairs = set()
                    lookup[key].append(len(records))
                    records.append((fixed, pairs))
                    f = bytes(range(81))
                b, d = ([f[x] for x in part] for j, part in enumerate(triple) if i != j)
                pairs.add(stik.canonical(b, d))
    result = []
    for cell, pairs in records:
        G = list(stik.affine(cell, cell))
        left, right = stik.axes(pairs, G)
        check(G and pairs <= set(right), "pokritje")
        result.append((cell, left, right))
    check((len(profiles), special, len(result)) == (26, 42, 660), "družine")
    check(sum(len(L) * len(R) for _, L, R in result) == 304629, "osi")
    print(
        "Profili",
        len(profiles),
        "modeli brez dopolnitve",
        special,
        "skupne celice",
        len(result),
        flush=True,
    )
    return profiles, result


def shapes(n, profiles):
    for a, b, d, e in product(range(21), repeat=4):
        c, f, g, h = 41 - a - b, 41 - d - e, 41 - a - d, 41 - b - e
        i = n - 164 + a + b + d + e
        if min(c, f, g, h, i) < 0 or max(c, f, g, h, i) > 20:
            continue
        if any(
            profile(t) not in profiles
            for t in ((a, b, c), (d, e, f), (a, d, g), (b, e, h))
        ):
            continue
        diag = ((a, e, i), (b, f, g), (c, d, h), (a, f, h), (b, d, i), (c, e, g))
        if max(map(sum, diag)) > 45 or sum(sum(t) >= 42 for t in diag) > 1:
            continue
        if any(sum(t) == 41 and profile(t) not in profiles for t in diag):
            continue
        check(min(a, b, d, e) >= 10, "nerazpet vogal")
        yield (a, b, d, e, f, h, i)


def lines(n, profiles, cells):
    table = list(shapes(n, profiles))
    allowed = {(a, b) for a, b, *_ in table}
    yield (len(table),)
    yield from table
    blocks = []
    for cell, left, right in cells:

        def oriented(seq):
            return [
                (b, c)
                for y, z in seq
                for b, c in ((y, z), (z, y))
                if (len(cell), len(b)) in allowed
            ]

        L, R = oriented(left), oriented(right)
        if L and R:
            blocks.append((cell, L, R))
    yield (len(blocks),)
    for cell, L, R in blocks:
        yield (len(cell), *cell)
        for group in (L, R):
            yield (len(group),)
            for x, y in group:
                yield (len(x), *x, len(y), *y)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("dva_std.py EXE")
    exe = Path(sys.argv[1]).resolve(strict=True)
    profiles, cells = families()
    data = "".join(
        " ".join(map(str, row)) + "\n"
        for n in (99, 100)
        for row in lines(n, profiles, cells)
    )
    out = subprocess.check_output([str(exe)], input=data.encode("ascii"))
    counts = [tuple(map(int, s.split())) for s in out.splitlines()]
    print("n oblike bloki pari začetki vozlišča priče")
    for row in counts:
        print(*row)
    check(
        counts
        == [
            (99, 503, 382, 135529, 293460, 259639799, 4869),
            (100, 680, 500, 148857, 338148, 182605759, 3964),
        ],
        "rezultat",
    )
    print("OK")


if __name__ == "__main__":
    main()
