"""Skupna cena E,F,G. Vsak šop ovrednotimo z vseh strani, ki mu pripadajo."""

from collections import Counter
from itertools import product
from functools import lru_cache

from overi_i import (
    all_triples,
    check,
    critical,
    cross,
    desc,
    grids,
    rowinfo,
    quadratics,
)
from overi_h import observables, fibers
from f_blizu import rule101
from visoki import contained
from popolni import verify as complete

E, F, G = TYPES = ((101, 101, 61), (101, 100, 62), (101, 99, 63))
LIMIT = 102
CERT = [
    [
        [
            [
                [0, -578214],
                [1, -15201],
                [2, -453502],
                [3, -6721],
                [4, -80989],
                [5, -1201],
                [6, -62351],
                [25, 274727],
                [27, 2229],
                [30, 12580],
                [32, 8272],
                [35, 5046],
                [47, 245197],
                [57, 733],
                [60, 79883],
                [67, 1338038],
                [86, 72955361],
            ],
            [
                [0, -938533],
                [1, -19976],
                [2, -655508],
                [3, -12227],
                [4, -226825],
                [5, -3431],
                [6, -112780],
                [7, 201487],
                [8, 345993],
                [10, 13920],
                [13, 1351],
                [18, 53890],
                [30, 641394],
                [37, 249],
                [40, 5227],
                [42, 170019],
                [43, 5869],
                [67, 993895],
                [70, 8216],
                [85, 100000000],
                [86, 67742620],
            ],
            [
                [0, -934203],
                [1, -19290],
                [2, -827545],
                [3, -14692],
                [4, -439688],
                [5, -6599],
                [6, -148839],
                [7, 138554],
                [12, 23661],
                [17, 9560],
                [19, 1078],
                [22, 181254],
                [29, 4781],
                [32, 5835],
                [41, 1952],
                [42, 39371],
                [47, 828536],
                [49, 1659],
                [53, 8944],
                [56, 2403],
                [59, 89581],
                [64, 1720],
                [69, 2082],
                [71, 2971],
                [80, 166469],
                [87, 79696402],
                [88, 48983065],
            ],
        ],
        [[5657678], [0], [0]],
        [
            [[1, 0, 1, 0, 0], 4137],
            [[1, 0, 1, 0, 1], 21846],
            [[1, 0, 1, -1, 0], 187],
            [[2, -1, 1, 0, 0], 1030],
        ],
    ],
    [
        [
            [
                [0, -627310],
                [1, -16492],
                [2, -627310],
                [3, -10844],
                [4, -101653],
                [5, -1467],
                [6, -72461],
                [25, 351930],
                [32, 15466],
                [35, 11955],
                [44, 3846],
                [45, 76],
                [47, 727702],
                [52, 49101],
                [59, 133024],
                [67, 1600339],
                [86, 100000000],
            ],
            [
                [0, -843526],
                [1, -18376],
                [2, -617614],
                [3, -11508],
                [4, -184024],
                [5, -2838],
                [6, -95003],
                [13, 39825],
                [18, 51609],
                [23, 2423],
                [25, 106269],
                [30, 1686786],
                [40, 14516],
                [42, 93997],
                [50, 6820],
                [57, 420],
                [67, 1079344],
                [72, 56061],
                [75, 105200],
                [85, 97300946],
                [86, 63916352],
            ],
            [
                [0, -1013526],
                [1, -21117],
                [2, -838604],
                [3, -14427],
                [4, -311305],
                [5, -4656],
                [6, -143069],
                [7, 128209],
                [9, 156],
                [12, 24837],
                [19, 1069],
                [22, 193331],
                [29, 3191],
                [31, 553],
                [34, 1541],
                [38, 7617],
                [39, 4705],
                [42, 55564],
                [47, 905842],
                [53, 3933],
                [57, 6926],
                [62, 5117],
                [65, 1301],
                [66, 172403],
                [70, 102],
                [76, 3236],
                [84, 161496],
                [87, 91643540],
                [88, 22302074],
            ],
        ],
        [[0], [14557979], [2804469]],
        [
            [[1, 0, 1, 0, 0], 4206],
            [[1, 0, 1, 0, 1], 18153],
            [[1, 0, 1, -1, 0], 1027],
            [[2, -1, 1, 0, 0], 745],
        ],
    ],
]


def excluded(p):
    a, b, c = p
    return a >= 104 and (b >= 95 or (a >= 107 and b >= 92))


def ok(t, rows):
    return rule101(rows[0]) and (rule101(rows[1]) if t == E else desc(rows[1])[1] <= 41)


def slopes(rows):
    x, y, z = rows
    for j in range(3):
        triple = [(x[i], y[(i + j) % 3], z[(i - j) % 3]) for i in range(3)]
        order = tuple(sorted(range(3), key=lambda i: sum(triple[i]), reverse=True))
        other = tuple(triple[i] for i in order)
        yield tuple(map(sum, other)), other, order, j


