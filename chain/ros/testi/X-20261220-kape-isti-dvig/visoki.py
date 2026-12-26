"""Pet nekritičnih profilov ne more soobstajati s predpostavko, da so kritični vrhovi do 101."""

from itertools import permutations
from functools import lru_cache

from overi_i import all_triples, check, critical, cross, desc, rowinfo, valid

CERT = [
    [
        [108, 96, 59],
        [0, -3400, -188142, -2412, -233110, -3255, -51841, -100000000, -24138325],
    ],
    [
        [109, 96, 58],
        [8966, -2989, -176842, -2249, -259210, -3766, -52375, -100000000, -24220405],
    ],
    [
        [110, 96, 57],
        [13922, -2320, -241464, -3188, -299523, -4481, -64396, -100000000, -26611527],
    ],
    [
        [111, 96, 56],
        [28002, -3111, -97749, -1308, -98333, -1553, -23056, -100000000, -21954409],
    ],
    [[112, 96, 55], [-194932, 679, -119291, -1563, -101948, -1690, -25224, 100000000]],
]


def contained(x):
    a, b, c = desc(x)
    n = a + b + c
    return (n - 90 <= c <= 22) or (a <= 40 and b <= 36 and c >= n - 76)


@lru_cache(None)
def choices(a, b):
    return {i for i in range(46) if valid((a, b, i))}


def matrices(t, bad):
    a, b, c = t
    for x in all_triples(a, 45):
        if not contained(x):
            continue
        for y0 in all_triples(b, 45):
            for y in ([y0, y0[::-1]] if y0[0] > y0[1] > y0[2] else [y0]):
                S = [
                    set.intersection(
                        *(choices(x[i], y[(-i - j) % 3]) for i in range(3))
                    )
                    for j in range(3)
                ]
                for r in S[0]:
                    for s in S[1]:
                        if c - r - s not in S[2]:
                            continue
                        z = (r, s, c - r - s)
                        if all(
                            desc(
                                x[i] + y[(i + j) % 3] + z[(i - j) % 3] for i in range(3)
                            )
                            not in bad
                            for j in range(3)
                        ):
                            yield x, y, z


def high_profile(t, w, bad):
    a, b, c = t
    check(t not in critical(263) and a >= 104, "predpostavka")
    check(len(w) in (8, 9) and all(type(v) == int for v in w), "cela cena")
    maximum = None
    n = 0
    for x, y, z in matrices(t, bad):
        small = min(x)
        mix = sum(u * v for u, v in zip(x, cross(y, z)))
        vector = (
            *rowinfo(x)[0],
            *rowinfo(y)[0],
            *rowinfo(z)[0],
            364 * mix - 121 * a * b * c,
            364 * (small <= 22) - 56,
            364 * max(0, 22 - small) - 11 * (112 - a),
        )
        score = sum(w[i] * vector[i] for i in range(len(w)))
        check(score < 0, (t, x, y, z, score))
        if maximum is None or score > maximum:
            maximum = score
        n += 1
    check(n > 0, "prazna veja")
    print(t, n, maximum, flush=True)


def verify():
    bad = {q for q in critical(263) if q[0] > 101}
    check(
        [tuple(t) for t, w in CERT] == [(a, 96, 167 - a) for a in range(108, 113)],
        "pokritje",
    )
    for t, w in CERT:
        high_profile(tuple(t), w, bad)
    print("Visoki OK")
    return {tuple(t) for t, w in CERT}


if __name__ == "__main__":
    verify()
