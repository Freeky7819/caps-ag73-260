"""Nujne smeri v oddaljeni 101-kapi. Neposredni pregled iz STO_ENA_NIVOJI.md."""

from itertools import product, permutations
from math import comb, prod
import json
from pathlib import Path

F = range(3)
P, Q, R = (40, 40, 21), (40, 39, 22), (40, 38, 23)
TYPES = (P, Q, R)
NORMALS = tuple(product(F, repeat=3))[1:]
CERT = json.loads(
    Path(__file__).with_name("nivoji101.json").read_text(encoding="utf-8")
)


def check(cond, label):
    if not cond:
        raise ValueError(label)


def decreasing(n, limit):
    return [
        (a, b, n - a - b)
        for a in range(limit + 1)
        for b in range(a + 1)
        if 0 <= n - a - b <= b
    ]


ALLOWED = {t for t in decreasing(101, 45) if t[1] <= 41 and (t[0] <= 42 or t[1] <= 39)}


def moments(t, d):
    a, b, c = t
    n = a + b + c
    L = (3**d - 1) // 2
    return (
        L * (a * a + b * b + c * c - a * b - b * c - a * c) - n * (3**d - n) // 2,
        L * (3 * a - n) * (3 * b - n) * (3 * c - n) - n * (3**d - n * n),
    )


def bound(d):
    # Diagonalna oblika z a enicami, b dvojkami, ostalo je jedro.
    return max(
        3 ** (d - a - b)
        * sum((sum(x[:a]) - sum(x[a:])) % 3 for x in product((0, 1, 1), repeat=a + b))
        // 2
        for a in range(d + 1)
        for b in range(d + 1 - a)
    )


def initial():
    check(len(ALLOWED) == 98 and bound(5) == 162 and bound(4) == 54, "vhodi")
    peaks = []
    rank = []
    for t in ALLOWED:
        U, V = moments(t, 6)
        g = t[2 * (t[1] - t[2]) % 3]
        q = (101 - g) % 3
        high = 1 - 364 * (t[0] >= 41)
        inside = 364 * g - 121 * 101
        peaks.append(
            -30 * U - V + 9720 * high + 54 * inside - 2268 * 364 * (t in TYPES)
        )
        if q != 2:
            rank.append(
                -4256 * U
                - 134 * V
                - 10352 * (364 * (q == 0) - 121)
                + 1149068 * high
                + 2415 * inside
            )
    check(max(peaks) == -17010 and max(rank) < 0, "profili")
    print(
        "Smeri",
        len(peaks),
        "največ",
        max(peaks),
        "rang 1 z enico",
        len(rank),
        max(rank),
    )


def grids(t):
    xs = decreasing(t[0], 20)
    ys = [
        p
        for y in decreasing(t[1], 20)
        for p in ([y, y[::-1]] if y[0] > y[1] > y[2] else [y])
    ]
    zs = [p for z in decreasing(t[2], 20) for p in sorted(set(permutations(z)))]
    for x, y, z in product(xs, ys, zs):
        large = pq = r = 0
        for k in F:
            u = tuple(
                sorted(
                    (x[j] + y[(j + k) % 3] + z[(j - k) % 3] for j in F), reverse=True
                )
            )
            if u not in ALLOWED:
                break
            large += u[0] >= 41
            if large > 1:
                break
            pq += u in (P, Q)
            r += u == R
        else:
            yield (x, y, z), large, 121 * pq + (t != R), 121 * (pq + r) + 1


def common(t, B, large):
    v = [c for row in B for c in moments(row, 5)]
    v.append(
        363
        * sum(B[0][i] * B[1][j] * B[2][(-i - j) % 3] for i, j in product(F, repeat=2))
        - 120 * prod(t)
    )
    d = [(x[1] - x[2]) % 3 for x in B]
    p = [(x * n) % 3 for x, n in zip(d, t)]
    c = 2 * (t[1] - t[2]) % 3
    if t == R:
        s = sum(p) % 3
        k = 1
    else:
        p[c] = -sum(p) % 3
        s = d[c]
        k = 2
    check((p[c] + k * s - 2 * sum(d)) % 3 == 0, "težišče")
    v.extend((0, 0, 121 * (s == 0) - 40, 1 - 121 * large, 0))
    q = []
    for i, n in enumerate(t):
        y, z = B[(i + 1) % 3], B[(i + 2) % 3]
        q.append((n - B[i][p[i]]) % 3)
        for j in F:
            u = (p[i] + j * s) % 3
            a = B[i][u]
            f = 121 * a - 40 * n
            sec = 363 * comb(a, 2) - 39 * comb(n, 2) - (n - 1) * f
            cross = 121 * sum(y[h] * z[(-u - h) % 3] for h in F) - 40 * sum(y) * sum(z)
            v.extend((f, sec, cross))
    g = 12 + 9 * c + 3 * k
    v[7] = v[g]
    v[8] = v[g + 1] + v[g + 2]
    for i, j in product(F, repeat=2):
        u = (-i - j - (t == R)) % 3
        v.append(162 - v[12 + 3 * i] - v[21 + 3 * j] - v[30 + 3 * u])
    w = [(a * q[0] + b * q[1] + h * q[2]) % 3 for a, b, h in NORMALS]
    v.extend(162 - 121 * ((r + u * s * s) % 3) for u in F for r in w)
    v.extend(54 - 121 * r * (s == 0) for r in w)
    check(len(v) == 152, "vektor")
    return v, s


def verify(i):
    t = TYPES[i]
    tasks = [
        (str(i) + str(o) + str(s), o, s, 19 if o else 12)
        for o, s in product(range(2), repeat=2)
    ]
    if t == R:
        tasks.append(("PQ", 1, -1, 8))
    ws = {}
    for key, o, s, limit in tasks:
        w = list((int(k), z) for k, z in CERT[key][0].items())
        check(
            all(
                type(z) == int
                and 0 <= k < (152 if s == 1 else 126)
                and (k < 8 or k == 8 and o or k == 9 and s == 1 or z >= 0)
                and (k != 8 or o)
                and (k != 9 or s != 0)
                for k, z in w
            ),
            key,
        )
        ws[key] = w
    totals = {key: [0, None] for key in ws}
    for B, b, pq, all3 in grids(t):
        v, d = common(t, B, b)
        f = v[7]
        for key, o, s, limit in tasks:
            if s == 0 and d:
                continue
            v[7] = f - 81 * o
            v[11] = limit - (pq if s == -1 else all3)
            val = sum(z * v[k] for k, z in ws[key])
            check(val < 0, (key, B, val))
            n, h = totals[key]
            totals[key] = [n + 1, val if h is None else max(h, val)]
    for key, o, s, lim in tasks:
        check(totals[key] == CERT[key][1:] and totals[key][0] > 0, (key, totals[key]))
        print(
            key,
            t,
            "O",
            o,
            "S",
            s,
            "mreže",
            totals[key][0],
            "največ",
            totals[key][1],
            flush=True,
        )


if __name__ == "__main__":
    initial()
    for i in F:
        verify(i)
    print("OK")
