"""Vzorčni neposredni pregled vseh dopolnitev brez reza po priči ali prenosu med četvericami."""

from functools import lru_cache
import sys
import json
from itertools import product, combinations
from pathlib import Path
from math import comb

HERE = Path(__file__).resolve().parent
A = HERE.parent / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(A))
from poravnave40 import blocks, check
from osi40 import axes
from stikpqr import groups

# p < q, obrat zaradi cene, enaki velikosti, več oznak na isti par
SAMPLE = {(132, 8, 9), (133, 8, 9), (348, 9, 9), (632, 8, 8)}
SPACE = list(product(range(3), repeat=6))
INDEX = {x: i for i, x in enumerate(SPACE)}
THIRD = [
    [INDEX[tuple((-a - b) % 3 for a, b in zip(x, y))] for y in SPACE] for x in SPACE
]
CELLS = (4, 5, 7, 8)
BITS = [((1 << 81) - 1) << (81 * i) for i in CELLS]


def points(mask):
    while mask:
        x = mask & -mask
        yield x.bit_length() - 1
        mask ^= x


def verify_cap(P, n):
    check(P.bit_count() == n)
    check(all(not (P >> THIRD[x][y]) & 1 for x, y in combinations(points(P), 2)))


@lru_cache(None)
def flats():
    out = []
    for u in SPACE[1:]:
        if next(v for v in u if v) != 1:
            continue
        row = [0] * 3
        for i, p in enumerate(SPACE):
            row[sum(a * b for a, b in zip(u, p)) % 3] |= 1 << i
        out.extend(row)
    check(len(out) == 1092)
    return out


def parent(P):
    levels = [m for m in flats() if (P & m).bit_count() <= 22]
    check(len(levels) == 56)
    W = sum(1 << j for j in range(729) if sum((m >> j) & 1 for m in levels) == 11)
    verify_cap(W, 112)
    return W


def all_sets(axis, patterns):
    # Točke ves čas ostanejo v F_3^6. Prepoved je neposredna tretja točka.
    fixed = tuple(81 * i + x for i, s in zip((0, 1, 2, 3, 6), axis) for x in s)
    base = sum(1 << x for x in fixed)
    forbidden = 0
    for x, y in combinations(fixed, 2):
        forbidden |= 1 << THIRD[x][y]
    check(not base & forbidden)
    pool = tuple(m & ~forbidden for m in BITS)
    cache = {}

    def rec(U, need, chosen):
        if not any(need):
            yield chosen
            return
        slots = []
        for i, n in enumerate(need):
            if n:
                m = U[i].bit_count()
                if m < n:
                    return
                slots.append((comb(m, n), i))
        _, i = min(slots)
        remaining = list(need)
        remaining[i] -= 1
        rest = U[i]
        while rest.bit_count() >= need[i]:
            high = rest.bit_length() - 1
            rest ^= 1 << high
            T = THIRD[high]
            if high not in cache:
                cache[high] = sum(1 << T[x] for x in fixed)
            bad = cache[high]
            for x in points(chosen ^ base):
                bad |= 1 << T[x]
            sub = [(rest if j == i else m) & ~bad for j, m in enumerate(U)]
            yield from rec(sub, remaining, chosen | (1 << high))

    for k in patterns:
        for P in rec(pool, k, base):
            verify_cap(P, 101)
            yield k, P


def check_block(j, x, L, R, p, q, V, ref):
    if len(L[q]) * len(R[p]) < len(L[p]) * len(R[q]):
        p, q = q, p
        V = [(a, c, b, d) for a, b, c, d in V]
    check([j, len(x), p, q, len(V), len(L[p]), len(R[q])] == ref[:7])
    pairs = solutions = labels = again = 0
    small = 112
    for a, b in product(sorted(L[p]), sorted(R[q])):
        axis = x, a[p:], a[:p], b[q:], b[:q]
        present = set()
        W = None
        for k, P in all_sets(axis, V):
            present.add(k)
            if W is None:
                W = parent(P)
                pairs += 1
            common = (W & P).bit_count()
            check(common >= 84)
            small = min(small, common)
            solutions += 1
        labels += len(present)
        again += len(present) > 1
    # Število parov z rešitvijo se mora ujemati s številom uspešnih prič.
    check(pairs == ref[11] and not ref[12])
    print(
        "Predloga",
        j,
        "osi",
        p,
        q,
        "parov",
        ref[5] * ref[6],
        "s pričami",
        pairs,
        "četveric s parom",
        labels,
        "več četveric",
        again,
        "dopolnitev",
        solutions,
        "najmanjši presek",
        small,
        flush=True,
    )


def main():
    data = json.loads((A / "stikpqr.json").read_bytes())
    D = groups(data["labels"])
    records = {(r[0], min(r[2:4]), max(r[2:4])): r for r in data["rows"]}
    done = set()
    for j, x, G, legs in blocks():
        items = sorted(t for t in SAMPLE if t[0] == j)
        if not items:
            continue
        L, R = axes(x, G, legs)
        for t in items:
            _, p, q = t
            check_block(j, x, L, R, p, q, D[len(x), p, q], records[t])
            done.add(t)
        if done == SAMPLE:
            break
    check(done == SAMPLE)
    print("OK")


if __name__ == "__main__":
    main()
