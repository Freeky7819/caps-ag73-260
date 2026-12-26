"""Skupna cena treh vrst pogledov pri G. Dokaz in vhodi v PRVI_G.md."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
import prvi_l as l
from prvi_l import G, H, L, old, P, U, SWAP, check, desc, dot, vh
from overi_i import all_triples

CERT = json.loads(Path(__file__).with_name("prvi_g.json").read_text(encoding="utf-8"))
TYPES = ((G, "DD"), (G, "DB"), (H, "DD"))
MARKS = ((None, 0, 1), (None, 2, 3), (None, None, 4))
B196 = {
    p
    for p in all_triples(262, 112)
    if p[0] >= 102
    and p[1]
    >= {
        102: 98,
        103: 97,
        104: 95,
        105: 94,
        106: 94,
        107: 92,
        108: 86,
        109: 85,
        110: 83,
        111: 83,
        112: 85,
    }[p[0]]
}


def matrix():
    q = [[0] * 5 for _ in range(5)]
    for w, f in CERT["gram"]:
        check(
            type(w) == int
            and w >= 0
            and len(f) == 5
            and all(type(a) == int for a in f),
            "kvadrat",
        )
        for i, j in product(range(5), repeat=2):
            q[i][j] += w * f[i] * f[j]
    return q


Q = matrix()


def validate():
    check(len(B196) == 196 and old.EXCL <= B196, "prepovedi")
    check(
        CERT["classes"] == [[list(t), m] for t, m in TYPES] and CERT["center"] is None,
        "vrste",
    )
    check(len(CERT["local"]) == 3, "lokalne cene")
    for g, (t, mode) in enumerate(TYPES):
        cert = CERT["local"][g]
        check(all(j != 61 for j, w in cert[0]), "W je nadomeščen s skupno ceno")
        lo = [l.bound(t, cert, s) for s in (0, 1)]
        check(lo == CERT["bounds"][g], "spodnji meji")
        print(t, mode, "spodnji meji 9x", lo, flush=True)


def far101(x):
    a, b, c = desc(x)
    return b <= 41 and (a <= 42 or b <= 39)


def modes(t, rows):
    x, y, z = rows
    if t == H:
        if desc(x)[1] <= 41 and desc(y)[1] <= 41:
            yield 2
        return
    if not far101(x):
        return
    a, b, c = desc(y)
    if b <= 41:
        yield 0
    if 8 <= c <= 23 or (a <= 41 and b <= 37 and c >= 22):
        yield 1


def price(g, rows):
    """Dvakratnik lokalnega dela. Pri H seštejemo obe ureditvi."""
    cost, table, amp, _ = CERT["local"][g]
    x, y, z = rows
    if g == 2:
        v = old.charges(rows)
        i = old.bin_index(rows)
        j = old.bin_index((y, x, z))
        p = table[i] + table[j] + sum(w * (v[k] + v[SWAP[k]]) for k, w in cost)
        orders = ((i, (0, 1, 2)), (j, (1, 0, 2)))
    else:
        i, v = l.data(G, rows)
        a, b, c = desc(y)
        v.extend(
            (
                1 - 364 * (max(x) >= 41),
                1 - 364 * (a >= 42),
                0,
                0,
                1 - 364 * (a == b == 41),
            )
        )
        if g == 1:
            v[60] = 364 * (c <= 23) - 56
            v[63] = 364 * max(0, 23 - c) - 11 * 14
        p = 2 * (table[i] + sum(w * v[k] for k, w in cost))
        orders = ((i, (0, 1, 2)),) * 2
    en = [vh(r)[0] for r in rows]
    for b, order in orders:
        for k, w in amp:
            if not dot(U[b % 27], P[k // 3]):
                p += w * en[order[k % 3]]
    return p


def diag(g):
    t = TYPES[g][0]
    return 2 * sum(
        Q[a][b] * t[i] * (262 * (i == j) - t[j])
        for i, a in enumerate(MARKS[g])
        if a is not None
        for j, b in enumerate(MARKS[g])
        if b is not None
    )


DIAG = [diag(g) for g in range(3)]


def pair(A, g, B, h):
    """Skupni člen obeh vrstnih redov različnih smeri."""
    t = TYPES[g][0]
    u = TYPES[h][0]
    value = 0
    for i, a in enumerate(MARKS[g]):
        if a is None:
            continue
        for j, b in enumerate(MARKS[h]):
            if b is None or not Q[a][b]:
                continue
            # A in B hranita indekse prvotnih celic in njihove velikosti.
            common = A[i].keys() & B[j].keys()
            check(len(common) == 1, "stik dveh premic")
            k = next(iter(common))
            value += Q[a][b] * (262 * A[i][k] - t[i] * u[j])
    return 4 * 364 * value


def marked(t, rows):
    """Vsaka vrnjena smer vsebuje svojo mrežo in indekse devetih celic."""
    M = []
    for k in range(3):
        q = tuple(
            (rows[0][i], rows[1][(i + k) % 3], rows[2][(i - k) % 3]) for i in range(3)
        )
        sums = tuple(map(sum, q))
        p = desc(sums)
        if p in B196:
            return None
        if p == L and not far101(q[sums.index(101)]):
            return None
        if p != G and p != H:
            continue
        check(p <= t, "vrstni red")
        order = sorted(range(3), key=sums.__getitem__, reverse=True)
        other = tuple(q[i] for i in order)
        ids = tuple({3 * r + (i + r * k) % 3: q[i][r] for r in range(3)} for i in order)
        M.append((p, other, ids))
    return M


def scan(t):
    counts = Counter()
    peaks = {}
    grids = 0
    for rows in old.grids(
        t,
        rule=lambda q: sum(q) < 102 or sum(q) <= 112 and old.contained(q),
        exceptions={L},
    ):
        gs = tuple(modes(t, rows))
        if not gs:
            continue
        more = marked(t, rows)
        if more is None:
            continue
        if not more:
            grids += 1
            for g in gs:
                val = price(g, rows) + DIAG[g]
                check(val < 0, (rows, g, val))
                key = (g,)
                counts[key] += 1
                peaks[key] = max(peaks.get(key, val), val)
            continue
        choices = [gs] + [tuple(modes(p, r)) for p, r, a in more]
        if not all(choices):
            continue
        grids += 1
        views = [
            (
                t,
                rows,
                tuple(
                    {3 * i + j: x for j, x in enumerate(r)} for i, r in enumerate(rows)
                ),
            )
        ] + more
        values = [
            {g: price(g, r) + DIAG[g] for g in c}
            for c, (p, r, a) in zip(choices, views)
        ]
        for labels in product(*choices):
            val = sum(v[g] for v, g in zip(values, labels))
            for i, g in enumerate(labels):
                for j in range(i):
                    val += pair(views[i][2], g, views[j][2], labels[j])
            check(val < 0, (rows, labels, val))
            key = tuple(sorted(labels))
            counts[key] += 1
            peaks[key] = max(peaks.get(key, val), val)
    print("Začetek", t, "mrež", grids, "oznak", sum(counts.values()))
    for key in sorted(counts):
        print(key, counts[key], peaks[key])
    expect = (3020755, 2726774, 172348) if t == G else (3016508, 0, 19669)
    a = counts[0,] if t == G else counts[2,]
    check(
        (a, counts[1,], sum(counts.values()) - a - counts[1,]) == expect,
        "število oznak",
    )
    print("Najvišja cena", max(peaks.values()), flush=True)


def main(parts):
    old.validate()
    old.verify()
    old.prepare()
    validate()
    for part in parts or ["G", "H"]:
        scan({"G": G, "H": H}[part])
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
