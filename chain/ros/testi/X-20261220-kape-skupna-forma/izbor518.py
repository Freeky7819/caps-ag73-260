"""Nujna ena od 518 šestork med P,Q,R. Glej IZBOR518.md."""

from itertools import product, combinations
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from nujni_stik import (
    P,
    Q,
    R,
    TYPES,
    F,
    check,
    common,
    grids,
    initial,
    INDEX,
    models,
    lines,
    dot,
)

DELTA = {
    (20, 16, 6),
    (16, 15, 11),
    (18, 18, 6),
    (16, 14, 12),
    (18, 17, 7),
    (15, 15, 12),
    (18, 12, 12),
    (14, 14, 14),
}


def fits(row):
    n = sum(row)
    if n <= 40:
        return True
    a, b, c = u = tuple(sorted(row, reverse=True))
    if n == 41:
        return u not in {(20, 19, 2), (20, 18, 3), (19, 19, 3), (19, 18, 4)}
    return a <= 15 or a <= 18 and c <= 9 or n == 42 and u in DELTA


def possible(B):
    return all(
        fits((B[0][j], B[1][(j + k) % 3], B[2][(j - k) % 3]))
        for j, k in product(F, repeat=2)
    )


def canonical(i, j, a, b, c, d):
    return min((i, j, a, b, c, d), (j, i, a, c, b, d))


def group(t):
    _, _, a, b, c, _ = t
    return (a, *sorted((min(b, 40 - a - b), min(c, 40 - a - c))))


def labels(B, views):
    # Za vsako smer in izbiro stičnega nivoja ohranimo oznake devetih celic.
    values = sum(B, ())
    candidates = []
    for axis, (t, _, h) in enumerate(views):
        for i, n in enumerate(t):
            if n == 40:
                rank = (0, 1, 2) if i == 0 else (1, 0, 2)
                candidates.append((axis, TYPES.index(t), tuple(rank[c] for c in h)))
    for (r, i, h), (s, j, k) in combinations(candidates, 2):
        if r == s:
            continue
        L = [None] * 9
        for a, b, n in zip(h, k, values):
            L[3 * a + b] = n
        check(None not in L, "dve različni smeri")
        if L[0] >= 16:
            yield canonical(i, j, L[0], L[1], L[3], L[4])


def validate(cert, H, first):
    w, f, G = cert["w"], cert["f"], cert["gram"]
    check(
        len(w) == (1 if first else 2) and len(f) == 2 and (not first or not G), "tabele"
    )
    for row in w:
        check(
            len(row) == 61 and all(type(x) == int for x in row) and min(row[7:]) >= 0,
            "61",
        )
    for row in f:
        check(len(row) == 44 and all(type(x) == int for x in row), "44")
        k = min(dot(row, h) for h in H)
        check(k >= 0, "histogram")
        print("Spodnja vsota na histogramih", k)
    for k, d in G:
        check(
            type(k) == int
            and k >= 0
            and len(d) == 4
            and all(type(x) == int for x in d),
            "kvadrat",
        )
    keep = {tuple(t) for t in cert["keep"]}
    check(len(keep) == len(cert["keep"]), "ponavljanje")
    for t in keep:
        check(
            t == canonical(*t) and 0 <= t[0] <= t[1] <= 2 and 16 <= t[2] <= 20, "izbira"
        )
    return keep


def local(cert, t, B, large):
    f, _ = common(t, B, large)
    i = int(t == R)
    value = dot(cert["w"][i], f[:7] + f[12:39] + f[48:74] + [f[10]])
    for j in range(2 if t == P else 1):
        value += cert["f"][i + j][INDEX[tuple(sorted(B[j], reverse=True))]]
    return value


def gram(cert, B, views):
    # Neposredno po parih. Vsaka dva različna pogleda si delita po eno celico na par nivojev.
    out = 0
    values = sum(B, ())
    for k, a in cert["gram"]:
        parts = []
        for t, _, c in views:
            i = 2 * (t == R)
            f = (0, a[i], a[i + 1])
            mean = dot(t, f)
            out += k * (101 * dot(t, [u * u for u in f]) - mean * mean)
            parts.append((tuple(f[j] for j in c), mean))
        for (f, n), (h, m) in combinations(parts, 2):
            out += (
                242
                * k
                * (101 * sum(y * u * v for y, u, v in zip(values, f, h)) - n * m)
            )
    return out


def scan(t, cert, keep):
    n = skip = 0
    peak = None
    seen = set()
    for B, b, _, _ in grids(t):
        if not possible(B):
            continue
        views = [(t, B, (0, 0, 0, 1, 1, 1, 2, 2, 2)), *lines(B)]
        if any(s > t for s, _, _ in views):
            continue
        if len(views) > 1:
            hits = keep.intersection(labels(B, views))
            if hits:
                seen.update(hits)
                skip += 1
                continue
        if t == P:
            x = local(cert, t, B, b)
        else:
            x = sum(local(cert, s, W, b) for s, W, _ in views) + gram(cert, B, views)
        check(x < 0, (t, B, x))
        peak = x if peak is None else max(peak, x)
        n += 1
    print(t, "brez izbire", n, "z izbiro", skip, "največ", peak, flush=True)
    return n, peak, seen


def main(path, certpath=ROOT / "izbor518.json"):
    initial()
    H = models(path)
    certs = json.loads(certpath.read_text(encoding="utf-8"))
    alltags = set()
    for name, types in (("P", (P,)), ("QR", (Q, R))):
        cert = certs[name]
        keep = validate(cert, H, name == "P")
        n = 0
        peak = None
        seen = set()
        for t in types:
            count, k, found = scan(t, cert, keep)
            seen.update(found)
            n += count
            peak = max(k, peak) if peak != None else k
        check([n, peak] == cert["expected"], ("pokritje", n, peak))
        check(seen == keep, ("neuporabljene", len(keep - seen)))
        print(name, len(keep), "šestork")
        alltags.update(keep)
    keys = set(map(group, alltags))
    print("Zveza", len(alltags), "skupin", len(keys))
    print("Najdražji skupini", sorted(keys & {(16, 12, 12), (18, 4, 4)}))
    print("OK")


if __name__ == "__main__":
    main(
        sys.argv[1]
        if len(sys.argv) > 1
        else ROOT.parents[0] / "X-20261219-kape-kompas" / "astra" / "modeli40.json"
    )
