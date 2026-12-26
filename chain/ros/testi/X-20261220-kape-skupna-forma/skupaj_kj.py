"""Skupni padec K in J pri 261 točkah. Glej SKUPAJ_KJ.md."""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kratek_rob import mixed, transverse, rule
from overi_i import all_triples, check, critical, desc, grids, rowinfo, cross
from visoki import contained

K = (99, 99, 63)
J = (100, 98, 63)
N = 261
EXCEPT = {(99, 98, 64), (101, 97, 63), (105, 96, 60)}
A, B, C = 15162, 5264, 2184
# Sedem momentov, cene za prvi in drugi sloj.
PRICES = {
    "KNN": (
        [-8663, -116, -9496, -113, -7657, -101, -1928],
        [823059, 18756, 38279],
        [1073516, 94123, 43388],
    ),
    "KND": (
        [-19556, -197, -18619, -274, -18412, -247, -4507],
        [2427923, 296937, 93448],
        [998066, 843135],
    ),
    "JNA": (
        [-28020, -327, -21194, -286, -21882, -294, -5466],
        [4641270, 312214, 198442],
        [],
    ),
    "KDD": (
        [-531649, -9086, -531649, -9086, -439275, -6778, -115043],
        [36481659, 45473399],
        [36481659, 45473399],
    ),
    "JDA": (
        [-96015, -1845, -95414, -1373, -75999, -1171, -21112],
        [10207735, 6793437],
        [],
    ),
}
# T kot kombinacija treh vsot, nato uteži za L−121 in ker(X,T),ker(Y,T),ker(Z,T).
KERNEL = {
    "KNN": [
        ["001", 0, 77, 61, 0],
        ["010", 11218, 0, 0, 0],
        ["100", 12275, 0, 0, 0],
        ["101", 2841, 0, 67, 0],
        ["110", 4576, 0, 0, 0],
        ["112", 3619, 0, 0, 0],
        ["121", 4510, 27, 51, 0],
        ["122", 0, 10, 0, 0],
    ],
    "KND": [
        ["001", 0, 0, 31, 422],
        ["010", 0, 0, 484, 0],
        ["012", 0, 0, 79, 0],
        ["100", 16993, 0, 0, 0],
        ["101", 17787, 0, 0, 0],
        ["120", 0, 0, 20, 0],
        ["122", 8734, 0, 71, 0],
    ],
    "KDD": [
        ["001", 0, 6001, 6001, 0],
        ["010", 0, 0, 14480, 0],
        ["011", 0, 730, 0, 0],
        ["012", 0, 321, 0, 0],
        ["100", 0, 14480, 0, 0],
        ["101", 0, 0, 730, 0],
        ["102", 0, 0, 321, 0],
        ["110", 0, 188, 188, 0],
        ["112", 78526, 0, 0, 0],
        ["120", 0, 392, 392, 0],
    ],
    "JNA": [["001", 0, 11, 237, 106]],
    "JDA": [["001", 0, 0, 2338, 0]],
}
# J. Vrstica, večkratnik T, uteži za točko, sekante in pare iz drugih vrstic.
SITES = {
    "JNA": [
        (0, 0, 19036, 0, 1818),
        (0, 1, 5472, 0, 390),
        (0, 2, 0, 0, 134),
        (1, 1, 8755, 0, 626),
        (2, 0, 305, 0, 0),
    ],
    "JDA": [
        (1, 0, 34629, 0, 0),
        (0, 1, 14125, 0, 0),
        (1, 2, 0, 412, 0),
        (2, 2, 15725, 0, 0),
    ],
}


def validate():
    check(sum(K) == sum(J) == N and K[2] == J[2] == 63, "profil")
    P = critical(N)
    check(
        len(P) == 139 and EXCEPT <= P and sorted(P - EXCEPT)[:2] == [K, J], "MOD9_261"
    )
    check(A > 0 and C > 0 and A * C > B * B, "Gram")
    check(set(PRICES) == set(KERNEL) == {"KNN", "KND", "JNA", "KDD", "JDA"}, "veje")
    check(set(SITES) == {"JNA", "JDA"}, "točke")
    for mode, (core, u, v) in PRICES.items():
        check(len(core) == 7 and all(type(z) is int for z in core), "momenti")
        check(
            all(
                len(x) == {"A": 0, "N": 3, "D": 2}[q] for x, q in zip((u, v), mode[1:])
            ),
            "sloji",
        )
        positive = u + v
        for p, *w in KERNEL[mode]:
            check(len(w) == 4 and len(p) == 3 and set(p) <= set("012"), "vektor")
            check(mode[0] == "K" or p == "001", "vektor J")
            positive += w
        for i, k, *w in SITES.get(mode, []):
            check(len(w) == 3 and 0 <= i <= 2 and 0 <= k <= 2, "sidro")
            positive += w
        check(all(type(z) is int and z >= 0 for z in positive), "predznaki")
    core, u, v = PRICES["KDD"]
    check(core[:2] == core[2:4] and u == v, "vrstici K")
    table = set(tuple(row) for row in KERNEL["KDD"])
    for p, w, x, y, z in table:
        q = p[1] + p[0] + p[2]
        check(
            (q, w, y, x, z) in table
            or (q.translate(str.maketrans("12", "21")), w, y, x, z) in table,
            "jedra K",
        )


