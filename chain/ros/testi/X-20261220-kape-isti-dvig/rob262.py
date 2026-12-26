"""Spodnji rob pri N=262, s prečno smerjo (108,96,58), tudi mešani I."""

from collections import Counter
from itertools import product
from overi_i import grids, critical, check, rowinfo, cross, desc
from overi_h import fibers
from prva_e import validate, three, qforms
from visoki import contained
from popolni import verify

K = (99, 99, 64)
J = (100, 98, 64)
I = (100, 99, 63)
H = (100, 100, 62)
WEIGHTS = {
    K: {
        "DD": [
            [0, -48791],
            [1, -717],
            [2, -48791],
            [3, -717],
            [4, -49007],
            [5, -742],
            [6, -12294],
            [12, 5212],
            [17, 3870],
            [22, 5212],
            [27, 37838],
            [28, 1105],
            [32, 3296],
            [37, 3870],
            [42, 3296],
            [47, 2309],
            [54, 35],
            [57, 1631],
            [61, 35],
            [62, 1631],
            [67, 61],
            [75, 996],
            [76, 323],
            [78, 323],
            [87, 1000000],
            [88, 1000000],
        ],
        "ND": [
            [0, -23177],
            [1, -303],
            [2, -22116],
            [3, -318],
            [4, -22955],
            [5, -330],
            [6, -5915],
            [22, 2254],
            [24, 192],
            [27, 30917],
            [28, 630],
            [29, 272],
            [33, 435],
            [34, 132],
            [37, 54],
            [44, 15],
            [47, 3792],
            [61, 64],
            [62, 169],
            [64, 286],
            [66, 16091],
            [75, 140],
            [79, 158],
            [87, 716244],
            [89, 1000000],
        ],
        "NN": [
            [0, -22272],
            [1, -300],
            [2, -22617],
            [3, -308],
            [4, -21443],
            [5, -327],
            [6, -5360],
            [9, 315],
            [10, 56],
            [27, 622],
            [34, 334],
            [37, 4546],
            [44, 64],
            [55, 96],
            [60, 189],
            [62, 49],
            [64, 534],
            [67, 192],
            [69, 388],
            [75, 489],
            [76, 272],
            [87, 953177],
            [89, 1000000],
        ],
    },
    J: {
        "DA": [
            [0, -70054],
            [1, -1028],
            [2, -62730],
            [3, -904],
            [4, -63119],
            [5, -911],
            [6, -16774],
            [8, 18623],
            [13, 4408],
            [18, 2980],
            [25, 27566],
            [26, 1123],
            [27, 2053],
            [30, 29117],
            [31, 245],
            [32, 487],
            [35, 4677],
            [37, 147],
            [42, 6576],
            [47, 1631],
            [52, 5710],
            [57, 8],
            [85, 1000000],
        ],
        "NA": [
            [0, -318357],
            [1, -4575],
            [2, -364104],
            [3, -5218],
            [4, -342987],
            [5, -5015],
            [6, -88135],
            [8, 671],
            [13, 40869],
            [18, 50629],
            [25, 219571],
            [26, 6653],
            [27, 11439],
            [30, 42432],
            [31, 1591],
            [35, 51996],
            [36, 5061],
            [45, 1684],
            [52, 36654],
            [57, 2221],
            [85, 1000000],
        ],
    },
    I: {
        "DN": [
            [0, -441712],
            [1, -5760],
            [2, -543908],
            [3, -3474],
            [4, -549544],
            [5, -6787],
            [6, -135937],
            [7, 188605],
            [12, 45433],
            [21, 708],
            [23, 5879],
            [31, 5198],
            [41, 53],
            [46, 147],
            [47, 22001],
            [53, 12233],
            [57, 2210],
            [60, 4652],
            [64, 14353],
            [74, 585],
            [79, 2954],
            [87, 100000000],
            [88, 40512266],
            [89, 10079911],
        ],
        "ND": [
            [0, -542511],
            [1, -4002],
            [2, -487978],
            [3, -6367],
            [4, -576590],
            [5, -7480],
            [6, -143463],
            [7, 47534],
            [9, 16296],
            [19, 874],
            [20, 479],
            [24, 10443],
            [30, 4413],
            [34, 5100],
            [35, 1028],
            [37, 39530],
            [53, 6122],
            [55, 637],
            [57, 4764],
            [62, 9050],
            [64, 4579],
            [71, 2637],
            [78, 1094],
            [87, 37331040],
            [88, 6313143],
            [89, 100000000],
        ],
    },
}


