"""Prvi I pri 261 točkah odpade. Vhodi, cene in dokaz v PRVI_I.md."""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from nenicelni import (
    I,
    EXCEPT,
    mixed,
    cross,
    grids,
    desc,
    check,
    rule,
    rowinfo,
    validate,
    histograms,
    gram,
    labels,
    transverse,
)
from prvi_i261 import norm
from sredisce_i import F, ker
from frekvence_i import secants
from izotropne import prepare, energy, lower4

REMOVED = {
    (105, 96, 60),
    (101, 97, 63),
    (109, 95, 57),
    (110, 95, 56),
    (111, 95, 55),
    (112, 95, 54),
}
BAD = {p for s in REMOVED for p in permutations(s)}

# c, cena ničle, cena enice, energije treh slojev, spodnja meja vsote
FORMS = [
    [[0, 0, 1], -321465386488, -147776027340, [0, 0, 2801441277], -59087999405068],
    [[0, 1, 0], -87806141729, -6851764871, [0, 0, 954797842], -12219080610322],
    [[0, 1, 1], -4814765626, 3683295704, [48147656, 0, 0], -238330906664],
    [
        [1, 0, 0],
        -431921715689,
        336953626000,
        [2793662143, 876587451, 1060860383],
        -20087040316772,
    ],
    [[1, 0, 2], -2533677287, 2155668982, [0, 0, 40865763], -77277156776],
]


def verify_forms():
    prepare()
    check(lower4(99) == 1512, "devet vlaken za 99")
    types = [(r, t) for r in range(7) for t in range(1 + int(r > 0))]
    hist = list(histograms())
    check(len(hist) == len(types) == 13, "tipi")
    for c, a, b, w, m in FORMS:
        check(len(w) == len(c) == 3 and min(w) >= 0, "cena energij")
        vals = []
        for (r, t), (z, o, _) in zip(types, hist):
            e = [energy(r, t, n, z) if r <= 3 or (r, t) == (4, 0) else 0 for n in I]
            vals.append(a * z + b * o + sum(u * v for u, v in zip(w, e)))
        check(min(vals) == m, ("minimum", c, vals))
        print("forma", c, "minimum", m)


def permitted(A):
    x, y, z = A
    return desc(x)[1] <= 41 and desc(y)[1] <= 41


def banned(A):
    x, y, z = A
    a, b, c = x
    d, e, f = y
    g, h, k = z
    return (
        (a + d + g, b + e + h, c + f + k) in BAD
        or (a + e + k, b + f + g, c + d + h) in BAD
        or (a + f + h, b + d + k, c + e + g) in BAD
    )


@lru_cache(None)
def xprice(x, p, t):
    v, h = rowinfo(x)[0]
    cnt = x.count(41)
    r = 50 * (243 - F(x, p + 2 * t)) - secants(x, p + 2 * t)
    return (
        -393507245 * v
        - 7949777 * h
        + 50421103575 * (1 - 364 * (max(x) >= 42))
        + 2509515 * ker(x, t)
        + 89980425 * F(x, p)
        + 5147991 * F(x, p + t)
        + 322976 * r
        + 7106649544 * (3 - 364 * ((cnt > 0) + 2 * (cnt == 2)))
        + 7879968978 * (1 - 364 * (cnt > 0))
    )


@lru_cache(None)
def yprice(y, q, t):
    v, h = rowinfo(y)[0]
    return (
        -289574857 * v
        - 5321491 * h
        + 28966333646 * (1 - 364 * (max(y) >= 42))
        + 2987313 * ker(y, t)
        + 9123267422 * (1 - 364 * (y.count(41) == 2))
        + 16620452 * F(y, q)
        + 41072023 * F(y, q + 2 * t)
    )


@lru_cache(None)
def zprice(z, r, t):
    v, h = rowinfo(z)[0]
    sec = 31 * (243 - F(z, r)) - secants(z, r)
    return -164661027 * v - 2366370 * h + 410070 * sec + 20346704 * F(z, r + t)


@lru_cache(None)
def weights(a, b, c):
    price = 0
    x = y = z = 0
    for (i, j, k), s, t, (u, v, w), m in FORMS:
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


def fee(A, others):
    x, y, z = A
    p, q, r, a, b, c = labels(A)
    t = (y[1] - y[2]) % 3
    xg = cross(y, z)
    yg = cross(z, x)
    v = (
        xprice(x, p, t)
        + yprice(y, q, t)
        + zprice(z, r, t)
        - 56305933 * mixed(I, A)
        + 371337 * (364 * xg[p] - 121 * 99 * 62)
        + 634558 * (364 * xg[(p + 2 * t) % 3] - 121 * 99 * 62)
        + 792997 * (364 * yg[(q + t) % 3] - 121 * 62 * 100)
        + 1992723 * (364 * yg[(q + 2 * t) % 3] - 121 * 62 * 100)
        + 5525237 * gram(others, 0, 1)
        + 77825 * gram(others, 1, 8)
    )
    base, ux, uy, uz = weights(a, b, c)
    return base + 364 * (v + ux * norm(x) + uy * norm(y) + uz * norm(z))


def main():
    validate()
    verify_forms()
    print("Prepovedi zunaj C", sorted(REMOVED))
    total = 0
    passed = 0
    count = Counter()
    best = {}
    for A in grids(I, rule=rule, exceptions=EXCEPT):
        total += 1
        if banned(A):
            continue
        passed += 1
        if not permitted(A):
            continue
        other = list(transverse(A))
        if not all(map(permitted, other)):
            continue
        v = fee(A, other)
        for B in other:
            peers = list(transverse(B))
            check(
                len(peers) == len(other) and all(map(permitted, peers)),
                "zamenjava pogleda",
            )
            v += fee(B, peers)
        check(v < 0, (A, other, v))
        n = 1 + len(other)
        count[n] += 1
        if n not in best or best[n] < v:
            best[n] = v
    print("I", I, "osnovne mreže", total, "po prepovedih", passed)
    for n in sorted(count):
        print("smeri I", n, "mreže", count[n], "največja cena", best[n])
    check(total == 3453384 and count == {1: 3332614, 2: 41990, 3: 84}, "števci")
    print("OK, prvi I je izključen ob vhodih iz PRVI_I.md")


if __name__ == "__main__":
    main()
