"""Prvi I pri 261 točkah zahteva DD. Glej SREDISCE_I.md."""

from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from prvi_i261 import (
    I,
    EXCEPT,
    mixed,
    cross,
    grids,
    desc,
    check,
    contained,
    rule,
    norm,
    rowinfo,
    validate,
)


@lru_cache(None)
def centers(x):
    if not contained(x):
        return ()
    if min(x) <= 22:
        return (x.index(min(x)),)
    if max(x) > 36:
        return (x.index(max(x)),)
    return (0, 1, 2)


def L(d):
    return 364 * (d % 3 == 0)


def ker(q, d):
    n = sum(q)
    return L(d) * (norm(q) - n) + n * (n - 1) // 2


def F(q, p):
    return 364 * q[p % 3] - 121 * sum(q)


@lru_cache(None)
def xprice(x):
    V, H = rowinfo(x)[0]
    return (
        -855942 * V
        - 4169 * H
        + 194403555 * (364 * (min(x) <= 22) - 56)
        + 32925747 * (364 * max(0, 22 - min(x)) - 123)
    )


@lru_cache(None)
def yprice(y, t):
    V, H = rowinfo(y)[0]
    return (
        -398821 * V
        - 5028 * H
        + 54311498 * (1 - 364 * (max(y) >= 42))
        + 13248190 * (1 - 364 * (y.count(41) == 2))
        + 1531 * ker(y, t)
        + 750363 * (121 - L(t))
    )


@lru_cache(None)
def zprice(z, r, t):
    V, H = rowinfo(z)[0]
    return -628444 * V - 7723 * H + 319172 * F(z, r) + 106567 * F(z, r + t)


@lru_cache(None)
def delta_x(x, p, t, v):
    return (
        1177130 * (L(v) - 121)
        + 221166 * (L(v + t) - 121)
        + 6347686 * F(x, p + v)
        + 60762 * F(x, p + v + t)
        + 189747 * F(x, p + 2 * v)
    )


@lru_cache(None)
def delta_y(y, q, t, v):
    return 2274 * ker(y, v) + 75719 * F(y, q + v + t) + 25863 * F(y, q + 2 * v)


@lru_cache(None)
def delta_z(z, r, t, v):
    return 6680 * ker(z, v + 2 * t) + 31415 * F(z, r + v)


def main():
    validate()
    total = active = marked = 0
    best = None
    for A in grids(I, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = A
        O = centers(x)
        if not O or desc(y)[1] > 41:
            continue
        active += 1
        p = (x[1] - x[2]) % 3
        r = (z[2] - z[1]) % 3
        q = (-p - r) % 3
        t = (y[1] - y[2]) % 3
        cost = (
            xprice(x)
            + yprice(y, t)
            + zprice(z, r, t)
            - 140507 * mixed(I, A)
            + 89703 * F(x, p + t)
            + 39856 * F(y, q)
            + 66650 * F(y, q + 2 * t)
            + 2846 * (364 * cross(y, z)[(p + 2 * t) % 3] - 121 * 99 * 62)
            + 5710 * (364 * cross(x, z)[(q + t) % 3] - 121 * 100 * 62)
        )
        for o in O:
            marked += 1
            v = (o - p) % 3
            price = (
                cost + delta_x(x, p, t, v) + delta_y(y, q, t, v) + delta_z(z, r, t, v)
            )
            check(price < 0, (A, o, price))
            if best is None or price > best:
                best = price
    print("I", I, "vse mreže", total, "ND", active)
    print("Z označenim središčem", marked, "največja cena", best)
    check(
        (total, active, marked, best) == (3453384, 2631631, 4419293, -2032888),
        "pregled",
    )
    print("Ob NN, DN, ND2 iz prvi_i261.py je pri vsakem I ob prvem I obvezen DD.")


if __name__ == "__main__":
    main()
