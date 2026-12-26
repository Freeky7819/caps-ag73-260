"""Dve racionalni priči za primerjavo pogojev iz PRVI_H.md."""

from collections import Counter
import json

import prvi_h as h
from prvi_h import check, desc, dot, H, P, U
from overi_i import critical
from rang_h import signatures
from sop_h import types, energy


def legal(grid):
    x, y, z = grid
    check(tuple(map(sum, grid)) == H, "profil")
    check(all(0 <= v <= 45 and type(v) == int for r in grid for v in r), "celice")
    check(
        x == desc(x) and (y == desc(y) or y == desc(y)[::-1] and len(set(y)) == 3),
        "vrstni red",
    )
    pr = {t for t in critical(262) if t > H} | h.EXCL
    for t in h.transverse(grid):
        check(t not in pr, "prečna smer")
    for a in range(3):
        for i in range(3):
            r = x[i], y[(i + a) % 3], z[(i - a) % 3]
            check(sum(r) < 103 or sum(r) <= 112 and h.contained(r), "velik rez")
    for rows in h.views(grid):
        check(all(desc(r)[1] <= 41 for r in rows[:2]), "drugi nivo")


def witness(data, label):
    den = data["D"]
    check(type(den) == int and den > 0, "imenovalec")
    v = Counter()
    bins = Counter()
    observed = Counter()
    for a, grid in data["grid"]:
        check(type(a) == int and a > 0, "utež")
        grid = tuple(map(tuple, grid))
        legal(grid)
        for x, y, z in h.views(grid):
            for rows in [(x, y, z), (y, x, z)]:
                V = h.charges(rows)
                V[61] = h.overlap(rows)
                check(len(V) == 64, "V")
                for i, t in enumerate(V):
                    v[i] += a * t
                b = h.bin_index(rows)
                bins[b] += a
                for i, c in enumerate(P):
                    if not dot(c, U[b % 27]):
                        for j, r in enumerate(rows):
                            observed[3 * i + j] += a * h.vh(r)[0]
    check(sum(bins.values()) == 364 * den, "normalizacija")
    check(all(v[i] == 0 for i in range(8)), "identitete")
    check(all(v[i] >= 0 for i in range(8, 64) if i != 61), "neenakosti")
    valid = set(signatures(1))
    orig, kern = types(6), types(5)
    marginals = Counter()
    weights = Counter()
    ranks = Counter()
    lower = Counter()
    for a, i, r, z in data["forms"]:
        check(
            type(a) == int and a > 0 and i in range(13) and (r, tuple(z)) in valid,
            "tip",
        )
        q = tuple(x + y for x, y in zip(z[:3], z[3:]))
        ranks[i, 0] += a * r
        ranks[i, 1] += a * kern[tuple(z[3:])][0]
        weights[i] += a
        for b, n in enumerate(z):
            marginals[i, b] += a * n
        for j, n in enumerate(H):
            lower[3 * i + j] += a * energy(*orig[q], n, q[0])
    for i, c in enumerate(P):
        check(weights[i] == den, "vsota uteži")
        hist = Counter()
        for b, a in bins.items():
            hist[3 * (b // 27) + dot(c, U[b % 27])] += a
        check(all(hist[j] == marginals[i, j] for j in range(6)), "ujemanje histogramov")
        line = [k for k, p in enumerate(P) if not dot(c, p)]
        for t in (0, 1):
            check(
                len(line) == 4
                and sum(ranks[k, t] for k in line)
                >= 3 * max(ranks[k, t] for k in line),
                "rangi",
            )
    fail = [i for i in range(39) if observed[i] < lower[i]]
    if label == "brez_produktov":
        check(v[61] >= 0 and all(i in fail for i, _ in h.AMP), "ločitev s produkti")
    else:
        check(label == "brez_presekov" and not fail and v[61] < 0, "ločitev z W")
    print(label, "mrež", len(data["grid"]), "histogramov z utežjo", len(data["forms"]))
    print("Imenovalec", den)
    print("Števec W", v[61])
    print("Kršene produktne meje", fail)
    for i, _ in h.AMP:
        print(i, "števec meritve", observed[i], "števec zahtevane meje", lower[i])


def main():
    h.validate()
    h.verify()
    h.prepare()
    for label in ["brez_produktov", "brez_presekov"]:
        witness(
            json.loads((h.HERE / (label + ".json")).read_text(encoding="utf-8")), label
        )
    print("OK")


if __name__ == "__main__":
    main()
