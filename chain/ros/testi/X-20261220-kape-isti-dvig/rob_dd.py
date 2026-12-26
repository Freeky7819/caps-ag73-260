"""Pri N=262 prvi I z obema oddaljenima ob pogoju DVA_PARA.md."""

from overi_i import grids, check, desc
from rob262 import I, vec, classes, validate
from visoki import contained
from popolni import verify

WEIGHTS = [
    [0, -811974],
    [1, -15667],
    [2, -766954],
    [3, -14140],
    [4, -606799],
    [5, -7604],
    [6, -156243],
    [11, 800],
    [14, 5314],
    [15, 548],
    [21, 972],
    [26, 69],
    [30, 10471],
    [31, 2508],
    [33, 1587],
    [34, 7929],
    [44, 4818],
    [49, 4874],
    [55, 20472],
    [60, 5013],
    [64, 15329],
    [66, 437538],
    [74, 160],
    [76, 100],
    [87, 100000000],
    [88, 90624897],
    [89, 44044064],
    [90, 46160033],
]


def verify_price():
    check(
        all(
            type(i) == type(w) == int and 0 <= i < 91 and (i < 7 or w >= 0)
            for i, w in WEIGHTS
        ),
        "uteži",
    )
    count = 0
    peak = None
    for rows in grids(
        I,
        rule=lambda q: sum(q) < 102 or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        X, Y = (classes(r) for r in rows[:2])
        if "D" not in X or "D" not in Y:
            continue
        v = vec(I, rows) + X["D"] + Y["D"]
        v.extend(1 - 364 * (desc(r)[:2] == (41, 41)) for r in rows[:2])
        check(len(v) == 91, "dimenzija")
        score = sum(w * v[i] for i, w in WEIGHTS)
        check(score < 0, (rows, score))
        count += 1
        if peak is None or score > peak:
            peak = score
    check(count > 0, "prazno")
    print(I, "DD", count, peak)


if __name__ == "__main__":
    validate()
    verify()
    verify_price()
    print("OK")