@lru_cache(None)
def layer(mode, i, q):
    core, u, v = PRICES[mode]
    V, H = rowinfo(q)[0]
    value = core[2 * i] * V + core[2 * i + 1] * H
    if i == 2 or mode[i + 1] == "A":
        return value
    n = sum(q)
    r, s, c = desc(q)
    w = u if i == 0 else v
    if mode[i + 1] == "N":
        if not contained(q):
            return None
        value += w[0] * (364 * (c <= 22) - 56)
        value += w[1] * (364 * max(0, 22 - c) - 11 * (112 - n) + 9)
        value += w[2] * (364 * (c if c <= 22 else r) - 121 * n)
    else:
        if s > 41:
            return None
        value += w[0] * (1 - 364 * (r >= 42))
        if n == 99:
            value += w[1] * (1 - 364 * (q.count(41) == 2))
        else:
            check(n == 100, "velikost")
            value += w[1] * (3 - 364 * q.count(41))
    return value


@lru_cache(None)
def norm(q):
    a, b, c = q
    return a * a + b * b + c * c - a * b - b * c - a * c


@lru_cache(None)
def kernels(mode, d):
    t = K if mode[0] == "K" else J
    constant = 0
    coeff = [0, 0, 0]
    for code, w, *weights in KERNEL[mode]:
        L = 364 * (sum(int(i) * j for i, j in zip(code, d)) % 3 == 0)
        constant += w * (L - 121)
        for i, n in enumerate(t):
            constant += weights[i] * ((121 - L) * n - n * (243 - n) // 2)
            coeff[i] += weights[i] * L
    return (constant, *coeff)


@lru_cache(None)
def sites(mode, d):
    p = d[0]
    q = -d[1]
    R = (p, q, -p - q)
    return [(i, (R[i] + k * d[2]) % 3, F, T, G) for i, k, F, T, G in SITES[mode]]


def value(mode, rows, d, m):
    x, y, z = rows
    a = layer(mode, 0, x)
    if a is None:
        return
    b = layer(mode, 1, y)
    if b is None:
        return
    v = a + b + layer(mode, 2, z) + PRICES[mode][0][6] * m
    w, e, f, g = kernels(mode, d)
    v += w + e * norm(x) + f * norm(y) + g * norm(z)
    if mode[0] == "J":
        for i, s, F, T, G in sites(mode, d):
            n = J[i]
            h = rows[i][s]
            U = 364 * h - 121 * n
            v += F * U
            if T:
                v += T * (546 * h * (h - 1) - 60 * n * (n - 1) - (n - 1) * U)
            if G:
                j = (i + 1) % 3
                k = (i + 2) % 3
                v += G * (364 * cross(rows[j], rows[k])[s] - 121 * J[j] * J[k])
    return v


def grid_cost(t, rows, m, d, linked):
    # Vsota po vseh pogledih na isti premici, vsako smer štejemo enkrat.
    tasks = [(t, rows)]
    if linked:
        for cols, r in transverse(rows):
            if r == J or r == K:
                tasks.append((r, tuple(sorted(cols, key=sum, reverse=True))))
    nk = nj = 0
    out = 0
    for i, (r, Q) in enumerate(tasks):
        if i:
            m = mixed(r, Q)
            d = tuple((u[1] - u[2]) % 3 for u in Q)
        if r == K:
            nk += 1
            q = value("KDD", Q, d, m)
            h = A
        else:
            nj += 1
            q = value("JDA", Q, d, m)
            h = C
        if q is None:
            return
        out += q + h * 63 * (N - 63)
        if linked:
            for cells, p in transverse(Q):
                if p != K and p != J:
                    continue
                small = next(cell for cell in cells if sum(cell) == 63)
                out += 364 * (h if r == p else B) * (N * small[2] - 63 * 63)
    return (nk, nj), out


def prove(t):
    plain = ("KNN", "KND") if t == K else ("JNA",)
    count = Counter()
    best = {}
    total = 0

    def accept(k, v):
        check(v < 0, (t, k, rows, v))
        count[k] += 1
        best[k] = max(best.get(k, v), v)

    same = {p for p in permutations(t)}
    other = {p for p in permutations(J if t == K else K)}
    exceptions = EXCEPT | {J}
    for rows in grids(t, rule=rule, exceptions=exceptions):
        total += 1
        m = mixed(t, rows)
        x, y, z = rows
        d = ((x[1] - x[2]) % 3, (y[1] - y[2]) % 3, (z[1] - z[2]) % 3)
        for mode in plain:
            price = value(mode, rows, d, m)
            if price is not None:
                accept(mode, price)
        a, b, c = x
        e, f, g = y
        u, v, w = z
        cuts = (
            (a + e + u, b + f + v, c + g + w),
            (a + f + w, b + g + u, c + e + v),
            (a + g + v, b + e + w, c + f + u),
        )
        has_other = any(p in other for p in cuts)
        # Pri K pustimo mešane snope drugemu pregledu, ki začne pri J.
        if t == K and has_other:
            continue
        linked = has_other or any(p in same for p in cuts)
        result = grid_cost(t, rows, m, d, linked)
        if result is not None:
            accept(*result)
    print("Smer", t, "mreže", total)
    for k in sorted(count, key=str):
        print(k, count[k], best[k])
    check(
        all(count[q] > 0 for q in plain) and count[1, 0] + count[0, 1] > 0, "pokritje"
    )
    return total, sum(count.values()), max(best.values())


def main():
    validate()
    print("Gram", A, B, C, "det", A * C - B * B, flush=True)
    s = prove(K)
    print("K skupaj", s, flush=True)
    t = prove(J)
    print("J skupaj", t, flush=True)
    print("Pred razcepom", s[0] + t[0], "največja cena", max(s[2], t[2]))
    print("OK")


if __name__ == "__main__":
    main()
