"""Skupna preverba vseh rangov pri H-DD in ničelni vsoti težišč."""

from itertools import product
from overi_i import grids, check, desc, vh
from rob262 import H, validate
from popolni import verify
from visoki import contained
from rang_h import charges, bin_index, projective, dot, signatures
from izotropne import energy, prepare

P = projective(3)
U = list(product(range(3), repeat=3))
CERT = [
    [
        [0, -1105035528],
        [1, -17814080],
        [2, -952454731],
        [3, -17814080],
        [4, -919894628],
        [5, -7175211],
        [6, -179995076],
        [18, 49264870],
        [23, 142489091],
        [35, 49264870],
        [41, 10091705],
        [52, 1443704699],
        [57, 284684906],
        [59, 100000000000],
        [60, 100000000000],
        [62, 39036776074],
        [63, 39036776074],
    ],
    [
        [0, -1151030987],
        [1, -17396992],
        [2, -1185621967],
        [3, -19354829],
        [4, -577619407],
        [5, -7754899],
        [6, -199320972],
        [23, 197569902],
        [35, 78163821],
        [40, 111530253],
        [52, 1516574628],
        [58, 125085574],
        [59, 97987438091],
        [60, 100000000000],
        [62, 46512091640],
        [63, 45334233269],
    ],
    [
        [0, -1197700000],
        [1, -18300000],
        [2, -1185400000],
        [3, -18300000],
        [4, -603000000],
        [5, -8800000],
        [6, -192300000],
        [19, 11500000],
        [20, 43300000],
        [22, 12200000],
        [23, 213700000],
        [36, 11500000],
        [37, 43300000],
        [39, 12200000],
        [40, 201500000],
        [52, 1438000000],
        [58, 73100000],
        [59, 100000000000],
        [60, 100000000000],
        [62, 47657400000],
        [63, 47657400000],
    ],
    [
        [0, -1094827128],
        [1, -18569620],
        [2, -1127729059],
        [3, -18569620],
        [4, -549414745],
        [5, -6854034],
        [6, -189588299],
        [18, 42705030],
        [23, 75389112],
        [35, 42705030],
        [40, 108291044],
        [52, 1420911515],
        [58, 118989839],
        [59, 100000000000],
        [60, 100000000000],
        [62, 47191412796],
        [63, 47191412796],
        [69, 23533573509],
        [78, 23533573509],
        [87, 1950418803],
    ],
    [
        [0, -1046156292],
        [1, -18111208],
        [2, -1077595560],
        [3, -17730716],
        [4, -524990364],
        [5, -6411495],
        [6, -181160100],
        [18, 130849406],
        [23, 56386145],
        [35, 274675322],
        [40, 103806070],
        [52, 1324149838],
        [58, 115318189],
        [59, 100000000000],
        [60, 96096145907],
        [62, 22183823665],
        [63, 39312691141],
        [68, 4253538452],
        [76, 6542809609],
        [78, 19335444415],
    ],
    [
        [0, -976049133],
        [1, -17479958],
        [2, -1005381528],
        [3, -17479958],
        [4, -489808639],
        [5, -6893661],
        [6, -169019830],
        [18, 279640734],
        [23, 40115378],
        [35, 279640734],
        [40, 69447774],
        [52, 1507829881],
        [58, 101434847],
        [59, 100000000000],
        [60, 100000000000],
        [62, 32945964731],
        [63, 25398127477],
    ],
    [
        [0, -1021211750],
        [1, -18082795],
        [2, -1051901380],
        [3, -18082795],
        [4, -512472498],
        [5, -7056458],
        [6, -176840520],
        [23, 43805404],
        [40, 74495034],
        [52, 1332065567],
        [58, 85016421],
        [59, 100000000000],
        [60, 100000000000],
        [62, 19771586456],
        [63, 19771586456],
        [68, 3327578266],
        [76, 3327578266],
    ],
    [
        [0, -1043081497],
        [1, -18221688],
        [2, -1074428360],
        [3, -18221688],
        [4, -523447346],
        [5, -6736039],
        [6, -180627646],
        [18, 229098521],
        [23, 52251796],
        [35, 229098521],
        [40, 83598659],
        [52, 1345071202],
        [58, 95433257],
        [59, 100000000000],
        [60, 100000000000],
        [62, 34936454476],
        [63, 40564964957],
        [76, 6688001257],
        [78, 12454175340],
    ],
    [
        [0, -954614003],
        [1, -17012969],
        [2, -983302226],
        [3, -17012969],
        [4, -479051894],
        [5, -6941781],
        [6, -165307966],
        [18, 515730167],
        [23, 42318888],
        [35, 515730167],
        [40, 71007111],
        [52, 1308685566],
        [58, 71783549],
        [59, 100000000000],
        [60, 100000000000],
        [62, 24987363938],
        [63, 17446725073],
    ],
    [
        [0, -981517612],
        [1, -17448597],
        [2, -1011014347],
        [3, -17448597],
        [4, -492552875],
        [5, -6561372],
        [6, -169966792],
        [18, 207940196],
        [23, 40444365],
        [35, 207940196],
        [40, 69941099],
        [52, 1403709601],
        [58, 83822305],
        [59, 100000000000],
        [60, 100000000000],
        [62, 37008721221],
        [63, 37008721221],
        [68, 5803870343],
        [76, 5803870343],
    ],
    [
        [0, -1033425295],
        [1, -17868966],
        [2, -1064481969],
        [3, -17868966],
        [4, -518601595],
        [5, -6965570],
        [6, -178955508],
        [18, 159355563],
        [23, 64915857],
        [35, 159355563],
        [40, 95972531],
        [52, 1413393241],
        [58, 110973671],
        [59, 100000000000],
        [60, 100000000000],
        [62, 38595880580],
        [63, 38595880580],
        [68, 4824822471],
        [69, 5395956108],
        [76, 4824822471],
        [78, 5395956108],
    ],
    [
        [0, -1131450384],
        [1, -18440130],
        [2, -1165452925],
        [3, -18440130],
        [4, -567793315],
        [5, -7442445],
        [6, -195930251],
        [18, 13008728],
        [23, 113627661],
        [35, 13008728],
        [40, 147630201],
        [52, 1459097044],
        [58, 131016479],
        [59, 100000000000],
        [60, 99786697751],
        [62, 23310183779],
        [63, 23147070295],
        [69, 17447440469],
        [78, 16939976295],
    ],
]


