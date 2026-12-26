"""Nujen stik 16+ med P,Q,R pri oddaljeni 101. Glej NUJNI_STIK.md."""

import hashlib
from itertools import product, combinations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from nivoji101 import P, Q, R, TYPES, F, check, common, grids, initial, decreasing

CERT = json.loads((ROOT / "nujni_stik.json").read_text(encoding="utf-8"))
PROFILES = sorted(decreasing(40, 20), reverse=True)
INDEX = {p: i for i, p in enumerate(PROFILES)}
SHA = "ea55b8897f2797ad07073fabe6a001e988862ce1d0a7df6db7b9567132542b53"


def models(path):
    raw = Path(path).read_bytes().replace(b"\r\n", b"\n")
    check(hashlib.sha256(raw).hexdigest() == SHA, "vhod modeli40.json")
    data = json.loads(raw)
    H = {bytes.fromhex(v) for v in data["histograms"]}
    U = [bytes.fromhex(v) for v in data["models"]]
    check(len(H) == 4467 and len(U) == 6326 and len(INDEX) == 44, "dolžine")
    V = list(product(F, repeat=5))
    Z = {v: i for i, v in enumerate(V)}
    gap = [[Z[tuple((-a - b) % 3 for a, b in zip(u, v))] for u in V] for v in V]
    normals = [w for w in V if any(w) and next(a for a in w if a) == 1]
    obs = [bytes(sum(a * b for a, b in zip(w, v)) % 3 for v in V) for w in normals]
    check(len(obs) == 121, "normale")
    got = set()
    for B in U:
        A = set(B)
        check(len(B) == len(A) == 40 and max(B) < 243, "model")
        check(all(gap[i][j] not in A for i, j in combinations(B, 2)), "premica")
        h = bytearray(44)
        for w in obs:
            y = B.translate(w + bytes(13))
            a = y.count(0)
            b = y.count(1)
            t = tuple(sorted((a, b, 40 - a - b), reverse=True))
            h[INDEX[t]] += 1
        got.add(bytes(h))
    check(got == H, "histogrami")
    print("Modelov", len(U), "različnih histogramov", len(H), flush=True)
    return H


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def validate(H):
    w, f, n, e = CERT["P"]
    v, d, G, _ = CERT["QR"]
    check(len(v) == len(f) == len(d) == 2, "dolžine")
    for row in [w, *v]:
        check(
            len(row) == 61 and all(type(x) == int for x in row) and min(row[7:]) >= 0,
            "krajevne cene",
        )
    for row in [*f, *d]:
        check(len(row) == 44 and all(type(x) == int for x in row), "profil")
        m = min(dot(h, row) for h in H)
        check(m >= 0, "cena histograma")
        print("Najmanjša vsota na histogramu", m)
    for k, s in G:
        check(
            type(k) == int
            and k >= 0
            and len(s) == 4
            and all(type(x) == int for x in s),
            "kvadrat",
        )


def lines(B):
    for k in F:
        nested = tuple(tuple(B[i][(j + k * i) % 3] for i in F) for j in F)
        sums = tuple(map(sum, nested))
        order = tuple(sorted(F, key=sums.__getitem__, reverse=True))
        t = tuple(sums[i] for i in order)
        if t in TYPES:
            labels = tuple(
                order.index((j - k * i) % 3) for i, j in product(F, repeat=2)
            )
            yield t, tuple(nested[i] for i in order), labels


def touch(B, views):
    for h, x in enumerate(u for row in B for u in row):
        if x >= 16 and sum(t[c[h]] == 40 for t, _, c in views) >= 2:
            return True
    return False


def price(t, B, large):
    v, _ = common(t, B, large)
    u = v[:7] + v[12:39] + v[48:74] + [v[10]]
    if t == P:
        w, f, _, _ = CERT["P"]
    else:
        i = int(t == R)
        w = CERT["QR"][0][i]
        f = [CERT["QR"][1][i]]
    return dot(w, u) + sum(
        row[INDEX[tuple(sorted(B[j], reverse=True))]] for j, row in enumerate(f)
    )


def gram(B, views):
    ans = 0
    for k, d in CERT["QR"][2]:
        total = diag = 0
        y = [0] * 9
        for t, _, c in views:
            i = 2 * (t == R)
            s = (0, d[i], d[i + 1])
            a = dot(s, t)
            total += a
            diag += 101 * sum(z * z * n for z, n in zip(s, t)) - a * a
            for j, h in enumerate(c):
                y[j] += s[h]
        sq = (
            101
            * sum(
                x * u * u
                for row, r in zip(B, (0, 3, 6))
                for x, u in zip(row, y[r : r + 3])
            )
            - total * total
        )
        ans += k * (121 * sq - 120 * diag)
    return ans


def scan(t):
    n = skip = 0
    mx = None
    for B, large, _, _ in grids(t):
        views = [(t, B, (0, 0, 0, 1, 1, 1, 2, 2, 2)), *lines(B)]
        if any(s > t for s, _, _ in views):
            continue
        if touch(B, views):
            skip += 1
            continue
        if t == P:
            q = price(t, B, large)
        else:
            q = sum(price(s, C, large) for s, C, _ in views)
            q += gram(B, views)
        check(q < 0, (t, B, q))
        n += 1
        mx = q if mx is None else max(q, mx)
    i = int(t == R)
    expected = CERT["P"][2:] if t == P else CERT["QR"][3][i::2]
    check(n and [n, mx] == expected, (t, n, mx, expected))
    print(t, "brez stika", n, "s stikom", skip, "največ", mx, flush=True)


if __name__ == "__main__":
    initial()
    validate(
        models(
            sys.argv[1]
            if len(sys.argv) > 1
            else ROOT.parents[0] / "X-20261219-kape-kompas" / "astra" / "modeli40.json"
        )
    )
    for t in TYPES:
        scan(t)
    print("OK")
