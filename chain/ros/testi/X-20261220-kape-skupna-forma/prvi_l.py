"""Skupna cena za S=0 in S≠0. Primeri L in H iz PRVI_L.md."""

from collections import Counter
import sys
import prvi_h as old
from prvi_h import H, U, P, SWAP, check, contained, desc, dot, grids, transverse, vh
from overi_i import rowinfo, cross, critical
from rob262 import three, fibers
from sop_h import types, energy, signatures

E, F, G, L = (101, 101, 60), (101, 100, 61), (101, 99, 62), (101, 98, 63)
CL = [
    [
        [0, -1182042],
        [1, -23469],
        [2, -704640],
        [3, -9926],
        [4, -728184],
        [5, -9576],
        [6, -193156],
        [8, 211662],
        [13, 18852],
        [18, 51278],
        [23, 10680],
        [25, 4386],
        [26, 297],
        [30, 3459],
        [35, 92162],
        [43, 1756],
        [48, 19061],
        [49, 2559],
        [51, 2323],
        [56, 237],
        [59, 144567560],
    ],
    [
        304027721,
        154512873,
        211408223,
        -812539,
        -150327387,
        -57707889,
        133745517,
        19954817,
        76850167,
        76850167,
        133745517,
        19954817,
        211408223,
        304027721,
        154512873,
        -57707889,
        -812539,
        -150327387,
        -150327387,
        -57707889,
        -812539,
        19954817,
        76850167,
        133745517,
        154512873,
        211408223,
        304027721,
        819625473,
        -14826759,
        251848418,
        349877866,
        -255230057,
        83202690,
        319528576,
        15522532,
        282197708,
        205749605,
        472424782,
        -60925571,
        175400314,
        743177370,
        138069447,
        236098896,
        273429763,
        -331678160,
        -408126263,
        159650793,
        426325969,
        91970635,
        129301502,
        395976679,
        61621344,
        328296521,
        666729267,
    ],
    [],
    [],
]
CH = [
    [
        [0, -770095],
        [1, -14568],
        [2, -770095],
        [3, -14568],
        [4, -404937],
        [5, -5016],
        [6, -130922],
        [25, 181735],
        [30, 80517],
        [35, 56362],
        [47, 507060],
        [52, 53124],
        [60, 190367370],
        [61, 15365],
        [63, 59361651],
    ],
    [
        -1621592943,
        -1436225630,
        -1231009257,
        -1579793497,
        -1394426183,
        -1314608150,
        -1663392390,
        -1352626737,
        -1272808704,
        1366908247,
        1552275560,
        1757491933,
        1408707693,
        1594075007,
        1673893040,
        1325108800,
        1635874453,
        1715692486,
        -79859163,
        105508151,
        310724523,
        -38059716,
        147307597,
        227125630,
        -121658609,
        189107044,
        268925077,
        -1515165037,
        -1418015438,
        -1152655147,
        -1598763929,
        -1376215992,
        -1110855701,
        -1556964483,
        -1459814884,
        -1069056255,
        1454246723,
        1551396321,
        1816756612,
        1370647830,
        1593195768,
        1858556058,
        1412447276,
        1509596875,
        1900355505,
        13842457,
        110992055,
        376352346,
        -69756436,
        152791502,
        418151793,
        -27956990,
        69192609,
        459951239,
    ],
    [[2, 3146666], [12, 17325700], [14, 4453123]],
    [],
]
B3 = old.EXCL
EXTRA = (107, 96, 59)


def bound(t, cert, s):
    cost, z, amp, dual = cert
    check(not dual and len(z) == 54 and all(type(x) == int for x in z), "tabela")
    for w, n, eq in ((cost, 64, 7), (amp, 39, 0)):
        check(
            all(
                type(i) == type(x) == int and 0 <= i < n and (i < eq or x >= 0)
                for i, x in w
            ),
            "uteži",
        )
    orig = types(6)
    total = -4 * ((243 if s else 0) * sum(z[:27]) + (121 if s else 364) * sum(z[27:]))
    for i, c in enumerate(P):
        vals = [0] * 6
        for j, u in enumerate(U):
            q = dot(c, u)
            vals[q] += z[j]
            vals[q + 3] += z[27 + j]
        prices = []
        for r, v in signatures(s):
            h = tuple(a + b for a, b in zip(v[:3], v[3:]))
            check(orig[h][0] == r, "rang")
            price = sum(a * b for a, b in zip(vals, v))
            for k, w in amp:
                if k // 3 == i:
                    price += 9 * w * energy(*orig[h], t[k % 3], h[0])
            prices.append(price)
        total += min(prices)
    check(total >= 0, ("spodnja meja", t, s, total))
    return total


