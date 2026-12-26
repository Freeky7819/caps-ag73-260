"""Pri prvem I mora imeti vsaj en 99-sloj neničelno vsoto. Glej NENICELNI.md."""

from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from stirideset_sest import (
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
    CUTS,
)
from prvi_i261 import contained, norm
from sredisce_i import F

# n, d, a, b, m za ceno 364(d [Q=0] V + a [Q=0] + b [Q=1]) − m
COSTS = (
    (100, 54, -5400, 4925, -267300),
    (99, 4, -759, -363, -151536),
    (99, 4, -396, 363, -19404),
    (62, 81, -10633, -5611, -2195575),
)


def energy(n, z):
    if z == 364:
        return n * (729 - n) // 2
    if z == 121:
        # Uporabimo samo v rangu 1. Klicatelj preveri še število enic.
        return n * (243 - n) // 2
    if z == 202:
        return n * (324 - n) // 2
    return 0


def check_energy():
    hist = list(histograms())
    check(
        len(hist) == 13 and [i for i, (z, o, t) in enumerate(hist) if z == 202] == [4],
        "razcep ranga 2",
    )
    for n, d, a, b, m in COSTS:
        values = []
        for z, o, _ in hist:
            e = 0 if z == 121 and o not in (0, 243) else energy(n, z)
            values.append(d * e + a * z + b * o)
        check(d >= 0 and m == min(values), ("energija", n, values))


def price(j, q, r):
    n, d, a, b, m = COSTS[j]
    return 364 * ((d * norm(r) + a) * (q == 0) + b * (q == 1)) - m


def near(r):
    n = sum(r)
    c = min(r)
    return (
        364 * (c <= 22) - 56,
        364 * max(0, 22 - c) - 11 * (112 - n) + 9,
        364 * (c if c <= 22 else max(r)) - 121 * n,
    )


def transverse(A):
    x, y, z = A
    for j in range(3):
        q = tuple((x[i], y[(i + j) % 3], z[(i - j) % 3]) for i in range(3))
        if tuple(map(sum, q)) in CUTS:
            yield tuple(sorted(q, key=sum, reverse=True))


def eligible(A):
    x, y, _ = A
    return desc(x)[1] <= 41 and desc(y)[1] <= 41 and (y[1] - y[2]) % 3 == 0


def gram(others, a, b):
    s = 100 * a + 62 * b
    v = 261 * (100 * a * a + 62 * b * b) - s * s
    for B in others:
        p = a * a * B[0][0] + a * b * (B[0][2] + B[2][0]) + b * b * B[2][2]
        v += 364 * (261 * p - s * s)
    return v


def labels(A):
    x, y, z = A
    p = (x[1] - x[2]) % 3
    r = (z[2] - z[1]) % 3
    q = (-p - r) % 3
    return p, q, r, (100 - x[p]) % 3, (99 - y[q]) % 3, (62 - z[r]) % 3


def dd(A, others):
    x, y, z = A
    p, q, r, a, b, c = labels(A)
    v, h = rowinfo(x)[0]
    w, j = rowinfo(y)[0]
    u, k = rowinfo(z)[0]
    return (
        -1473565 * v
        - 29476 * h
        - 985242 * w
        - 17360 * j
        - 650254 * u
        - 9603 * k
        - 207333 * mixed(I, A)
        + 180390346 * (1 - 364 * (max(x) >= 42))
        + 53864099 * (3 - 364 * x.count(41))
        + 65100365 * (1 - 364 * (max(y) >= 42))
        + 265514 * F(x, p)
        + 43039 * F(z, r)
        + 159473 * F(y, q)
        + 23380 * gram(others, 0, 1)
        + 196 * gram(others, 1, -4)
        + 800 * price(0, a, x)
        + 5948 * price(1, b, y)
        + 7450 * price(2, b, y)
        + 2715 * price(1, c, y)
    )


def main():
    validate()
    check_energy()
    count = Counter()
    best = {}

    def record(branch, value):
        check(value < 0, (branch, value))
        count[branch] += 1
        if branch not in best or best[branch] < value:
            best[branch] = value

    total = 0
    for A in grids(I, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = A
        if (y[1] - y[2]) % 3:
            continue
        nx, ny = contained(x), contained(y)
        dx, dy = desc(x)[1] <= 41, desc(y)[1] <= 41
        if nx or ny:
            v, h = rowinfo(x)[0]
            w, j = rowinfo(y)[0]
            u, k = rowinfo(z)[0]
            M = mixed(I, A)
            l, m, n = near(x)
            d, e, f = near(y)
            if nx and ny:
                record(
                    "NN",
                    -2626 * v
                    - 34 * h
                    - 2077 * w
                    - 14 * j
                    - 1735 * u
                    - 21 * k
                    - 449 * M
                    + 498274 * l
                    + 27878 * m
                    + 25955 * n
                    + 268027 * d
                    + 57682 * e
                    + 8600 * f,
                )
            if dx and ny:
                record(
                    "DN",
                    -661 * v
                    - 9 * h
                    - 1352 * w
                    - 8 * j
                    - 839 * u
                    - 10 * k
                    - 220 * M
                    + 127735 * (1 - 364 * (max(x) >= 42))
                    + 29190 * (3 - 364 * x.count(41))
                    + 224653 * d
                    + 46865 * e
                    + 6084 * f,
                )
            if nx and dy:
                p, q, r, _, b, c = labels(A)
                G = 364 * cross(z, x)[q] - 121 * 62 * 100
                record(
                    "ND",
                    -21894221 * v
                    - 64981 * h
                    - 13667442 * w
                    - 153232 * j
                    - 19484771 * u
                    - 231418 * k
                    - 4419039 * M
                    + 4525966055 * l
                    + 888217007 * m
                    + 133084124 * n
                    + 3111942964 * (1 - 364 * (max(y) >= 42))
                    + 733261 * F(x, p)
                    + 1933644 * F(z, r)
                    + 184127 * G
                    + 70484 * price(1, b, y)
                    + 106899 * price(2, b, y)
                    + 3838 * price(1, c, y)
                    + 6503 * price(3, c, z),
                )
        if not (dx and dy):
            continue
        others = list(transverse(A))
        if not all(map(eligible, others)):
            continue
        value = dd(A, others)
        for B in others:
            peers = list(transverse(B))
            check(
                len(peers) == len(others) and all(map(eligible, peers)), "prečni pogled"
            )
            value += dd(B, peers)
        record("DD" + str(1 + len(others)), value)
    print("I", I, "osnovne mreže", total)
    for branch in sorted(count):
        print(branch, count[branch], best[branch])
    check(total == 3453384, "generator")
    check([count[s] for s in ("NN", "DN", "ND")] == [760980, 949200, 896454], "N")
    check(
        [best[s] for s in ("NN", "DN", "ND")] == [-640604, -984236, -9816629], "cene N"
    )
    check(sum(v for s, v in count.items() if s.startswith("DD")) == 1154906, "DD")
    check(max(v for s, v in best.items() if s.startswith("DD")) == -2525853, "cena DD")
    print("OK, pri vsaj enem I je T neničeln")


if __name__ == "__main__":
    main()
