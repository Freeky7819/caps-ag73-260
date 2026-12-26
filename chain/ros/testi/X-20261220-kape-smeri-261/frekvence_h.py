"""Število smeri H pri 261 točkah. Vhodi in dokaz v FREKVENCE_H.md."""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bliznji_h import (
    EXCEPT, H, SKIP, banned, check, desc, F, grids, L, ker,
    mixed, rowinfo, rule, secants, validate,
)
from nenicelni import histograms
from prvi_i261 import norm
from izotropne import prepare, energy, lower4

CUTS = set(permutations(H))
# c, cena ničle, cena enice, energije treh slojev, spodnja meja vsote
LO = [
    ([0, 0, 1], 6778878286, -6778878286, [0, 0, 0], -827023150892),
    ([0, 1, 0], -22999753173, 19606346967, [0, 0, 377045134], -689992595180),
    ([1, 0, 0], -45482332736, 34793984543, [454823327, 0, 0], -2251375481754),
    ([1, 0, 2], 1154805710, 577402855, [0, 0, 0], 139731490910),
    ([1, 1, 1], -1828010555, -841208397, [0, 0, 16177085], -335803920546),
    ([1, 1, 2], 1278032451, -1278032451, [0, 0, 0], -155919959022),
]
HI = [
    ([0, 1, 0], -5842412064, 5350107140, [57227206, 0, 1962155], -286865416626),
    ([1, 0, 0], -6074128533, -2897344603, [0, 31767839, 0], -1211884249462),
    ([1, 1, 0], -1413016194, 1587462637, [0, 0, 23164200], -42390485877),
    ([1, 1, 2], -70891196, -35445598, [0, 181772, 283088], -14320031032),
]


def verify_forms():
    prepare()
    check(lower4(61) == 1582, "devet vlaken za 61")
    types = [(r, t) for r in range(7) for t in range(1 + int(r > 0))]
    hist = list(histograms())
    check(len(hist) == len(types) == 13, "tipi")
    for group in (LO, HI):
        for c, a, b, w, m in group:
            check(len(w) == len(c) == 3 and min(w) >= 0, "uteži")
            vals = []
            for (r, t), (z, o, _) in zip(types, hist):
                use = r <= 2 or group is LO
                e = [energy(r, t, n, z) if use else 0 for n in H]
                vals.append(a * z + b * o + sum(u * v for u, v in zip(w, e)))
            check(min(vals) == m, ("minimum", c, vals))
            print("LO" if group is LO else "HI", c, "minimum", m)


def other(A):
    x, y, z = A
    for j in range(3):
        q = tuple((x[i], y[(i + j) % 3], z[(i - j) % 3]) for i in range(3))
        if tuple(map(sum, q)) in CUTS:
            yield tuple(sorted(q, key=sum, reverse=True))


def permitted(A):
    x, y, _ = A
    return desc(x)[1] <= 41 and desc(y)[1] <= 41


@lru_cache(None)
def label(x):
    return (x[1] - x[2]) % 3


@lru_cache(None)
def nonzero(y, t):
    q = label(y)
    return (
        4476381 * (39 * (364 - L(t)) - ker(y, t))
        + 308716 * sum(F(y, q + j * t) for j in range(3))
        + 695073852 * (1 - 364 * (41 in y))
    )


@lru_cache(None)
def weights(a, b, c, low):
    price = 0
    x = y = z = 0
    for (i, j, k), s, t, (u, v, w), m in LO if low else HI:
        val = (i * a + j * b + k * c) % 3
        price -= m
        if val == 0:
            price += 364 * s
            x += u
            y += v
            z += w
        if val == 1:
            price += 364 * t
    return price, x, y, z


@lru_cache(None)
def big(y):
    q = label(y)
    v, h = rowinfo(y)[0]
    f = F(y, q)
    d = 1 - 364 * (max(y) >= 42)
    single = 1 - 364 * (41 in y)
    lo = (
        -66336677 * v - 1305712 * h + 7173429963 * d
        + 2038696282 * (1 - 364 * (y.count(41) == 2))
        + 11414620 * f + 1721238404 * single
    )
    hi = -16498868 * v - 265490 * h + 1110532226 * d + 589356 * f + 1128631526 * single
    return lo, hi, (100 - y[q]) % 3, norm(y)


@lru_cache(None)
def small(z):
    r = label(z)
    v, h = rowinfo(z)[0]
    f = F(z, r)
    lo = -17809494 * v - 189468 * h + 3273101 * f + 144391 * secants(z, r)
    hi = -103523 * v - 190 * h + 346644 * f
    return lo, hi, (61 - z[r]) % 3, norm(z)


def fee(A, peers):
    x, y, z = A
    t = (label(x) + label(y) + label(z)) % 3
    g = 61 * 200 + 364 * sum(261 * B[2][2] - 61**2 for B in peers)
    n = 1 + 364 * len(peers)
    nz = nonzero(x, t) + nonzero(y, t) + 2 * (
        269200266 * (121 - L(t)) + 359281 * g + 10**9 * (n - 81)
    )
    if t:
        check(not peers, "dve smeri H")
        return (nz,)
    xl, xh, a, u = big(x)
    yl, yh, b, v = big(y)
    zl, zh, c, w = small(z)
    m = mixed(H, A)
    lo = xl + yl + 2 * (zl - 5813300 * m + 634389 * g + 10**9 * (54 - n))
    hi = xh + yh + 2 * (zh - 639733 * m + 555972 * g + 10**9 * (n - 140))
    res = [nz]
    for low, price in ((True, lo), (False, hi)):
        d, i, j, k = weights(a, b, c, low)
        e, s, r, h = weights(b, a, c, low)
        res.append(d + e + 364 * (price + (i + r) * u + (j + s) * v + (k + h) * w))
    return res


def main():
    validate()
    verify_forms()
    print("H", H, "prepovedi zunaj C", sorted(SKIP))
    total = passed = 0
    count = Counter()
    best = {}
    for A in grids(H, rule=rule, exceptions=EXCEPT):
        total += 1
        if banned(A):
            continue
        passed += 1
        if not permitted(A):
            continue
        peers = list(other(A))
        if not all(map(permitted, peers)):
            continue
        costs = fee(A, peers)
        for B in peers:
            others = list(other(B))
            check(len(others) == len(peers) and all(map(permitted, others)), "pogledi")
            row = fee(B, others)
            check(len(row) == len(costs) == 3, "vsota")
            costs = [a + b for a, b in zip(costs, row)]
        for branch, v in zip(("NZ", "LO", "HI"), costs):
            key = branch, 1 + len(peers)
            count[key] += 1
            check(v < 0, (key, A, v))
            if key not in best or v > best[key]:
                best[key] = v
    print("osnovne mreže", total, "po prepovedih", passed)
    for k in sorted(count):
        print(k[0], "smeri H", k[1], "mreže", count[k], "največ", best[k])
    check((total, passed) == (3380992, 3357887), "generator")
    for tag, n in (("NZ", 3322816), ("LO", 1100459), ("HI", 1100459)):
        check(sum(v for (j, _), v in count.items() if j == tag) == n, tag)
    print("OK, prvi H zahteva h <= 80 za S != 0 ter 55 <= h <= 139 za S = 0")


if __name__ == "__main__":
    main()
