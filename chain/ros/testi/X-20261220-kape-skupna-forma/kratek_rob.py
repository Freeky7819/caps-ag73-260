"""En pregled K, J, I in H za 262 točk. Vhodi in dokaz v KRATEK_ROB.md."""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kratek_h import BAN, H, R, rule, transverse
from overi_i import check, critical, cross, desc, grids, rowinfo
from visoki import contained

K = (99, 99, 64)
J = (100, 98, 64)
I = (100, 99, 63)
FORBIDDEN = {s for p in BAN for s in permutations(p)}
# Sedem momentov, X, Y, tri težišča, ena vsota kvadratov.
CERT = {
    K: {
        "NA": [
            [-23563, -341, -25886, -373, -27247, -391, -6652],
            [0, 0, 0],
            [],
            [0, 0, 0],
            0,
        ],
        "DD": [[-5381, -86, -5381, -86, -4134, -62, -1219], [0], [0], [0, 0, 0], 0],
    },
    J: {
        "AA": [
            [-602138, -8669, -565819, -8061, -527501, -7435, -145702],
            [],
            [],
            [119427, 0, 17659],
            0,
        ]
    },
    I: {
        "NN": [
            [-6336, -81, -6651, -72, -4656, -58, -1295],
            [814568, 29832, 39481],
            [786203, 103893, 31865],
            [0, 0, 0],
            0,
        ],
        "ND": [
            [-10534, -45, -7359, -81, -10986, -131, -2494],
            [2020803, 315509, 64015],
            [1715125],
            [0, 0, 0],
            0,
        ],
        "DN": [
            [-1789, -27, -1734, -13, -1583, -21, -405],
            [110698, 33271],
            [272878, 57792, 10584],
            [0, 0, 0],
            0,
        ],
        "DD": [
            [-8342, -162, -6480, -106, -4595, -70, -1482],
            [811886, 370042],
            [363977],
            [2217, 0, 0],
            211,
        ],
    },
    H: {
        "NN": [
            [-15682, -158, -12777, -156, -5799, -61, -2261],
            [2686496, 333472, 109414],
            [1564489, 111722, 72684],
            [0, 0, 0],
            0,
        ],
        "ND": [
            [-6700, -38, -2754, -38, -2835, -33, -871],
            [1396164, 272068, 40008],
            [481334, 175178],
            [0, 0, 0],
            0,
        ],
        "DD": [
            [-595961, -11939, -595961, -11939, -212860, -2543, -93492],
            [76556587, 16732163],
            [76556587, 16732163],
            [31568, 31568, 0],
            23501,
        ],
    },
}


def validate():
    C = critical(262) - {R}
    check(len(C) == 132 and len(BAN) == 156 and R in BAN, "vhodi")
    check(
        C - BAN == {K, J, I, H} | {(101, b, 161 - b) for b in range(98, 102)},
        "kritični seznam",
    )
    check(set(CERT) == {K, J, I, H}, "profil")
    for t, expected in [
        (K, {"NA", "DD"}),
        (J, {"AA"}),
        (I, {"NN", "ND", "DN", "DD"}),
        (H, {"NN", "ND", "DD"}),
    ]:
        check(set(CERT[t]) == expected, "pokritje")
        for mode, (core, u, v, p, g) in CERT[t].items():
            check(len(core) == 7 and len(p) == 3, "dolžine")
            check(all(type(z) is int for z in core), "momenti")
            check(all(type(z) is int and z >= 0 for z in [*u, *v, *p, g]), "predznaki")
            check(all(n % 3 or k == 0 for n, k in zip(t, p)), "težišča")
            check(bool(g) == (mode == "DD" and t in (I, H)), "snop")
            for n, m, w in zip(t, mode, [u, v]):
                check(len(w) == {"N": 3, "D": 1 + (n == 100), "A": 0}[m], "vrsta")
                check(m == "A" or n in (99, 100), "velikost")
    core, u, v, p, g = CERT[H]["DD"]
    check(core[:2] == core[2:4] and u == v and p[0] == p[1], "simetrija H")


