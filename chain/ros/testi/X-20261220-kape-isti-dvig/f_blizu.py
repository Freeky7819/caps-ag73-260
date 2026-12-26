"""Pri prvi F ne moreta biti X oddaljena in Y bližnja."""

from overi_i import grids, check, rowinfo, desc, cross
from overi_h import classification, observables
from popolni import verify

F = (101, 100, 62)
WEIGHTS = [
    -3453,
    -54,
    -5738,
    -3,
    -3667,
    -45,
    -1029,
    1882,
    0,
    0,
    1558,
    110,
    0,
    433,
    0,
    0,
    0,
    0,
    0,
    0,
    93,
    359,
    0,
    0,
    0,
    0,
    0,
    0,
    639,
    0,
    0,
    249,
    0,
    0,
    1000000,
    829013,
    319415,
]


def rule101(x):
    a, b, c = desc(x)
    return b <= 41 and (a <= 42 or b <= 39)


def payment(x, y, z):
    a, b, c = ((-x[1] + x[2]) % 3, (y[1] - y[2]) % 3, (-z[1] + z[2]) % 3)
    d = (a + b + c) % 3
    yz = cross(y, z)
    core = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, yz)) - 121 * 101 * 100 * 62,
    ]
    for row, pairs, bc, center in [
        (x, yz, 100 * 62, a),
        (y, cross(z, x), 101 * 62, b),
        (z, cross(x, y), 101 * 100, c),
    ]:
        for i, h, value in observables(row, center, d):
            core.extend((h, value, 364 * pairs[i] - 121 * bc))
    return core


def main():
    verify()
    check(
        len(WEIGHTS) == 37
        and all(type(w) == int for w in WEIGHTS)
        and min(WEIGHTS[7:]) >= 0,
        "cena",
    )
    W = [(i, w) for i, w in enumerate(WEIGHTS) if w]
    size = n = 0
    peak = None
    for x, y, z in grids(F):
        size += 1
        if not rule101(x) or "B" not in classification(y):
            continue
        row = payment(x, y, z)
        row.append(1 - 364 * (max(x) >= 41))
        row.extend(classification(y)["B"])
        score = sum(w * row[i] for i, w in W)
        check(score < 0, (x, y, z, score))
        if peak is None or score > peak:
            peak = score
        n += 1
    check(n > 0, "prazna veja")
    print("F, osnovne mreže, D/B, maksimum", size, n, peak)
    print("OK")


if __name__ == "__main__":
    main()
