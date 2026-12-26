"""Druga preverba prehoda iz 101 v H z vsotami v posameznih nivojih."""

from collections import Counter
from itertools import product, permutations


def require(test, value):
    if not test:
        raise ArithmeticError(value)


def universe():
    points = list(product(range(3), repeat=6))
    # Druga od dveh 112-kap iz geometry.hill(), navedena neposredno.
    triples = {"125", "126", "134", "136", "145", "234", "235", "246", "356", "456"}
    cap = []
    for p in points:
        label = "".join(str(k + 1) for k, v in enumerate(p) if v)
        if label in triples or (len(label) == 6 and p.count(1) % 2 == 0):
            cap.append(p)
    require(len(cap) == 112, "velikost")
    return points, cap


def third(x, y):
    return tuple((2 * a + 2 * b) % 3 for a, b in zip(x, y))


def levels():
    points, M = universe()
    zero = (0,) * 6
    neg = {x: tuple(-i % 3 for i in x) for x in points}
    U = [x for x in points if x > neg[x]]
    require(len(U) == 364, "smeri")
    require(set(M) == {neg[x] for x in M}, "središče")
    pair = {(x, y): third(x, y) for x in M for y in M}
    require({v for (x, y), v in pair.items() if x != y}.isdisjoint(M), "premica")
    small = Counter()
    counts = Counter()
    outsiders = Counter()
    for u in U:
        parts = [set() for _ in range(3)]
        for x in points:
            parts[sum(a * b for a, b in zip(u, x)) % 3].add(x)
        rows = [part.intersection(M) for part in parts]
        profile = tuple(map(len, rows))
        if profile[0] == 22:
            small.update(parts[0])
        counts[profile] += 1
        for line, row in zip(parts, rows):
            seen = Counter(pair[x, y] for x in row for y in row)
            require(len(line) == 243 and set(seen) == line, (u, len(row)))
            require(all(seen[x] == 1 for x in row), "diagonala")
            for z, k in seen.items():
                if z not in row:
                    require(k >= 2 and k % 2 == 0, "zunanji par")
                    outsiders[len(row), k // 2] += 1
    require(counts == {(22, 45, 45): 56, (40, 36, 36): 308}, counts)
    require(small[zero] == 56, "središče")
    require({small[x] for x in M} == {11}, "notranje incidence")
    require(
        {small[x] for x in set(points) - set(M) - {zero}} == {20}, "zunanje incidence"
    )
    require(sum(outsiders.values()) == 617 * 364, "pokritje")
    print("Mreže nivojev", sorted(counts.items()))
    print("Polne množice vsot", sum(counts.values()) * 3, "po", 243)
    for n in (22, 36, 40, 45):
        print(
            "Zunanji par",
            n,
            sorted((j, v) for (i, j), v in outsiders.items() if i == n),
        )
    print("Posebne incidence", small[zero], small[M[0]], 20)


def profiles():
    full = list(permutations((22, 45, 45))) + list(permutations((40, 36, 36)))
    for n in range(99, 113):
        trial = 0
        allowed = 0
        for x in product(range(46), repeat=3):
            if sum(x) != n:
                continue
            trial += 1
            r, s, u = sorted(x, reverse=True)
            test = u <= 22 or (r <= 40 and s <= 36)
            parents = [q for q in full if all(i <= j for i, j in zip(x, q))]
            require(bool(parents) == test, (n, x))
            if not parents:
                continue
            allowed += 1
            for q in parents:
                special = 22 in q
                require(special == (u <= 22), "vrsta")
                j = q.index(22 if special else 40)
                require(x[j] <= (u if special else r), "središče")
        print("Trojice", n, trial, allowed)


if __name__ == "__main__":
    levels()
    profiles()
    print("OK")
