"""Pri prvem H in neničelni vsoti sta oba 100-sloja vedno D. Glej BLIZNJI_H.md."""

from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from nenicelni import (
    EXCEPT,
    mixed,
    cross,
    grids,
    desc,
    check,
    rule,
    rowinfo,
    validate,
    check_energy,
    price,
    near,
)
from prvi_i import REMOVED
from prvi_i261 import contained
from sredisce_i import centers, F, L, ker
from frekvence_i import secants

H = (100, 100, 61)
SKIP = REMOVED - {(101, 97, 63)}
BAD = {p for s in SKIP for p in permutations(s)}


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
def xnd(x, p, t):
    v, h = rowinfo(x)[0]
    a, b, c = near(x)
    return (
        -1005836 * v
        - 2573 * h
        + 232249267 * a
        + 53473905 * b
        + 5967351 * c
        + 30302 * F(x, p)
        + 26531 * ((364 - L(t)) * 39 - ker(x, t))
        + 2671774 * (121 - L(t))
    )


@lru_cache(None)
def ynd(y, q, t):
    v, h = rowinfo(y)[0]
    return (
        -396742 * v
        - 5317 * h
        + 101533747 * (1 - 364 * (max(y) >= 42))
        + 20403 * ((364 - L(t)) * 39 - ker(y, t))
        + 30124585 * (1 - 364 * (41 in y))
        + 151 * price(0, (100 - y[q]) % 3, y)
    )


@lru_cache(None)
def znd(z):
    v, h = rowinfo(z)[0]
    return -577715 * v - 6739 * h


@lru_cache(None)
def xnn(x, p, t, d):
    v, h = rowinfo(x)[0]
    a, b, _ = near(x)
    special = min(x) <= 22
    return (
        -187134 * v
        - 1149 * h
        + 46424547 * a
        + 6870623 * b
        + 168058 * (L(t) - 121)
        + 1463 * secants(x, p + t)
        + 8585 * F(x, p + 2 * t)
        + 1351 * secants(x, p + 2 * t)
        + 67917 * (27 * (20 - L(t) * special) + 4 * (121 - L(t)))
        + 245845 * (L(d) - 121)
        + 13028 * (27 * (20 - L(d) * special) + 4 * (L(d) - 121))
        + 14194 * (L(d + t) - 121)
        + 10765 * (L(d + 2 * t) - 121)
        + 1421988 * F(x, p + d)
    )


@lru_cache(None)
def ynn(y, q, t, d):
    v, h = rowinfo(y)[0]
    a, b, c = near(y)
    return (
        -187534 * v
        - 1261 * h
        + 47356691 * a
        + 6988283 * b
        + 1622996 * c
        + 23674 * F(y, q)
        + 1003 * ((364 - L(t)) * 39 - ker(y, t))
        + 324 * secants(y, q + t)
        + 12830 * F(y, q + 2 * t)
        + 311 * ((364 - L(d)) * 39 - ker(y, d))
        + 7735 * F(y, q + d)
    )


@lru_cache(None)
def znn(z, r, t, d):
    v, h = rowinfo(z)[0]
    return (
        -109780 * v
        - 1319 * h
        + 22100 * F(z, r + t)
        + 5567 * F(z, r + d)
        + 9306 * F(z, r + d + t)
        + 34274 * F(z, r + 2 * d)
    )


def main():
    validate()
    check_energy()
    print("H", H, "prepovedi NN zunaj C", sorted(SKIP))
    total = n_nd = n_nn = n_marked = 0
    best_nd = best_nn = None
    for A in grids(H, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = A
        possible = centers(x)
        if not possible:
            continue
        p = (x[1] - x[2]) % 3
        q = (y[1] - y[2]) % 3
        r = (z[1] - z[2]) % 3
        t = (p + q + r) % 3
        M = mixed(H, A)
        if desc(y)[1] <= 41:
            n_nd += 1
            v = xnd(x, p, t) + ynd(y, q, t) + znd(z) - 144275 * M
            check(v < 0, ("ND", A, v))
            if best_nd is None or v > best_nd:
                best_nd = v
        if not contained(y) or banned(A):
            continue
        n_nn += 1
        base = -27348 * M + 1477 * (364 * cross(x, y)[(r + 2 * t) % 3] - 1210000)
        for o in possible:
            n_marked += 1
            d = (o - p) % 3
            v = base + xnn(x, p, t, d) + ynn(y, q, t, d) + znn(z, r, t, d)
            check(v < 0, ("NN", A, o, v))
            if best_nn is None or v > best_nn:
                best_nn = v
    print("osnovne mreže", total)
    print("ND", n_nd, "največ", best_nd)
    print("NN", n_nn, "označene", n_marked, "največ", best_nn)
    check(total == 3380992, "generator")
    check((n_nd, best_nd) == (2546276, -440011), "ND")
    check((n_nn, n_marked, best_nn) == (2007222, 3423430, -1109667), "NN")
    print("OK, prvi H in neničelna vsota zahtevata DD")


if __name__ == "__main__":
    main()