def data(t, rows):
    x, y, z = rows
    a, b, c = t
    pairs = cross(y, z)
    v = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, pairs)) - 121 * a * b * c,
    ]
    p = [n * (r[1] - r[2]) % 3 for n, r in zip(t, rows)]
    d = sum(p) % 3
    for i, n in enumerate(t):
        if n % 3 == 0:
            check(sum(m % 3 == 0 for m in t) == 1, "vsota kot vektor")
            p[i] = (-p[(i + 1) % 3] - p[(i - 1) % 3]) % 3
            d = (rows[i][1] - rows[i][2]) % 3
    v.append(364 * (d == 0) - 121)
    j = int(d == 0)
    for i, (r, n, k) in enumerate(zip(rows, t, p)):
        j = 3 * j + (n - r[k]) % 3
        v.extend(
            three(
                r,
                n,
                t[(i + 1) % 3],
                t[(i - 1) % 3],
                k,
                d,
                pairs if i == 0 else cross(rows[(i + 1) % 3], rows[(i - 1) % 3]),
            )
        )
        v.extend(fibers(r, d))
    return j, v


def price_l(rows):
    j, v = data(L, rows)
    v.append(1 - 364 * (max(rows[0]) >= 41))
    return CL[1][j] + sum(v[i] * w for i, w in CL[0])


def price_h(rows):
    cost, z, amp, _ = CH
    x, y, t = rows
    a = old.bin_index(rows)
    b = old.bin_index((y, x, t))
    v = old.charges(rows)
    v[61] = old.overlap(rows)
    value = z[a] + z[b] + sum(w * (v[i] + v[SWAP[i]]) for i, w in cost)
    e = [vh(r)[0] for r in rows]
    for j, m in ((a, (0, 1, 2)), (b, (1, 0, 2))):
        for k, w in amp:
            if not dot(U[j % 27], P[k // 3]):
                value += w * e[m[k % 3]]
    return value


def scan(t):
    cert = CL if t == L else CH
    if t == L:
        check(not CL[2] and all(i < 60 for i, w in CL[0]), "cena L")
    print("Smer", t, "spodnji meji 9x", [bound(t, cert, s) for s in (0, 1)], flush=True)
    count = Counter()
    peaks = {}
    exc = 0
    for rows in grids(
        t, rule=lambda q: sum(q) < 103 or sum(q) <= 112 and contained(q), exceptions={L}
    ):
        if t == L:
            a, b, c = desc(rows[0])
            if b > 41 or (a >= 43 and b >= 40):
                continue
        elif any(desc(r)[1] > 41 for r in rows[:2]):
            continue
        other = set(transverse(rows))
        if other & B3 or t == L and H in other:
            continue
        if t == H:
            allh = list(old.views(rows))
            if any(desc(r)[1] > 41 for X in allh[1:] for r in X[:2]):
                continue
            n = len(allh)
            score = sum(price_h(x) for x in allh)
        else:
            n = 1
            score = price_l(rows)
        count[n] += 1
        if score >= 0:
            check(t == H and EXTRA in other, (rows, score))
            exc += 1
        else:
            peaks[n] = max(peaks.get(n, score), score)
    print("Mreže po številu upoštevanih pogledov", sorted(count.items()))
    print(
        "Vse mreže",
        sum(count.values()),
        "najvišje negativne cene",
        sorted(peaks.items()),
    )
    print("Nenegativna cena ob profilu", EXTRA, exc, flush=True)
    check(
        (sum(count.values()), exc) == ((3774659, 0) if t == L else (3758054, 10)),
        "število",
    )


def main(parts):
    old.validate()
    old.verify()
    old.prepare()
    check(len(critical(262)) == 133 and (108, 96, 58) in critical(262), "seznam")
    for name in parts or ["L", "H"]:
        scan({"L": L, "H": H}[name])
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
