"""Lastnost vseh 1.092 hiperravninskih slojev Hillove 112-kape v F_3^6."""

from collections import Counter
from itertools import product, combinations


def check(ok, why):
    if not ok:
        raise ValueError(why)


def model():
    vectors = list(product(range(3), repeat=6))
    supports = {
        tuple(map(int, s)) for s in "123 124 135 146 156 236 245 256 345 346".split()
    }
    M = set()
    for x, v in enumerate(vectors):
        active = tuple(i + 1 for i, t in enumerate(v) if t)
        if active in supports or (len(active) == 6 and v.count(2) % 2 == 0):
            M.add(x)
    check(len(M) == 112, "velikost")
    return vectors, M


def verify():
    V, M = model()
    outside = set(range(len(V))) - M
    edges = {p: [] for p in outside}
    index = {v: i for i, v in enumerate(V)}
    for x, y in combinations(M, 2):
        p = index[tuple((-a - b) % 3 for a, b in zip(V[x], V[y]))]
        check(p in outside, "M mora biti kapa")
        edges[p].append((x, y))
    check(
        len(edges[0]) == 56 and all(len(edges[i]) == 10 for i in outside - {0}),
        "sekante",
    )
    U = [v for v in V if next((a for a in v if a), 0) == 1]
    check(len(U) == 364, "normale")
    hist = Counter()
    small = Counter()
    planes = Counter()
    for u in U:
        row = [sum(a * b for a, b in zip(u, x)) % 3 for x in V]
        n = Counter(row[x] for x in M)
        profile = (n[0], n[1], n[2])
        planes[profile] += 1
        if n[0] == 22:
            small.update(i for i, v in enumerate(row) if v == 0)
        for p in outside:
            # Skozi p ležita obe krajišči take sekante na istem nivoju kot p.
            k = sum(row[x] == row[p] and row[y] == row[p] for x, y in edges[p])
            check(k >= 1 and (n[row[p]] != 45 or k == 5), "nepopoln sloj")
            hist[n[row[p]], k] += 1
    check(planes == {(22, 45, 45): 56, (40, 36, 36): 308}, "profila")
    check(
        all(small[i] == 11 for i in M) and all(small[p] == 20 for p in outside - {0}),
        "incidence",
    )
    check(sum(hist.values()) == 364 * 617, "pokritje")
    print("Sloji skozi središče in drugi dve velikosti", sorted(planes.items()))
    print("Vseh parov smer in zunanja točka", sum(hist.values()))
    for r in (22, 36, 40, 45):
        print(r, sorted((k, n) for (a, k), n in hist.items() if a == r))
    print("OK")


if __name__ == "__main__":
    verify()