def grid_scores():
    validate()
    verify()
    for w in CERT:
        check(
            all(
                type(k) == type(a) == int
                and 0 <= k < 103
                and k != 61
                and (k < 7 or a >= 0)
                for k, a in w
            ),
            "predznaki",
        )
    # Zadnjih 39 uteži pripada trinajstim formam in po trem vrsticam.
    active = []
    for u in U:
        active.append(
            [
                [
                    (k if k < 64 else 64 + (k - 64) % 3, a)
                    for k, a in w
                    if k < 64 or dot(P[(k - 64) // 3], u) == 0
                ]
                for w in CERT
            ]
        )
    maxima = [[None] * len(CERT) for u in U]
    cnt = 0
    for rows in grids(
        H,
        rule=lambda q: sum(q) < 103 or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        if any(desc(r)[1] > 41 for r in rows[:2]):
            continue
        j = bin_index(rows) - 27
        if j < 0:
            continue
        cnt += 1
        z = charges(rows) + [vh(r)[0] for r in rows]
        m = maxima[j]
        for k, w in enumerate(active[j]):
            v = sum(z[i] * a for i, a in w)
            if m[k] is None or v > m[k]:
                m[k] = v
    check(
        cnt == 1243787 and all(all(x is not None for x in m) for m in maxima), "mreže"
    )
    print("Mreže", cnt, "cen", len(CERT), "razredov", len(U), flush=True)
    return list(zip(*maxima))


def types0():
    out = []
    for r in range(7):
        for t in range(1 + int(r > 0)):
            values = [
                (sum(x * x for x in v[:r]) + t * v[r - 1] ** 2) % 3
                for v in projective(6)
            ]
            h = tuple(values.count(i) for i in range(3))
            out.append((r, h, tuple(energy(r, t, n, h[0]) for n in H)))
    check(len(set(h for r, h, e in out)) == 13, "enoličnost tipov")
    return out


def inequalities(scores):
    types = types0()
    hist = [h for r, h, e in types]
    A = []
    # 9-kratnik števila smeri v razredu.
    for u in U:
        A.append([[h[dot(c, u)] - 112 for h in hist] for c in P])
    # Zamenjava prvih dveh slojev lahko zahteva še negacijo forme.
    swap = []
    for a, b, c in P:
        x = (b, a, c)
        m = next(v for v in x if v)
        i = P.index(tuple(m * y % 3 for y in x))
        swap.append((i, [hist.index((h[0], h[m], h[3 - m])) for h in hist]))
    for w, g in zip(CERT, scores):
        D = [[0, 0, 0] for c in P]
        for k, a in w:
            if k >= 64:
                D[(k - 64) // 3][(k - 64) % 3] += a
        T = [
            [
                sum(v * B[i][j] for v, B in zip(g, A[:27]))
                - 9 * sum(b * a for b, a in zip(D[i], e))
                for j, (r, h, e) in enumerate(types)
            ]
            for i in range(13)
        ]
        A.append(T)
        A.append([[T[i][j] for j in perm] for i, perm in swap])
    for n in P:
        L = [c for c in P if dot(n, c) == 0]
        check(len(L) == 4, "projektivna premica")
        for p in L:
            A.append(
                [[(int(c in L) - 3 * int(c == p)) * r for r, h, e in types] for c in P]
            )
    return [[tuple(B[i][j] for B in A) for j in range(13)] for i in range(13)], hist


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def groups(A, hist, j, t):
    # Q_j = t l^2. Za t=0 je l poljubna neničelna linearna forma.
    v = P[j]
    pos = v.index(1)
    out = []
    seen = [j]
    for p in P:
        if p[pos]:
            continue
        L = []
        for i, c in enumerate(P):
            b = c[pos]
            for a in (1, 2):
                if tuple((a * x + b * y) % 3 for x, y in zip(p, v)) == c:
                    L.append((i, a, b))
                    seen.append(i)
        check(len(L) == 3, "trojica")
        options = set()
        for r, q in signatures(1):
            ids = []
            for i, a, b in L:
                # Za odčitek l=0 prispeva q[3:], sicer q[:3].
                h = tuple(
                    q[3 + (a * d) % 3] + q[(a * (d - b * t)) % 3] for d in range(3)
                )
                ids.append((i, hist.index(h)))
            if t == 0 or all(k > 0 for i, k in ids):
                options.add(tuple(ids))
        vals = []
        for opt in sorted(options):
            vals.append(tuple(map(sum, zip(*(A[i][k] for i, k in opt)))))
        out.append(vals)
    check(sorted(seen) == list(range(13)), "pokritje")
    return out


def eliminate(options, base):
    # Od vsakega prispevka odštejemo njegov komponentni maksimum.
    # Kar po fiksiranih izbirah ostane, je zgornja meja v vsaki neenačbi.
    shifts = []
    for g in options:
        hi = tuple(map(max, zip(*g)))
        base = add(base, hi)
        shifts.append(
            [
                tuple((i, b - a) for i, (a, b) in enumerate(zip(x, hi)) if a < b)
                for x in g
            ]
        )
    visited = 0

    def search(left, upper):
        nonlocal visited
        visited += 1
        if min(upper) < 0:
            return
        check(left, "neizločena kombinacija tipov")
        pick = None
        for j in left:
            keep = []
            for loss in shifts[j]:
                if all(upper[i] >= v for i, v in loss):
                    keep.append(loss)
                if pick is not None and len(keep) >= len(branch):
                    break
            if not keep:
                return
            if pick is None or len(keep) < len(branch):
                pick, branch = j, keep
        rest = [j for j in left if j != pick]
        for loss in branch:
            nxt = list(upper)
            for i, v in loss:
                nxt[i] -= v
            search(rest, nxt)

    search(list(range(len(shifts))), base)
    return visited


def prove(scores):
    prepare()
    check(len(scores) == len(CERT) and all(len(g) == len(U) for g in scores), "cene")
    A, hist = inequalities(scores)
    for t in (0, 1, 2):
        n = sum(eliminate(groups(A, hist, j, t), A[j][t]) for j in range(13))
        print("Koeficient kvadrata", t, "vozlišča", n, flush=True)
    n = eliminate([s[3:] for s in A], (0,) * len(A[0][0]))
    print("Vsi rangi vsaj 2, vozlišča", n)
    print("OK")


if __name__ == "__main__":
    prove(grid_scores())
