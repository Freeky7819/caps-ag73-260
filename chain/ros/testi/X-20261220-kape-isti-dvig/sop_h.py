"""Nujna odvisnost treh form na neki hiperravnini pri vsaj enem pogledu H-DD."""

from collections import Counter
from itertools import product
from overi_i import grids, check, desc, vh
from rob262 import H, validate
from popolni import verify
from visoki import contained
from rang_h import charges, bin_index, projective, dot, signatures
from izotropne import energy, prepare

P = projective(3)
U = list(product(range(3), repeat=3))
SWAP = list(range(64))
SWAP[8:25], SWAP[25:42] = SWAP[25:42], SWAP[8:25]
SWAP[59], SWAP[60] = 60, 59
SWAP[62], SWAP[63] = 63, 62
COST, TABLE, AMP, DUAL = [
    [
        [0, -5594196],
        [1, -105705],
        [2, -5594196],
        [3, -105705],
        [4, -3179499],
        [5, -40486],
        [6, -970975],
        [7, -2596275085],
        [25, 1710824],
        [30, 129453],
        [35, 823532],
        [47, 4405087],
        [52, 668619],
        [60, 1232346365],
        [61, 118624],
        [63, 377073172],
    ],
    [
        -326122629571,
        -324771583777,
        -321292210040,
        -323717250411,
        -322686163988,
        -321392755293,
        -323754749016,
        -321710760769,
        -321910011244,
        -303941425042,
        -302406513513,
        -298961261485,
        -302217383429,
        -301002431270,
        -301182416323,
        -301194577241,
        -300405995297,
        -300639367481,
        -317353954706,
        -315199202554,
        -313009356829,
        -314569608300,
        -314174087557,
        -314170206874,
        -313925769359,
        -312517346791,
        -312566853240,
        620068009083,
        620809600846,
        625228601058,
        622672299283,
        623354203000,
        623233444437,
        623360555282,
        622701567091,
        623981388483,
        643047142576,
        643772531157,
        645885060461,
        643001445410,
        643452231039,
        644832762386,
        642929356947,
        645847011486,
        645035276876,
        629920123084,
        628993003090,
        633175378499,
        629476996928,
        632083034800,
        631940566340,
        632089409350,
        633569470220,
        631019820897,
    ],
    [[1, 962820], [2, 6014152], [4, 25666547], [12, 84201119], [14, 5291677]],
    [[1, 7197450449], [5, 7197450449], [13, 4520389875]],
]


def types(dim):
    v = projective(dim)
    out = {}
    for r in range(dim + 1):
        for t in range(1 + int(r > 0)):
            values = [(sum(x * x for x in a[:r]) + t * a[r - 1] ** 2) % 3 for a in v]
            h = tuple(values.count(i) for i in range(3))
            check(h not in out, "tip")
            out[h] = (r, t)
    return out


def lower(COST=COST, TABLE=TABLE, AMP=AMP, DUAL=DUAL, case=None):
    check(len(TABLE) == 54 and all(type(x) == int for x in TABLE), "tabela")
    for w, n, eq in ((COST, 64, 8), (AMP, 39, 0), (DUAL, 104, 0)):
        check(
            all(
                type(i) == type(x) == int and 0 <= i < n and (i < eq or x >= 0)
                for i, x in w
            ),
            "koeficienti",
        )
    lines = sorted(tuple(j for j, p in enumerate(P) if dot(c, p) == 0) for c in P)
    orig, kern = types(6), types(5)
    total = -4 * (243 * sum(TABLE[:27]) + 121 * sum(TABLE[27:]))
    for j, c in enumerate(P):
        F = [0] * 6
        for i, u in enumerate(U):
            q = dot(c, u)
            F[q] += TABLE[i]
            F[q + 3] += TABLE[i + 27]
        costs = []
        for r, v in signatures(1):
            h = tuple(a + b for a, b in zip(v[:3], v[3:]))
            s, t = orig[h]
            d, _ = kern[v[3:]]
            check(s == r, "rang")
            if case is None:
                if r < 2 or d == 0:
                    continue
            elif case != "center" and c == (1, 1, 1):
                # R = Qx + Qy + Qz + S². Zunaj jedra S prištejemo 1.
                shifted = tuple(v[(i - 1) % 3] + v[i + 3] for i in range(3))
                if list(orig[shifted]) not in case:
                    continue
            u = sum(a * b for a, b in zip(v, F))
            for k, w in AMP:
                if k // 3 == j:
                    u += 9 * w * energy(s, t, H[k % 3], h[0])
            for k, w in DUAL:
                L = lines[k // 8]
                rank = d if (k // 4) % 2 else r
                u -= 9 * w * rank * (int(j in L) - 3 * int(j == L[k % 4]))
            costs.append(u)
        total += min(costs)
    check(total >= 0, "vsota")
    return total


def views(rows):
    x, y, z = rows
    yield rows
    for k in range(3):
        q = [(x[i], y[(i + k) % 3], z[(i - k) % 3]) for i in range(3)]
        if desc(map(sum, q)) == H:
            yield tuple(sorted(q, key=sum, reverse=True))


def overlap(rows):
    x, y, z = rows
    w = 62 * (262 - 62)
    for k in range(3):
        p = [x[i] + y[(i + k) % 3] + z[(i - k) % 3] for i in range(3)]
        if desc(p) == H:
            w += 364 * (262 * z[(p.index(62) - k) % 3] - 62 * 62)
    return w


def price(rows):
    v = charges(rows)
    v[61] = overlap(rows)
    e = [vh(r)[0] for r in rows]
    x, y, z = rows
    a, b = bin_index(rows), bin_index((y, x, z))
    score = TABLE[a] + TABLE[b] + sum(w * (v[i] + v[SWAP[i]]) for i, w in COST)
    for j, m in ((a, (0, 1, 2)), (b, (1, 0, 2))):
        for k, w in AMP:
            if dot(U[j % 27], P[k // 3]) == 0:
                score += w * e[m[k % 3]]
    return score


def main():
    validate()
    verify()
    prepare()
    print("Spodnja meja 9x", lower(), flush=True)
    count = Counter()
    peak = {}
    for rows in grids(
        H,
        rule=lambda q: sum(q) < 103 or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        if any(desc(r)[1] > 41 for r in rows[:2]):
            continue
        L = list(views(rows))
        if any(desc(r)[1] > 41 for X in L[1:] for r in X[:2]):
            continue
        n = len(L)
        score = sum(price(X) for X in L)
        check(score < 0, (rows, score))
        count[n] += 1
        peak[n] = max(peak.get(n, score), score)
    check(sum(count.values()) == 3730406, "mreže")
    for k in sorted(count):
        print(k, "pogledov H", count[k], "največ", peak[k])
    print("OK")


if __name__ == "__main__":
    main()