@lru_cache(None)
def one(t, mode, i, q):
    core, u, v, p, _ = CERT[t][mode]
    n = t[i]
    V, T = rowinfo(q)[0]
    cost = core[2 * i] * V + core[2 * i + 1] * T
    if p[i]:
        j = n * (q[1] - q[2]) % 3
        cost += p[i] * (364 * q[j] - 121 * n)
    if i == 2 or mode[i] == "A":
        return cost
    a, b, c = desc(q)
    w = u if i == 0 else v
    if mode[i] == "N":
        if not contained(q):
            return None
        cost += w[0] * (364 * (c <= 22) - 56)
        cost += w[1] * (364 * max(0, 22 - c) - 11 * (112 - n) + 9)
        cost += w[2] * (364 * (c if c <= 22 else a) - 121 * n)
    else:
        if b > 41:
            return None
        cost += w[0] * (1 - 364 * (a >= 42))
        if n == 100:
            cost += w[1] * (3 - 364 * q.count(41))
    return cost


def mixed(t, rows):
    (a, b, c), (x, y, z) = t, rows
    u, v, w = cross(y, z)
    return 364 * (x[0] * u + x[1] * v + x[2] * w) - 121 * a * b * c


def gram(t, rows):
    c = t[2]
    w = c * (262 - c)
    for q, r in transverse(rows):
        if r == t:
            small = next(cell for cell in q if sum(cell) == c)
            w += 364 * (262 * small[2] - c * c)
    return w


def joint(t, rows):
    mode = "DD"
    core, _, _, _, g = CERT[t][mode]
    views = [rows]
    for q, r in transverse(rows):
        if r == t:
            views.append(tuple(sorted(q, key=sum, reverse=True)))
    total = 0
    for v in views:
        for i, q in enumerate(v):
            a = one(t, mode, i, q)
            if a is None:
                return None
            total += a
        total += core[6] * mixed(t, v) + g * gram(t, v)
    return len(views), total


def prove(t):
    count = Counter()
    best = {}

    def accept(key, value):
        check(value < 0, (t, key, rows, value))
        count[key] += 1
        if key not in best or value > best[key]:
            best[key] = value

    plain = [(m, r[0][6]) for m, r in CERT[t].items() if not r[-1]]
    total = 0
    for rows in grids(t, rule=rule, exceptions={R}):
        x, y, z = rows
        a, b, c = x
        d, e, f = y
        u, v, w = z
        cuts = (
            (a + d + u, b + e + v, c + f + w),
            (a + e + w, b + f + u, c + d + v),
            (a + f + v, b + d + w, c + e + u),
        )
        if any(q in FORBIDDEN for q in cuts):
            continue
        total += 1
        mixed_cost = mixed(t, rows)
        for mode, weight in plain:
            price_x = one(t, mode, 0, x)
            if price_x is None:
                continue
            price_y = one(t, mode, 1, y)
            if price_y is None:
                continue
            accept(
                (mode, 1), price_x + price_y + one(t, mode, 2, z) + weight * mixed_cost
            )
        if t in (I, H):
            if one(t, "DD", 0, x) is None or one(t, "DD", 1, y) is None:
                continue
            if any(desc(q) == t for q in cuts):
                price = joint(t, rows)
                if price is not None:
                    k, value = price
                    check(k > 1, "drugi pogled")
                    accept(("DD", k), value)
            else:
                core, _, _, _, g = CERT[t]["DD"]
                value = sum(one(t, "DD", i, q) for i, q in enumerate(rows))
                accept(
                    ("DD", 1), value + core[6] * mixed_cost + g * t[2] * (262 - t[2])
                )
    check({m for m, k in count} == set(CERT[t]), "prazna veja")
    print(t, "mreže", total)
    for m in CERT[t]:
        for mode, k in sorted(count):
            if m == mode:
                print(m, k, count[m, k], best[m, k])
    print(
        "Skupaj po vejah",
        sum(count.values()),
        "maksimum",
        max(best.values()),
        flush=True,
    )
    return total


def main():
    validate()
    print("Vse mreže", sum(prove(t) for t in (K, J, I, H)))
    print("OK")


if __name__ == "__main__":
    main()
