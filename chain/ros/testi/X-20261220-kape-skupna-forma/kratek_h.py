"""Devet uteži za H pri 262 točkah. Vhodi in dokaz v KRATEK_H.md."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X-20261220-kape-isti-dvig"))
from overi_i import all_triples, check, critical, cross, desc, grids, rowinfo
from visoki import contained

H = (100, 100, 62)
R = (108, 96, 58)
# PREOSTANE262. Druga komponenta mora doseči prag pri dani prvi.
MIN_B = (98, 97, 95, 95, 94, 93, 92, 92, 92, 92, 92)
BAN = {
    (a, b, c)
    for a, b, c in all_triples(262, 112)
    if a >= 102 and b >= MIN_B[a - 102]
}


def rule(q):
    n = sum(q)
    return n <= 100 or (n <= 112 and contained(q))


@lru_cache(None)
def large(x):
    v, h = rowinfo(x)[0]
    a = 364 * x[(x[1] - x[2]) % 3] - 121 * 100
    b = 1 - 364 * (max(x) >= 42)
    c = 3 - 364 * x.count(41)
    return -595961 * v - 11939 * h + 31568 * a + 76556587 * b + 16732163 * c


def transverse(rows):
    x, y, z = rows
    for k in range(3):
        q = tuple((x[i], y[(i + k) % 3], z[(i - k) % 3]) for i in range(3))
        yield q, desc(map(sum, q))


def price(rows, multiple):
    x, y, z = rows
    v, h = rowinfo(z)[0]
    m = 364 * sum(i * j for i, j in zip(x, cross(y, z))) - 121 * 100 * 100 * 62
    w = 62 * (262 - 62)
    if multiple:
        for q, t in transverse(rows):
            if t == H:
                r = next(r for r in q if sum(r) == 62)
                w += 364 * (262 * r[2] - 62**2)
    return large(x) + large(y) - 212860 * v - 2543 * h - 93492 * m + 23501 * w


def admissible(rows):
    return desc(rows[0])[1] <= 41 and desc(rows[1])[1] <= 41


def main():
    before = {p for p in critical(262) if p > H and p != R}
    check(len(BAN) == 156 and R in BAN, "prepovedi PREOSTANE262")
    check(before - BAN == {(101, b, 161 - b) for b in range(98, 102)}, "BB262")
    count, best = Counter(), {}
    total = 0
    for rows in grids(H, rule=rule, exceptions={R}):
        if not admissible(rows):
            continue
        total += 1
        views = [rows]
        for q, t in transverse(rows):
            if t in BAN:
                break
            if t == H:
                other = tuple(sorted(q, key=sum, reverse=True))
                if not admissible(other):
                    break
                views.append(other)
        else:
            k = len(views)
            value = sum(price(v, k > 1) for v in views)
            check(value < 0, (rows, value))
            count[k] += 1
            if k not in best or value > best[k]:
                best[k] = value
    check(count, "prazno")
    print("Pred dodatnimi izločitvami", total)
    for k in sorted(count):
        print("Pogledov H", k, "mrež", count[k], "maksimum", best[k])
    print("Skupaj", sum(count.values()), "maksimum", max(best.values()))
    print("OK")


if __name__ == "__main__":
    main()
