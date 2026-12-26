"""Izključitev prve H pri 263 točkah. I je prečno dovoljena."""

from collections import Counter
from functools import lru_cache

from overi_i import grids, critical, check, cross, vh, rowinfo, desc
from popolni import verify

H = (100, 100, 63)
CERT = {
    "BD": [
        -10151,
        -86,
        -7629,
        -108,
        -8828,
        -119,
        -2288,
        0,
        2917,
        0,
        0,
        0,
        0,
        0,
        11918,
        0,
        0,
        0,
        0,
        100,
        0,
        0,
        92,
        0,
        0,
        0,
        3406,
        0,
        0,
        4159,
        0,
        0,
        0,
        0,
        0,
        6,
        0,
        209,
        0,
        104,
        0,
        741664,
        125537,
        1000000,
    ],
    "BB": [
        -2514830,
        -34359,
        -2514830,
        -34359,
        -2366523,
        -34235,
        -588071,
        0,
        0,
        0,
        29113,
        48243,
        0,
        0,
        3653614,
        0,
        0,
        743628,
        0,
        0,
        0,
        0,
        0,
        0,
        20253,
        0,
        743628,
        0,
        0,
        0,
        0,
        0,
        0,
        20253,
        0,
        5946,
        0,
        15755,
        0,
        15755,
        0,
        100000000,
        0,
        100000000,
        0,
    ],
    "D0": [
        -2160070,
        -26942,
        -2092100,
        -26926,
        -1074157,
        -18977,
        -348404,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1091199,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        423214,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        422036,
        0,
        0,
        0,
        251439,
        579461,
        0,
        512411,
        0,
        100000000,
        99900669,
        38983,
    ],
    "D1": [
        -1244684,
        -22098,
        -1244684,
        -22098,
        -1083461,
        -16235,
        -266084,
        -972431,
        22404,
        0,
        0,
        86495,
        0,
        0,
        1217657,
        0,
        0,
        342132,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        7200,
        342132,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        7200,
        14253,
        0,
        1330,
        0,
        1330,
        0,
        100000000,
        100000000,
        18142,
    ],
}


@lru_cache(None)
def classification(x):
    a, b, c = desc(x)
    out = {}
    if b <= 41:
        out["D"] = (1 - 364 * (a >= 42),)
    if 10 <= c <= 22 or (a <= 40 and b <= 36 and c >= 24):
        out["B"] = (364 * (c <= 22) - 56, 364 * max(0, 22 - c) - 123)
    return out


@lru_cache(None)
def observables(row, center, basis):
    n = sum(row)
    data = []
    for j in range(3):
        q = (center + j * basis) % 3
        r = row[q]
        h = 364 * r - 121 * n
        value = 546 * r * (r - 1) - 60 * n * (n - 1) - (n - 1) * h
        data.append((q, h, value))
    return data


@lru_cache(None)
def fibers(row, d):
    J = 364 * (d == 0)
    n = sum(row)
    u = J * vh(row)[0] - n * (243 - n) // 2 - n * (J - 121)
    return u, (364 - J) * (n // 2) - u


def prices(x, y, z):
    a, b, d = ((q[1] - q[2]) % 3 for q in (x, y, z))
    yz = cross(y, z)
    core = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, yz)) - 121 * 100 * 100 * 63,
        364 * (d == 0) - 121,
    ]
    for row, pairs, bc, center in [
        (z, cross(x, y), 10000, -a - b),
        (x, yz, 6300, a),
        (y, cross(z, x), 6300, b),
    ]:
        for i, h, value in observables(row, center, d):
            core.extend((h, value, 364 * pairs[i] - 121 * bc))
    for row in (z, x, y):
        core.extend(fibers(row, d))
    return tuple(core)


def variance(x, y, z):
    score = 63 * 200
    for r in range(3):
        p = [x[i] + y[(i + r) % 3] + z[(i - r) % 3] for i in range(3)]
        if desc(p) == H:
            common = z[(p.index(63) - r) % 3]
            score += 364 * (263 * common - 63 * 63)
    return score


def main():
    verify()
    check(H in critical(263), "smer H")
    check(set(CERT) == {"BD", "BB", "D0", "D1"}, "veje")
    sparse = {}
    for m, w in CERT.items():
        check(
            len(w) == 44 + (m == "BB") and all(type(a) == int for a in w), "dimenzija"
        )
        check(min(w[8:]) >= 0 and (m == "D1" or w[7] >= 0), "predznaki")
        if m.startswith("D"):
            check(w[-1] > 0, "varianca")
        sparse[m] = [(i, c) for i, c in enumerate(w) if c]
    cnt = Counter()
    peaks = {}
    n = 0
    for x, y, z in grids(H):
        n += 1
        core = prices(x, y, z)
        X = classification(x)
        Y = classification(y)
        for i in X:
            for j in Y:
                if i + j == "DB":
                    continue
                m = i + j
                vec = core + X[i] + Y[j]
                if m == "DD":
                    vec += (variance(x, y, z),)
                    opts = ("D0", "D1") if (z[1] - z[2]) % 3 == 0 else ("D1",)
                else:
                    opts = (m,)
                for k in opts:
                    score = sum(vec[h] * c for h, c in sparse[k])
                    if score >= 0:
                        raise ValueError((k, x, y, z, score))
                    cnt[k] += 1
                    if k not in peaks or score > peaks[k]:
                        peaks[k] = score
    check(set(cnt) == set(CERT), "prazna veja")
    print("H, mreže pred delitvijo", n)
    for s in sorted(cnt):
        print(s, cnt[s], peaks[s])
    print("OK")


if __name__ == "__main__":
    main()