def point(row, pairs, n, b, c, i, h, value):
    J = 364 * pairs[i] - 121 * b * c
    return h, value, J, (n // 2) * (243 - h) - value, min(b, c) * (243 - h) - J


@lru_cache(32768)
def three(row, n, b, c, p, d, pairs):
    return tuple(
        v
        for i, h, value in observables(row, p, d)
        for v in point(row, pairs, n, b, c, i, h, value)
    )


@lru_cache(None)
def qforms(x, y, z):
    return tuple(
        486 - 364 * ((i * x + j * y + k * z) % 3)
        for i, j, k in product(range(3), repeat=3)
        if i + j + k
    )


def vector(t, rows):
    x, y, z = rows
    a, b, c = t
    yz = cross(y, z)
    core = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, yz)) - 121 * a * b * c,
    ]
    p = (x[2] - x[1]) % 3
    if t == G:
        u, v = (y[1] - y[2]) % 3, (z[1] - z[2]) % 3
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
            J = 364 * (d == 0)
            for r in (row[0], -row[0]):
                core.append(4 * J + 2 - 3 * J * (r % 3))
        core.append(0)
    else:
        u, v = (b * (y[1] - y[2])) % 3, (c * (z[1] - z[2])) % 3
        d = (p + u + v) % 3
        core.append(364 * (d == 0) - 121)
        for row, n, l, r, center, pairs in (
            (x, a, b, c, p, yz),
            (y, b, c, a, u, cross(z, x)),
            (z, c, a, b, v, cross(x, y)),
        ):
            core.extend(three(row, n, l, r, center, d, pairs))
            core.extend(fibers(row, d))
        core.extend(qforms(a - x[p], b - y[u], c - z[v]))
    core.extend(
        (1 - 364 * (max(x) >= 41), 1 - 364 * (max(y) >= (41 if b == 101 else 42)))
    )
    return core


labels = {E: ((2, 0),), F: ((1, 1), (2, 2)), G: ((1, 3), (2, 4))}


def gram(data):
    check(
        all(
            len(q) == 5 and type(w) == int and w > 0 and all(type(k) == int for k in q)
            for q, w in data
        ),
        "vsota kvadratov",
    )
    return [[sum(q[i] * q[j] * w for q, w in data) for j in range(5)] for i in range(5)]


def diagonal(t, M):
    return sum(
        M[k][l] * t[i] * (263 * (i == j) - t[j])
        for i, k in labels[t]
        for j, l in labels[t]
    )


def intersections(t, rows, M):
    v = 0
    for u, _, order, r in slopes(rows):
        if u not in TYPES:
            continue
        for i, k in labels[t]:
            for j, l in labels[u]:
                cell = rows[i][(order[j] + i * r) % 3]
                v += M[k][l] * (263 * cell - t[i] * u[j])
    return 364 * v


def validate():
    check(max(i + 2 * j for _, i, j in quadratics()) == 486, "forma 6")

    # Še omejitev forme na jedro neničelne linearne funkcije.
    def mass(c):
        cnt = [1, 0, 0]
        for x in c:
            cnt = [cnt[i] + 2 * cnt[i - x] for i in range(3)]
        return cnt[1] // 2 + cnt[2]

    check(max(mass(c) for c in product(range(3), repeat=5)) == 162, "forma 5")
    check(len(CERT) == 2, "razcep")
    for P, R, S in CERT:
        check(len(P) == len(R) == 3, "pokritje")
        for t, p, r in zip(TYPES, P, R):
            check(
                all(
                    type(i) == type(w) == int
                    and 0 <= i < (89 if t == G else 87)
                    and (i < 7 or w >= 0)
                    for i, w in p
                ),
                "uteži",
            )
            check(len(r) == 1 and type(r[0]) == int and r[0] >= 0, "števec")
    return [gram(s) for p, r, s in CERT]


def evaluate(t, rows, views, matrices):
    count = tuple(sum(u == a for u, _ in views) for a in TYPES)
    scores = [0, 0]
    for u, w in views:
        h = TYPES.index(u)
        v = vector(u, w)
        if u == E:
            rev = vector(u, (w[1], w[0], w[2]))
            v = [a + b for a, b in zip(v, rev)]
        N = sum(d * (364 * m - 363 * (u == b)) for d, m, b in zip(COMB, count, TYPES))
        for i, (P, R, _) in enumerate(CERT):
            value = sum(v[k] * a for k, a in P[h])
            value += diag[u, i]
            if len(views) > 1:
                value += intersections(u, w, matrices[i])
            value += R[h][0] * (LOW + i - N) * (1 - 2 * i)
            scores[i] += value
    check(max(scores) < 0, (views, scores))
    return scores


COMB = [1, 0, 0]
LOW = 69
diag = {}


def main():
    complete()
    matrices = validate()
    for i, M in enumerate(matrices):
        for t in TYPES:
            diag[t, i] = diagonal(t, M)
    bad = {q for q in all_triples(263, 112) if excluded(q) and q not in critical(263)}
    print(
        "Predhodno izključeni nekritični",
        len(bad),
        sorted(q[:2] for q in bad),
        flush=True,
    )
    for t in TYPES:
        n = 0
        count = Counter()
        peaks = [None, None]
        for rows in grids(
            t, rule=lambda q: sum(q) < LIMIT or (sum(q) <= 112 and contained(q))
        ):
            if t == E and rows[0] < desc(rows[1]):
                continue
            if not ok(t, rows):
                continue
            n += 1
            views = [(t, rows)]
            for u, other, order, j in slopes(rows):
                if u in bad:
                    break
                if u in TYPES:
                    if not ok(u, other):
                        break
                    views.append((u, other))
            else:
                s = evaluate(t, rows, views, matrices)
                count[len(views)] += 1
                for i, k in enumerate(s):
                    if peaks[i] is None or k > peaks[i]:
                        peaks[i] = k
        check(count, "prazno")
        print(t, n, sum(count.values()), sorted(count.items()), peaks, flush=True)
    print("OK")


if __name__ == "__main__":
    main()
