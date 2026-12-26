"""Dve spodnji meji ob prvem I glede na vsoto v Y. Glej FREKVENCE_I.md."""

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
    rule,
    rowinfo,
    validate,
)
from sredisce_i import L, ker, F


def secants(q, p):
    n = sum(q)
    h = q[p % 3]
    return 546 * h * (h - 1) - 60 * n * (n - 1) - (n - 1) * F(q, p)


def costcore(A):
    x, y, z = A
    return (*rowinfo(x)[0], *rowinfo(y)[0], *rowinfo(z)[0], mixed(I, A))


def slopes(A):
    x, y, z = A
    count = 0
    for d in range(3):
        q = tuple(x[j] + y[(j + d) % 3] + z[(j - d) % 3] for j in range(3))
        count += desc(q) == I
    return 1 + 364 * count


def price(A, mode):
    x, y, z = A
    p = (x[1] - x[2]) % 3
    r = (z[2] - z[1]) % 3
    q = (-p - r) % 3
    t = (y[1] - y[2]) % 3
    h = x.count(41)
    V, H, W, J, U, B, M = costcore(A)
    boundx = 1 - 364 * (max(x) >= 42)
    boundy = 1 - 364 * (max(y) >= 42)
    yd = 1 - 364 * (y.count(41) == 2)
    both = 3 - 364 * ((h >= 1) + 2 * (h == 2))
    single = 1 - 364 * (h >= 1)
    n = slopes(A)
    if mode == 0:
        check(t == 0, "ničelni T")
        return (
            -270172 * V
            - 5326 * H
            - 216953 * W
            - 4029 * J
            - 201622 * U
            - 1842 * B
            - 51576 * M
            + 29544147 * boundx
            + 26391247 * boundy
            + 66356 * F(x, p)
            + 29956 * F(z, r)
            + 14026148 * yd
            + 4576 * F(y, q)
            + 2228 * secants(z, r)
            + 3562381 * both
            + 14103909 * single
            + 5202922 * (22 - n)
        )
    return (
        -185220 * V
        - 3678 * H
        - 132087 * W
        - 2441 * J
        - 109515 * U
        - 1302 * B
        - 30761 * M
        + 18745306 * boundx
        + 14574791 * boundy
        + 18236 * F(x, p)
        + 6478 * F(z, r)
        + 73 * ker(x, t)
        + 1467 * ker(z, t)
        + 5299407 * yd
        + 417 * secants(x, p + t)
        + 755 * (364 * cross(y, z)[(p + 2 * t) % 3] - 121 * 99 * 62)
        + 1421 * F(y, q + 2 * t)
        + 565 * (364 * cross(z, x)[(q + 2 * t) % 3] - 121 * 62 * 100)
        + 307 * secants(z, r)
        + 222 * secants(z, r + t)
        + 12322 * F(z, r + 2 * t)
        + 1510199 * both
        + 10882244 * single
        + 257541 * (121 - L(t))
        + 2928849 * (32 - n)
    )


def main():
    validate()
    all_grids = 0
    counts = [0, 0]
    best = [None, None]
    for A in grids(I, rule=rule, exceptions=EXCEPT):
        all_grids += 1
        x, y, z = A
        if desc(x)[1] > 41 or desc(y)[1] > 41:
            continue
        for mode in (0, 1):
            if mode == 0 and (y[1] - y[2]) % 3:
                continue
            value = price(A, mode)
            check(value < 0, (A, mode, value))
            counts[mode] += 1
            if best[mode] is None or value > best[mode]:
                best[mode] = value
    print("I", I, "vseh mrež", all_grids)
    for j in (0, 1):
        print(
            ("T=0", "T ni nič")[j],
            "DD",
            counts[j],
            "največja cena",
            best[j],
            "vsaj",
            (23, 33)[j],
        )
    check(
        all_grids == 3453384
        and counts == [1164758, 3426503]
        and best == [-324393, -725101],
        "preverba",
    )
    print("OK")


if __name__ == "__main__":
    main()
