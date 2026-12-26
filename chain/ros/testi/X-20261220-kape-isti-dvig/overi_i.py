"""Neodvisna celoštevilska preverba cen za prvo kritično I pri 263 točkah."""

from collections import Counter
from itertools import product, permutations
from functools import lru_cache


def check(ok, why):
    if not ok:
        raise ValueError(why)


def desc(q):
    return tuple(sorted(q, reverse=True))


def vh(p):
    a, b, c = p
    n = a + b + c
    return a * a + b * b + c * c - a * b - b * c - a * c, (3 * a - n) * (3 * b - n) * (
        3 * c - n
    )


def all_triples(n, limit):
    return [
        (a, b, n - a - b)
        for a, b in product(range(limit + 1), repeat=2)
        if 0 <= n - a - b <= b <= a
    ]


def critical(N):
    P = all_triples(N, 112)
    v, h = vh(min(P))
    V = N * (2187 - N) // 2 - 1093 * v
    T = N * (2187 - N * N) - 1093 * h
    check(V > 0, "drugi moment")
    return {p for p in P if vh(p)[0] > v and (vh(p)[1] - h) * V <= (vh(p)[0] - v) * T}


def valid(q):
    a, b, c = desc(q)
    n = a + b + c
    if n <= 102:
        return True
    if n > 112:
        return False
    return (
        c <= 22
        or (a <= 40 and b <= 36)
        or (n == 103 and (c <= 23 or (a <= 41 and b <= 37)))
    )


def grids(t, rule=valid, exceptions=()):
    # Prečne smeri so tri družine (i,i+r,i-r), r v F_3.
    C = critical(sum(t))
    check(t in C, "kritični profil")
    bad = {(a, b) for q in C if q > t and q not in exceptions for a, b, _ in permutations(q)}
    X = all_triples(t[0], 45)
    Y = [
        p
        for y in all_triples(t[1], 45)
        for p in ([y, y[::-1]] if y[0] > y[1] > y[2] else [y])
    ]
    Z = [
        (a, b, t[2] - a - b)
        for a, b in product(range(46), repeat=2)
        if 0 <= t[2] - a - b <= 45
    ]
    bits = [
        [sum(1 << j for j, z in enumerate(Z) if z[i] == a) for a in range(46)]
        for i in range(3)
    ]

    def allow(x, y):
        return tuple(sum(row[z] for z in range(46) if rule((x, y, z))) for row in bits)

    mask = [[allow(x, y) for y in range(46)] for x in range(46)]
    for x in X:
        a, b, c = x
        for y in Y:
            d, e, f = y
            sel = (
                mask[a][d][0]
                & mask[b][f][0]
                & mask[c][e][0]
                & mask[a][f][1]
                & mask[b][e][1]
                & mask[c][d][1]
                & mask[a][e][2]
                & mask[b][d][2]
                & mask[c][f][2]
            )
            while sel:
                bit = sel & -sel
                sel -= bit
                z = Z[bit.bit_length() - 1]
                g, h, k = z
                if (
                    (a + d + g, b + e + h) not in bad
                    and (a + e + k, b + f + g) not in bad
                    and (a + f + h, b + d + k) not in bad
                ):
                    yield x, y, z


