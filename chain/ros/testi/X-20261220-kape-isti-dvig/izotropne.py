"""Spodnje meje za energijo vrstic na ničlah kvadratne forme v šestih dimenzijah."""

from itertools import product, combinations
from functools import lru_cache
from overi_i import check
from rang_h import projective, dot


def rule4():
    # 16 smeri razdelimo na štiri projektivne premice.
    P = projective(4)
    Z = {p for p in P if dot(p, p) == 0}

    lines = set()
    for x, y in combinations(Z, 2):
        allvec = {
            tuple((a * i + b * j) % 3 for a, b in zip(x, y))
            for i, j in product(range(3), repeat=2)
        }
        line = frozenset(allvec & Z)
        if len(line) == 4:
            lines.add(line)
    check(
        len(Z) == 16
        and any(set.union(*map(set, g)) == Z for g in combinations(lines, 4)),
        "razcep na premice",
    )
    # Fourierjeva vsota ničelnega stožca, z ničlo in obema predznakoma.
    for u in P:
        d = 1 + sum(2 if dot(p, u) == 0 else -1 for p in Z)
        check(d == (6 if u in Z else -3), "razlika točk")


def nine():
    # Dovolimo največ en neurejen par s singularno razliko.
    V = list(product(range(3), repeat=4))
    N = len(V)
    sec = [
        [1 << V.index(tuple((-a - b) % 3 for a, b in zip(x, y))) for y in V] for x in V
    ]

    def zero(x, y):
        return sum((a - b) ** 2 for a, b in zip(x, y)) % 3 == 0

    adj = [
        sum(1 << j for j, y in enumerate(V) if i != j and zero(x, y))
        for i, x in enumerate(V)
    ]
    visited = 0

    def visit(chosen, mask, left):
        nonlocal visited
        visited += 1
        check(len(chosen) < 9, "devet točk z največ enim parom")
        while mask.bit_count() + len(chosen) >= 9:
            bit = mask & -mask
            mask -= bit
            j = bit.bit_length() - 1
            rest = left - sum(bool(adj[i] & bit) for i in chosen)
            if rest < 0:
                continue
            allowed = mask
            for i in chosen:
                allowed &= ~sec[i][j]
            nxt = chosen + [j]
            if rest == 0:
                for i in nxt:
                    allowed &= ~adj[i]
            visit(nxt, allowed, rest)

    visit([0], (1 << N) - 2, 1)
    return visited


@lru_cache(None)
def lower4(n):
    dp = {0: 0}
    for _ in range(9):
        nxt = {}
        for s, v in dp.items():
            for k in range(min(n - s, 81) + 1):
                d = k % 9
                a = v + k * k + 4 * d * (9 - d) + 36 * (k == 9)
                nxt[s + k] = min(nxt.get(s + k, a), a)
        dp = nxt
    return (9 * dp[n] - n * n) // 2


def energy(r, t, n, h0):
    # Za r = 2, t = 1 in r = 3 uporabimo le ravninske in prostorske kape.
    if r == 0:
        return n * (729 - n) // 2
    if r == 1:
        return n * (243 - n) // 2
    if r == 2 and t == 0:
        return (n % 81) * (81 - n % 81) // 2
    if r == 2 and t == 1:
        return n * (324 - n) // 2
    if r == 3:
        return n * (162 - n) // 2
    if r == 4 and t == 0:
        return lower4(n)
    return h0 * int(n % 3 != 0)


def small():
    for r, t in ((2, 1), (3, 0), (3, 1)):
        Z = [
            u
            for u in projective(r)
            if (sum(x * x for x in u) + t * u[-1] ** 2) % 3 == 0
        ]
        check(len(Z) == 2 * r - 2, "ničle")
        for p in projective(r):
            check(sum(dot(p, u) != 0 for u in Z) >= r - 1, "vsota treh točk")
        for k in range(3**r + 1):
            bound = k * k + 2 * (len(Z) * int(k % 3 != 0) + 3 * (r - 1) * int(k == 3))
            check(bound >= 2 * r * k, "majhna vlakna")


@lru_cache(None)
def prepare():
    small()
    rule4()
    count = nine()
    print("Rang 4, vozlišča pregleda devetih točk", count, flush=True)
    for n in (100, 62):
        v = lower4(n)
        check(v == 1588, "devet vlaken")
        print("Rang 4,", n, "točk, spodnja meja", v)
    return count


if __name__ == "__main__":
    prepare()
    print("OK")
