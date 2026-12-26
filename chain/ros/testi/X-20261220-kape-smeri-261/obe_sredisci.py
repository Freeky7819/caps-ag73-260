"""Pri prvem H sta oba 100-sloja vedno D. Glej OBE_SREDISCI.md."""

from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bliznji_h import (
    EXCEPT,
    H,
    SKIP,
    banned,
    check,
    centers,
    cross,
    desc,
    F,
    grids,
    L,
    mixed,
    near,
    rowinfo,
    rule,
    secants,
    validate,
)
from prvi_i261 import norm


def special(x, d):
    return 27 * (20 - L(d) * (min(x) <= 22)) + 4 * (L(d) - 121)


@lru_cache(None)
def xnd(x, p, d):
    v, h = rowinfo(x)[0]
    a, b, _ = near(x)
    return (
        -78710 * v
        - 198 * h
        + 93954 * (L(d) - 121)
        + 7335 * special(x, d)
        + 614756 * F(x, p + d)
        + 17030961 * a
        + 4614059 * b
    )


@lru_cache(None)
def ynd(y, q):
    v, h = rowinfo(y)[0]
    return (
        -45655 * v
        - 785 * h
        + 12934 * F(y, q)
        + 9249360 * (1 - 364 * (max(y) >= 42))
        + 2018955 * (1 - 364 * (41 in y))
    )


@lru_cache(None)
def znd(z, r, d):
    v, h = rowinfo(z)[0]
    return -42613 * v - 557 * h + 5964 * F(z, r + d) + 300 * F(z, r + 2 * d)


def nd(A, p, q, r, d, M):
    x, y, z = A
    gx = cross(y, z)
    gy = cross(z, x)
    return (
        xnd(x, p, d)
        + ynd(y, q)
        + znd(z, r, d)
        - 12118 * M
        + 115 * (364 * gx[p] - 121 * 6100)
        + 21059 * (364 * gx[(p + d) % 3] - 121 * 6100)
        + 130 * (364 * gx[(p + 2 * d) % 3] - 121 * 6100)
        + 152 * (364 * gy[(q + d) % 3] - 121 * 6100)
    )


@lru_cache(None)
def xnn(x, p, d):
    a, b, _ = near(x)
    return (
        87331 * (L(d) - 121)
        + 776666 * F(x, p + d)
        + 24714 * F(x, p + 2 * d)
        + 24725191 * a
        + 3970373 * b
    )


@lru_cache(None)
def ynn(y, q, d):
    v, h = rowinfo(y)[0]
    return -102676 * v - 666 * h + 176 * F(y, q + d) + 2836 * F(y, q + 2 * d)


@lru_cache(None)
def znn(z, r, d, sp):
    v, h = rowinfo(z)[0]
    upper = 30 * (243 - F(z, r)) - secants(z, r)
    return (
        -22615 * v
        - 299 * h
        + 82 * upper
        + 16922 * F(z, r + 2 * d)
        + 9845 * (2 * 61 * 61 + 54 * 61 - 364 * sp * norm(z))
    )


def nn(x, y, z, p, q, r, d, M):
    gx = cross(y, z)
    gy = cross(z, x)
    return (
        xnn(x, p, d)
        + ynn(y, q, d)
        + znn(z, r, d, min(x) <= 22)
        - 7328 * M
        + 99 * (364 * gx[p] - 121 * 6100)
        + 12905 * (364 * gx[(p + d) % 3] - 121 * 6100)
        + 828 * (364 * gx[(p + 2 * d) % 3] - 121 * 6100)
        + 502 * (364 * gy[(q + d) % 3] - 121 * 6100)
    )


def main():
    validate()
    print("H", H, "prepovedi zunaj C", sorted(SKIP))
    total = passed = n_nd = n_nn = nd_labels = nn_labels = 0
    best_nd = best_nn = None
    for A in grids(H, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = A
        p = (x[1] - x[2]) % 3
        q = (y[1] - y[2]) % 3
        r = (z[1] - z[2]) % 3
        if banned(A):
            continue
        passed += 1
        ox = centers(x)
        if not ox:
            continue
        M = mixed(H, A)
        if desc(y)[1] <= 41:
            n_nd += 1
            for u in ox:
                nd_labels += 1
                w = nd(A, p, q, r, (u - p) % 3, M)
                check(w < 0, ("ND", A, u, w))
                if best_nd is None or w > best_nd:
                    best_nd = w
        oy = centers(y)
        if not oy:
            continue
        n_nn += 1
        left = [nn(x, y, z, p, q, r, (u - p) % 3, M) for u in ox]
        right = [nn(y, x, z, q, p, r, (v - q) % 3, M) for v in oy]
        for a in left:
            for b in right:
                nn_labels += 1
                w = a + b
                check(w < 0, ("NN", A, a, b))
                if best_nn is None or w > best_nn:
                    best_nn = w
    print("osnovne mreže", total, "po prepovedih", passed)
    print("ND", n_nd, "označene", nd_labels, "največ", best_nd)
    print("NN", n_nn, "označene", nn_labels, "največ", best_nn)
    check((total, passed) == (3380992, 3357887), "generator")
    check((n_nd, nd_labels, best_nd) == (2529140, 4209530, -5045452), "ND")
    check((n_nn, nn_labels, best_nn) == (2007222, 5380002, -12402652), "NN")
    print("OK, prvi H zahteva DD za poljubno vsoto")


if __name__ == "__main__":
    main()