def points1(t, rows):
    # Prva vrstica je edina z velikostjo, ki ni deljiva s 3.
    a, b, c = t
    x, y, z = rows
    p = (a * (x[1] - x[2])) % 3
    u, v = (y[1] - y[2]) % 3, (z[1] - z[2]) % 3
    yz = cross(y, z)
    core = []
    for j in range(3):
        core.extend(three(x, a, b, c, (p + j * u) % 3, v, yz))
    for d in (u, v, u + v, u - v):
        d %= 3
        core.append(364 * (d == 0) - 121)
        for row in rows:
            core.extend(fibers(row, d))
    Q = a - x[p]
    core.extend((486 - 364 * (Q % 3), 486 - 364 * ((-Q) % 3)))
    for row, d in ((y, u), (z, v)):
        zero = 364 * (d == 0)
        for r in (row[0], -row[0]):
            core.append(4 * zero + 2 - 3 * zero * (r % 3))
    core.append(0)
    return core


def points3(t, rows):
    a, b, c = t
    x, y, z = rows
    p, u, v = [n * (r[1] - r[2]) % 3 for n, r in zip(t, rows)]
    d = (p + u + v) % 3
    core = [364 * (d == 0) - 121]
    for row, n, l, r, center, pairs in (
        (x, a, b, c, p, cross(y, z)),
        (y, b, c, a, u, cross(z, x)),
        (z, c, a, b, v, cross(x, y)),
    ):
        core.extend(three(row, n, l, r, center, d, pairs))
        core.extend(fibers(row, d))
    core.extend(qforms(a - x[p], b - y[u], c - z[v]))
    return core


def vec(t, rows):
    x, y, z = rows
    a, b, c = t
    core = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, cross(y, z))) - 121 * a * b * c,
    ]
    if t == K:
        core.extend(points1((c, a, b), (z, x, y)))
    elif t == I:
        core.extend(points1(t, rows))
    else:
        core.extend(points3(t, rows))
    return core


def classes(q):
    a, b, c = desc(q)
    n = a + b + c
    check(n in (99, 100), "velikost")
    out = {}
    if b <= 41:
        out["D"] = [1 - 364 * (a >= 42)]
    if contained(q):
        out["N"] = [364 * (c <= 22) - 56, 364 * max(0, 22 - c) - 11 * (112 - n) + 9]
    return out


def prove(t):
    weights = WEIGHTS[t]
    check(
        set(weights) == ({K: {"DD", "ND", "NN"}, J: {"DA", "NA"}, I: {"DN", "ND"}}[t]),
        "veje",
    )
    for mode, P in weights.items():
        size = (85 if t == J else 87) + mode.count("D") + 2 * mode.count("N")
        check(
            all(
                type(i) == type(w) == int and 0 <= i < size and (i < 7 or w >= 0)
                for i, w in P
            ),
            "uteži",
        )
    count = Counter()
    peaks = {}
    n = 0
    for rows in grids(
        t,
        rule=lambda q: sum(q) < (102 if t == I else 103)
        or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        n += 1
        X = classes(rows[0])
        Y = classes(rows[1]) if t != J else {"A": []}
        v = vec(t, rows)
        for a, L in X.items():
            for b, R in Y.items():
                m = a + b
                if m not in weights:
                    continue
                V = v + L + R
                score = sum(V[i] * w for i, w in weights[m])
                check(score < 0, (t, m, rows, score))
                count[m] += 1
                peaks[m] = max(peaks.get(m, score), score)
    check(set(count) == set(weights), "vse veje")
    print(t, "mreže", n, flush=True)
    for m in sorted(count):
        print(m, count[m], peaks[m], flush=True)


def main():
    validate()
    verify()
    check(sorted(critical(262))[:4] == [K, J, I, H], "vrstni red")
    for t in (K, J, I):
        prove(t)
    print("OK")


if __name__ == "__main__":
    main()
