"""Krajša predpostavka pri G. Za drugi sloj velikosti 99 ne zahtevamo oddaljenosti."""

from collections import Counter
from itertools import product

from overi_i import (
    all_triples,
    check,
    critical,
    desc,
    grids,
    quadratics,
)
from prva_e import excluded, slopes, vector, diagonal, intersections, gram
from f_blizu import rule101
from visoki import contained
from popolni import verify as complete

E, F, G = TYPES = ((101, 101, 61), (101, 100, 62), (101, 99, 63))
LIMIT = 102
CERT = [
    [
        [
            [
                [0, -511081],
                [1, -13792],
                [2, -447799],
                [3, -6721],
                [4, -73334],
                [5, -1086],
                [6, -56861],
                [25, 228974],
                [27, 2412],
                [30, 9237],
                [32, 2767],
                [35, 6137],
                [42, 27040],
                [47, 196184],
                [57, 1322],
                [60, 79912],
                [67, 1259680],
                [86, 69202393],
            ],
            [
                [0, -862638],
                [1, -18576],
                [2, -587578],
                [3, -11107],
                [4, -196846],
                [5, -2984],
                [6, -99811],
                [8, 401502],
                [10, 18941],
                [17, 1054],
                [18, 10055],
                [28, 849],
                [30, 474097],
                [37, 1941],
                [40, 4267],
                [42, 204465],
                [52, 12018],
                [53, 1262],
                [67, 934509],
                [70, 93279],
                [85, 100000000],
                [86, 49601944],
            ],
            [
                [0, -553647],
                [1, -11011],
                [2, -342484],
                [3, -4757],
                [4, -311859],
                [5, -4176],
                [6, -88144],
                [7, 198681],
                [17, 18125],
                [32, 14236],
                [37, 70769],
                [47, 409231],
                [53, 8676],
                [64, 13149],
                [66, 322035],
                [73, 72065],
                [78, 948],
                [80, 205509],
                [87, 65978477],
            ],
        ],
        [[5038757], [0], [0]],
        [
            [[1, 0, 1, 0, 0], 8530],
            [[1, 0, 1, 0, 1], 9820],
            [[1, 0, 1, -1, 0], 1156],
            [[2, -1, 1, 0, 0], 1614],
        ],
    ],
    [
        [
            [
                [0, -627233],
                [1, -16926],
                [2, -627233],
                [3, -10408],
                [4, -101597],
                [5, -1466],
                [6, -72441],
                [25, 352169],
                [32, 15470],
                [35, 11993],
                [44, 3832],
                [45, 78],
                [47, 727110],
                [52, 49156],
                [59, 132745],
                [67, 1599896],
                [86, 100000000],
            ],
            [
                [0, -840571],
                [1, -18308],
                [2, -614912],
                [3, -11458],
                [4, -183336],
                [5, -2828],
                [6, -94565],
                [13, 44436],
                [18, 47011],
                [23, 2965],
                [25, 106185],
                [30, 1695980],
                [40, 14135],
                [42, 87222],
                [50, 6619],
                [57, 209],
                [67, 1072755],
                [72, 75387],
                [75, 87028],
                [85, 87754840],
                [86, 73017752],
            ],
            [
                [0, -820973],
                [1, -15982],
                [2, -618831],
                [3, -8595],
                [4, -371978],
                [5, -5535],
                [6, -130980],
                [7, 36391],
                [12, 73765],
                [18, 7649],
                [22, 97326],
                [31, 1630],
                [33, 13141],
                [38, 6116],
                [43, 5923],
                [44, 1866],
                [47, 1132084],
                [53, 7240],
                [57, 7734],
                [64, 8346],
                [66, 43798],
                [79, 14554],
                [80, 111132],
                [87, 80735310],
            ],
        ],
        [[0], [14747451], [12117214]],
        [[[1, 0, 1, 0, 1], 19546], [[1, 0, 1, -1, 0], 3744], [[2, -1, 1, 0, 0], 763]],
    ],
]




def ok(t, rows):
    return rule101(rows[0]) and (
        rule101(rows[1]) if t == E else t == G or desc(rows[1])[1] <= 41
    )


def validate():
    check(max(i + 2 * j for _, i, j in quadratics()) == 486, "forma 6")

    # Še omejitev forme na jedro neničelne linearne funkcije.
    def mass(c):
        cnt = [1, 0, 0]
        for x in c:
            cnt = [cnt[i] + 2 * cnt[i - x] for i in range(3)]
        return cnt[1] // 2 + cnt[2]

    check(max(mass(c) for c in product(range(3), repeat=5)) == 162, "forma 5")
    check(len(CERT) == 2, "razcep")
    for P, R, S in CERT:
        check(len(P) == len(R) == 3, "pokritje")
        for t, p, r in zip(TYPES, P, R):
            check(
                all(
                    type(i) == type(w) == int
                    and 0 <= i < (88 if t == G else 87)
                    and (i < 7 or w >= 0)
                    for i, w in p
                ),
                "uteži",
            )
            check(len(r) == 1 and type(r[0]) == int and r[0] >= 0, "števec")
    return [gram(s) for p, r, s in CERT]


def evaluate(t, rows, views, matrices):
    count = tuple(sum(u == a for u, _ in views) for a in TYPES)
    scores = [0, 0]
    for u, w in views:
        h = TYPES.index(u)
        v = vector(u, w)
        if u == E:
            rev = vector(u, (w[1], w[0], w[2]))
            v = [a + b for a, b in zip(v, rev)]
        N = sum(d * (364 * m - 363 * (u == b)) for d, m, b in zip(COMB, count, TYPES))
        for i, (P, R, _) in enumerate(CERT):
            value = sum(v[k] * a for k, a in P[h])
            value += diag[u, i]
            if len(views) > 1:
                value += intersections(u, w, matrices[i])
            value += R[h][0] * (LOW + i - N) * (1 - 2 * i)
            scores[i] += value
    check(max(scores) < 0, (views, scores))
    return scores


COMB = [1, 0, 0]
LOW = 69
diag = {}


def main():
    complete()
    matrices = validate()
    for i, M in enumerate(matrices):
        for t in TYPES:
            diag[t, i] = diagonal(t, M)
    bad = {q for q in all_triples(263, 112) if excluded(q) and q not in critical(263)}
    print(
        "Predhodno izključeni nekritični",
        len(bad),
        sorted(q[:2] for q in bad),
        flush=True,
    )
    for t in TYPES:
        n = 0
        count = Counter()
        peaks = [None, None]
        for rows in grids(
            t, rule=lambda q: sum(q) < LIMIT or (sum(q) <= 112 and contained(q))
        ):
            if t == E and rows[0] < desc(rows[1]):
                continue
            if not ok(t, rows):
                continue
            n += 1
            views = [(t, rows)]
            for u, other, order, j in slopes(rows):
                if u in bad:
                    break
                if u in TYPES:
                    if not ok(u, other):
                        break
                    views.append((u, other))
            else:
                s = evaluate(t, rows, views, matrices)
                count[len(views)] += 1
                for i, k in enumerate(s):
                    if peaks[i] is None or k > peaks[i]:
                        peaks[i] = k
        check(count, "prazno")
        print(t, n, sum(count.values()), sorted(count.items()), peaks, flush=True)
    print("OK")


if __name__ == "__main__":
    main()
