"""Nujni presek pri prvem K in vsoti nič. Glej TRINAJST.md."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kratek_rob import mixed, transverse, rule
from overi_i import all_triples, check, critical, desc, grids, rowinfo, vh
from visoki import contained

K = (99, 99, 63)
N = sum(K)
COSTS = {
    "NN": (
        [-6885, -94, -7182, -77, -5778, -74, -1489],
        [695822, 0, 33521],
        [869932, 103294, 34392],
        0,
    ),
    "ND": (
        [-12051, -98, -6911, -73, -9766, -112, -2472],
        [1687361, 157895, 56887],
        [1566829],
        0,
    ),
}
for bound, uv, zv, cross, od, gram, two, one in [
    (12, (-1048238, -19013), (-681320, -10740), -218031, 78238866, 40031, 0, 36599006),
    (14, (-143405, -2575), (-93485, -1466), -30093, 10814771, 5640, 2857372, 4093014),
]:
    w = [od, two, one]
    COSTS["DD" + str(bound)] = ([*uv, *uv, *zv, cross], w, w, gram)


def inputs():
    C = critical(N)
    P = {p for p in all_triples(N, 112) if p[0] % 3 == p[1] % 3 == p[2] % 3}
    D = {p for p in P if 1391 * vh(p)[0] + 20 * vh(p)[1] < 0}
    check(len(P) == 182 and len(D) == 50 and min(D) == K, "C50")
    check(C & P == D | {(105, 96, 60)}, "prečne izjeme")
    for mode, (core, u, v, g) in COSTS.items():
        check(len(core) == 7 and all(type(a) is int for a in core), "momenti")
        check(all(type(a) is int and a >= 0 for a in [*u, *v, g]), "predznaki")
        check(len(u) == 3 and len(v) == (1 if mode == "ND" else 3), "sloja")
        if mode.startswith("DD"):
            check(core[:2] == core[2:4] and u == v and g > 0, "obe vrstici")
            check(mode != "DD12" or not u[1], "brez DVA_PARA")
        else:
            check(g == 0, "lokalna izključitev")
    print("Vsi profili", len(all_triples(N, 112)), "pri S=0", len(P), "C50", len(D))
    return C - D


@lru_cache(None)
def layer(mode, i, q):
    core, u, v, _ = COSTS[mode]
    V, H = rowinfo(q)[0]
    price = core[2 * i] * V + core[2 * i + 1] * H
    if i == 2:
        return price
    a, b, c = desc(q)
    w = u if i == 0 else v
    if mode[i] == "N":
        if not contained(q):
            return None
        price += w[0] * (364 * (c <= 22) - 56)
        price += w[1] * (364 * max(0, 22 - c) - 11 * (112 - 99) + 9)
        price += w[2] * (364 * (c if c <= 22 else a) - 121 * 99)
    else:
        if b > 41:
            return None
        price += w[0] * (1 - 364 * (a >= 42))
        if mode.startswith("DD"):
            price += w[1] * (1 - 364 * (q.count(41) == 2))
            price += w[2] * (int(mode[2:]) - 364 * q.count(41))
    return price


def views(rows):
    yield rows
    for q, r in transverse(rows):
        if r == K:
            yield tuple(sorted(q, key=sum, reverse=True))


def gram(rows):
    c = K[2]
    w = c * (N - c)
    for q, r in transverse(rows):
        if r == K:
            small = next(cell for cell in q if sum(cell) == c)
            w += 364 * (N * small[2] - c * c)
    return w


def main():
    exceptions = inputs()
    count = Counter()
    best = {}

    def accept(mode, k, value):
        check(value < 0, (rows, mode, k, value))
        key = mode, k
        count[key] += 1
        best[key] = max(best.get(key, value), value)

    total = 0
    for rows in grids(K, rule=rule, exceptions=exceptions):
        x, y, z = rows
        if (x[1] - x[2] + y[1] - y[2] + z[1] - z[2]) % 3:
            continue
        total += 1
        m = mixed(K, rows)
        for mode in ("NN", "ND"):
            a = layer(mode, 0, x)
            b = layer(mode, 1, y)
            if a is not None and b is not None:
                accept(mode, 1, a + b + layer(mode, 2, z) + COSTS[mode][0][6] * m)
        if desc(x)[1] > 41 or desc(y)[1] > 41:
            continue
        several = any(r == K for _, r in transverse(rows))
        if several:
            block = list(views(rows))
            if any(desc(q)[1] > 41 for B in block[1:] for q in B[:2]):
                continue
            prices = [(B, mixed(K, B), gram(B)) for B in block]
        else:
            prices = [(rows, m, K[2] * (N - K[2]))]
        for mode in ("DD12", "DD14"):
            core, _, _, g = COSTS[mode]
            value = 0
            for (p, q, r), mixed_cost, W in prices:
                value += (
                    layer(mode, 0, p)
                    + layer(mode, 1, q)
                    + layer(mode, 2, r)
                    + core[6] * mixed_cost
                    + g * W
                )
            accept(mode, len(prices), value)
    print("K", K, "mreže", total)
    check(total == 1164938 and {m for m, k in count} == set(COSTS), "pokritje")
    for mode in COSTS:
        for m, k in sorted(count):
            if m == mode:
                print(m, k, count[m, k], best[m, k])
        print(
            mode,
            "skupaj",
            sum(v for (m, k), v in count.items() if m == mode),
            "maksimum",
            max(v for (m, k), v in best.items() if m == mode),
        )
    for n in (13, 15):
        d, r = divmod(n * 41, 99)
        lower = 99 * d * (d - 1) // 2 + r * d
        check(lower > 15 * n * (n - 1) // 2, "povprečni presek")
        print(
            n, "hiperravnin, vsota presekov vsaj", lower, "proti", 15 * n * (n - 1) // 2
        )
    print("OK")


if __name__ == "__main__":
    main()