def quadratics():
    # Rekurzija po koordinatah za vse diagonalne kvadratne forme, brez ničelne.
    profiles = set()
    for c in product(range(3), repeat=6):
        if not any(c):
            continue
        counts = [1, 0, 0]
        for a in c:
            counts = [counts[j] + 2 * counts[j - a] for j in range(3)]
        profiles.add(((counts[0] - 1) // 2, counts[1] // 2, counts[2] // 2))
    check(max(p[0] for p in profiles) == 202, "ničle form")
    return profiles


@lru_cache(None)
def rowinfo(x):
    a, b, c = desc(x)
    n = a + b + c
    v, h = vh(x)
    out = {}
    if b <= 41:
        out["D"] = (1 - 364 * (a >= 42),)
    if n - 91 <= c <= 23 or (a <= 41 and b <= 37 and c >= n - 77):
        out["B"] = (364 * (c <= 23) - 56, 364 * max(0, 23 - c) - 11 * (113 - n))
    return (364 * v - n * (729 - n) // 2, 364 * h - n * (729 - n * n)), out


def cross(y, z):
    a, b, c = y
    d, e, f = z
    return a * d + b * f + c * e, a * f + b * e + c * d, a * e + b * d + c * f


def prices(x, y, z, t):
    # Uporaba za profile z ostanki 1,0,1. Najprej Y, nato Z in X.
    a, b, c = t
    u, v, w = (q[1] - q[2] for q in (x, y, z))
    yz = cross(y, z)
    core = (
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, yz)) - 121 * a * b * c,
    )
    res = list(core)
    for row, n, pairs, bc, center in [
        (y, b, cross(z, x), c * a, -u - w),
        (z, c, cross(x, y), a * b, w),
        (x, a, yz, b * c, u),
    ]:
        for i in range(3):
            k = (center + i * v) % 3
            r = row[k]
            H = 364 * r - 121 * n
            R = 546 * r * (r - 1) - 60 * n * (n - 1) - (n - 1) * H
            J = 364 * pairs[k] - 121 * bc
            res.extend((H, R, J))
    return tuple(res)


I = (100, 99, 64)
CERT = {
    "DB": [
        -18532,
        -292,
        -25317,
        -319,
        -22532,
        -328,
        -5511,
        0,
        229,
        0,
        0,
        0,
        243,
        0,
        265,
        717,
        0,
        7,
        0,
        338,
        0,
        0,
        0,
        0,
        76,
        19565,
        0,
        0,
        3079,
        0,
        0,
        802,
        0,
        0,
        1000000,
        715658,
        136359,
    ],
    "BB": [
        -3811156,
        -53261,
        -3706633,
        -51698,
        -3811855,
        -56289,
        -931231,
        0,
        0,
        0,
        0,
        41408,
        0,
        0,
        78551,
        89529,
        0,
        21479,
        0,
        0,
        0,
        0,
        0,
        0,
        44325,
        0,
        0,
        0,
        0,
        0,
        0,
        10233,
        0,
        14693,
        100000000,
        0,
        67445873,
        0,
    ],
    "BD": [
        -28288,
        -370,
        -27629,
        -371,
        -31269,
        -435,
        -7488,
        0,
        304,
        195,
        0,
        17,
        131,
        0,
        1585,
        817,
        0,
        0,
        467,
        0,
        0,
        0,
        0,
        0,
        41,
        0,
        0,
        0,
        0,
        0,
        0,
        1671,
        0,
        0,
        625318,
        0,
        1000000,
    ],
    "DD": [
        [
            -6247,
            -128,
            -3547,
            -59,
            -3329,
            -48,
            -999,
            0,
            0,
            12,
            49,
            0,
            0,
            221,
            0,
            233,
            0,
            0,
            2,
            0,
            0,
            0,
            621,
            0,
            0,
            0,
            0,
            161,
            603,
            0,
            4,
            0,
            0,
            48,
            1000000,
            111694,
        ],
        [
            -3868760,
            -61652,
            -3174876,
            -49568,
            -3483121,
            -52592,
            -843040,
            0,
            0,
            6097,
            0,
            0,
            43172,
            0,
            0,
            108935,
            653908,
            0,
            0,
            0,
            0,
            0,
            197489,
            0,
            0,
            551961,
            0,
            0,
            0,
            0,
            0,
            559389,
            0,
            0,
            100000000,
            47790033,
            13035652,
        ],
    ],
}


def main():
    quadratics()
    check(min(critical(263)) == I, "prva I")
    sparse = {}
    for m in ("BB", "BD", "DB", "DD"):
        for j, W in enumerate(CERT[m] if m == "DD" else [CERT[m]]):
            check(
                len(W) == 36 + m.count("B") + j
                and min(W[7:]) >= 0
                and all(type(a) == int for a in W),
                "uteži",
            )
            sparse[m, j] = [(i, c) for i, c in enumerate(W) if c]
    cnt = Counter()
    peaks = {}
    n = 0
    for x, y, z in grids(I):
        n += 1
        core = prices(x, y, z, I)
        zero = (100 - x[(x[1] - x[2]) % 3]) % 3 == 0
        for i, X in rowinfo(x)[1].items():
            for j, Y in rowinfo(y)[1].items():
                m = i + j
                vec = core + X + Y + (202 - 364 * zero,)
                for k in (
                    (0, 1) if m == "DD" and zero else ((1,) if m == "DD" else (0,))
                ):
                    name = m, k
                    score = sum(vec[h] * c for h, c in sparse[name])
                    if score >= 0:
                        raise ValueError((name, x, y, z, score))
                    cnt[name] += 1
                    if name not in peaks or score > peaks[name]:
                        peaks[name] = score
    check(set(cnt) == set(sparse), "prazna veja")
    print("I, mreže pred delitvijo", n)
    for s in sorted(cnt):
        print(*s, cnt[s], peaks[s])
    print("OK")


if __name__ == "__main__":
    main()
