"""Odločilni primer F. Vsi pogledi F na isti šop se seštejejo."""

from collections import Counter
from overi_i import grids, check, rowinfo, desc, cross, quadratics
from overi_h import observables, fibers
from f_blizu import F, rule101
from visoki import verify, contained
from popolni import verify as complete

WEIGHTS = [
    [0, -1004350],
    [1, -20677],
    [2, -689566],
    [3, -12622],
    [4, -349819],
    [5, -4464],
    [6, -132737],
    [7, 125346],
    [8, 199102],
    [31, 5335],
    [42, 123864],
    [43, 2095],
    [48, 9631],
    [49, 2240],
    [54, 685],
    [59, 100000000],
    [60, 61092888],
    [61, 25118],
    [70, 432151],
    [73, 78960],
    [74, 218274],
    [76, 460136],
    [78, 168331],
]


def permitted(G):
    x, y, z = G
    return rule101(x) and desc(y)[1] <= 41


def pencil(G, forbidden):
    x, y, z = G
    if not permitted(G):
        return []
    views = [G]
    for j in range(3):
        other = sorted(
            ((x[i], y[(i + j) % 3], z[(i - j) % 3]) for i in range(3)),
            key=sum,
            reverse=True,
        )
        typ = tuple(map(sum, other))
        if typ in forbidden:
            return []
        if typ == F:
            if not permitted(other):
                return []
            views.append(other)
    return views


def variance(G):
    x, y, z = G
    W = 62 * 201
    for j in range(3):
        p = [x[i] + y[(i + j) % 3] + z[(i - j) % 3] for i in range(3)]
        if desc(p) == F:
            W += 364 * (263 * z[(p.index(62) - j) % 3] - 62 * 62)
    return W


def vector(G):
    x, y, z = G
    a, b, c = (x[2] - x[1]) % 3, (y[1] - y[2]) % 3, (z[2] - z[1]) % 3
    d = (a + b + c) % 3
    yz = cross(y, z)
    core = [
        *rowinfo(x)[0],
        *rowinfo(y)[0],
        *rowinfo(z)[0],
        364 * sum(i * j for i, j in zip(x, yz)) - 121 * 101 * 100 * 62,
        364 * (d == 0) - 121,
    ]
    for row, pairs, n, bc, small, center in [
        (x, yz, 101, 100 * 62, 62, a),
        (y, cross(z, x), 100, 101 * 62, 62, b),
        (z, cross(x, y), 62, 101 * 100, 100, c),
    ]:
        for i, h, value in observables(row, center, d):
            J = 364 * pairs[i] - 121 * bc
            core.extend(
                (h, value, J, (n // 2) * (243 - h) - value, small * (243 - h) - J)
            )
        core.extend(fibers(row, d))
    core.extend((1 - 364 * (max(x) >= 41), 1 - 364 * (max(y) >= 42), variance(G)))
    X, Y, Z = 101 - x[a], 100 - y[b], 62 - z[c]
    for r in range(1, 27):
        core.append(486 - 364 * ((r // 9 * X + (r // 3 % 3) * Y + (r % 3) * Z) % 3))
    return core


def main():
    complete()
    forbidden = verify()
    check(max(a + 2 * b for _, a, b in quadratics()) == 486, "kvadratne forme")
    check(
        all(
            type(i) == type(w) == int and 0 <= i < 88 and (i < 7 or w >= 0)
            for i, w in WEIGHTS
        ),
        "uteži",
    )
    count = Counter()
    peak = None
    n = 0
    for G in grids(F, rule=lambda q: sum(q) <= 102 or (sum(q) <= 112 and contained(q))):
        n += 1
        views = pencil(G, forbidden)
        if not views:
            continue
        score = 0
        for other in views:
            v = vector(other)
            score += sum(w * v[i] for i, w in WEIGHTS)
        check(score < 0, (views, score))
        count[len(views)] += 1
        if peak is None or score > peak:
            peak = score
    check(count, "prazno")
    print("F, osnovne mreže, po pogojih", n, sum(count.values()))
    print("Pogledi F in število mrež", sorted(count.items()))
    print("Največja cena", peak)
    print("OK")


if __name__ == "__main__":
    main()
