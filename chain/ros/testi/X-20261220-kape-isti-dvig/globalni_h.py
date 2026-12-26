"""Težišče in skupni tip sedemdimenzionalne forme pri prvem H."""

import json
from pathlib import Path
from collections import Counter
import sop_h as h
from overi_i import grids, check, desc, vh
from rob262 import H, validate
from popolni import verify
from visoki import contained
from rang_h import charges, bin_index, dot
from izotropne import prepare

CASES = json.loads(Path(__file__).with_suffix(".json").read_text("ascii"))
LEFT = {(2, 1), (3, 1), (4, 0), (5, 0)}


def tables():
    check(CASES[0][0] == "center", "težišče")
    check(len(CASES) == 8 and [r[0] for r in CASES[-2:]] == [50, 87], "števec H")
    types = [tuple(q) for group, *_ in CASES[1:-2] for q in group]
    check(len(types) == len(set(types)) == 9, "devet izključitev")
    check(set(types) == set(h.types(6).values()) - LEFT, "pokritje")
    check(h.P[8] == (1, 1, 1), "oznaka")
    tables = []
    for case, weights, z, amp, dual in CASES:
        allowed = [list(t) for t in sorted(LEFT)] if case in (50, 87) else case
        floor = h.lower(weights, z, amp, dual, allowed)
        print(case, "spodnja meja 9x", floor, flush=True)
        w = [0] * 64
        for i, t in weights:
            w[i] += t
            w[h.SWAP[i]] += t
        # V zadnjih dveh primerih nadomestimo mesto 44 s skupnim števcem H.
        factor = 0
        if case in (50, 87):
            factor = w[44] * (-1 if case == 50 else 1)
            w[44] = 0
        terms = [(i, t) for i, t in enumerate(w) if t]
        const = -243 * w[47] if case == "center" else 0
        if factor:
            const -= factor * case
        data = []
        for j in range(54):
            x, y, b = h.U[j % 27]
            swapped = 27 * (j // 27) + 9 * y + 3 * x + b
            a = [0, 0, 0]
            for k, t in amp:
                c = h.P[k // 3]
                if not dot(c, (x, y, b)):
                    a[k % 3] += t
                if not dot(c, (y, x, b)):
                    a[(1, 0, 2)[k % 3]] += t
            data.append((const + z[j] + z[swapped], *a))
        tables.append((terms, data, factor))
    return tables


def add(rows, tests, scores, number):
    v = charges(rows)
    v[61] = h.overlap(rows)
    j = bin_index(rows)
    p, q, r = [vh(row)[0] for row in rows]
    for k, (terms, data, factor) in enumerate(tests):
        t, a, b, c = data[j]
        val = t + a * p + b * q + c * r + factor * number
        for i, w in terms:
            val += w * v[i]
        scores[k] += val


def main():
    validate()
    verify()
    prepare()
    tests = tables()
    nums = Counter()
    best = {}
    for rows in grids(
        H,
        rule=lambda q: sum(q) < 103 or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        if any(desc(r)[1] > 41 for r in rows[:2]):
            continue
        L = list(h.views(rows))
        if any(desc(r)[1] > 41 for X in L[1:] for r in X[:2]):
            continue
        scores = [0] * len(tests)
        for X in L:
            add(X, tests, scores, 1 + 364 * (len(L) - 1))
        n = len(L)
        nums[n] += 1
        check(max(scores) < 0, (rows, scores))
        if n not in best:
            best[n] = scores
        else:
            best[n] = [max(u, v) for u, v in zip(best[n], scores)]
    check(nums == {1: 3708694, 2: 21654, 3: 58}, "mreže")
    for n in sorted(nums):
        print(n, "pogledov H", nums[n], "največ", best[n])
    print("Preostali tipi R", sorted(LEFT))
    print("Število H od 51 do 86")
    print("OK")


if __name__ == "__main__":
    main()
