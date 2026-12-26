"""Nujne spremljevalke F iz SAM_F.md. Celotna aritmetika je celoštevilska."""

from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys
import prvi_l as l
from prvi_l import E, F, G, L, H, check, desc, dot, old, P, U, vh, grids, contained
from prvi_g import B196, far101
from overi_i import critical, cross
from prva_e import three
from sop_h import types, signatures, energy

I, J, K = (100, 99, 63), (100, 98, 64), (99, 99, 64)
BAD = B196 | {E, H, (103, 96, 63), (103, 95, 64), (103, 94, 65), (102, 97, 63)}
CERTS = json.loads(Path(__file__).with_name("sam_f.json").read_text(encoding="utf-8"))
CENTERS = tuple(8 + 17 * i + 5 * j for i in range(3) for j in range(3))
FREE = set(range(8)) | set(CENTERS) | {61}


def psd(A):
    """Schurov komplement s pozitivnim množiteljem. Sprejmemo tudi jedro."""
    n = len(A)
    check(all(len(r) == n and all(type(x) == int for x in r) for r in A), "matrika")
    check(A == list(map(list, zip(*A))), "simetrija")
    while A:
        p = A[0][0]
        check(p >= 0, "negativna diagonala")
        if p == 0:
            check(not any(A[0]), "ničelna diagonala")
            A = [r[1:] for r in A[1:]]
        else:
            A = [[p * a - r[0] * b for a, b in zip(r[1:], A[0][1:])] for r in A[1:]]


@lru_cache(None)
def patterns(t, o):
    h = (t[1] - t[2]) % 3
    shift = int(t == F)
    ans = []
    for p in product(range(2), repeat=3):
        if p[h] == o and sum(p) <= 2:
            ans.append((1, tuple(x for x in p for _ in range(3))))
    for p in product(range(2), repeat=9):
        if p[3 * h + 1] != o or any(sum(p[i : i + 3]) > 2 for i in (0, 3, 6)):
            continue
        if any(
            p[a] + p[3 + b] + p[6 + (-shift - a - b) % 3] == 3
            for a, b in product(range(3), repeat=2)
        ):
            continue
        ans.append((0, p))
    check(len(ans) == (60 if o else 119), "vzorci točk")
    return ans


@lru_cache(None)
def forms(s):
    orig = types(6)
    out = []
    for rank, v in signatures(s):
        h = tuple(a + b for a, b in zip(v[:3], v[3:]))
        check(orig[h][0] == rank, "rang")
        out.append((v, orig[h], h[0]))
    return out


def lower(t, cls, local, s):
    cost, z, amp = local
    total = -4 * ((243 if s else 0) * sum(z[:27]) + (121 if s else 364) * sum(z[27:]))
    for i, c in enumerate(P):
        vals = [0] * 6
        for j, u in enumerate(U):
            q = dot(c, u)
            vals[q] += z[j]
            vals[q + 3] += z[27 + j]
        prices = []
        for v, r, h0 in forms(s):
            if t == F and tuple(c) == (1, 0, 0) and (r == (1, 1)) != (cls == 1):
                continue
            val = sum(a * b for a, b in zip(vals, v))
            for k, w in amp:
                if k // 3 == i:
                    val += 9 * w * energy(*r, t[k % 3], h0)
            prices.append(val)
        total += min(prices)
    check(total >= 0, ("tabela", t, cls, s, total))
    return total


def weights(w, n, free=()):
    check(
        all(
            type(i) == type(x) == int and 0 <= i < n and (i in free or x >= 0)
            for i, x in w
        ),
        "uteži",
    )
    check(len(dict(w)) == len(w), "podvojen indeks")


class Proof:
    def __init__(self, o):
        c = CERTS[o]
        self.o = o
        self.ts = (F, F) if o else (F, F, G, L)
        self.bad = BAD | ({G, L, I, J, K} if o else set())
        d = len(self.ts)
        self.local = c["local"]
        self.ext = c["extra"]
        self.Q = c["gram"]
        self.T = c["T"]
        check(
            o == c["center"]
            and len(self.local) == d
            and len(self.Q) == 2 * d
            and len(self.T) == d,
            "glava",
        )
        psd(self.Q)
        for t in self.T:
            check(len(t) == d and all(type(x) == int for x in t), "T")
        if o:
            # F ima g v prvi plasti. Vrednosti obeh označenih funkcij sta -100 in -61 po množenju z 262.
            a = F[1:]
            psd(
                [
                    [
                        sum(
                            a[k] * a[h] * self.Q[2 * i + k][2 * j + h]
                            for k, h in product(range(2), repeat=2)
                        )
                        - 261 * self.T[i][j]
                        for j in range(d)
                    ]
                    for i in range(d)
                ]
            )
        else:
            check(not any(map(any, self.T)), "T zunaj")
        weights(self.ext, 54)
        self.amp = []
        self.diag = []
        for j, t in enumerate(self.ts):
            w, z, a = self.local[j]
            weights(w, 64, FREE)
            weights(a, 39)
            check(len(z) == 54 and all(type(x) == int for x in z), "odčitki")
            W = dict(w)
            check(
                not W.get(62) and (t != L or not W.get(60) and not W.get(63)),
                "veliki sloji",
            )
            low = min(
                W.get(61, 0)
                + s * W.get(7, 0)
                + sum(x * W.get(i, 0) for x, i in zip(p, CENTERS))
                for s, p in patterns(t, o)
            )
            check(low >= 0, ("točke", j, low))
            bounds = [lower(t, j, self.local[j], s) for s in (0, 1)]
            check(bounds == c["bounds"][j], "spodnji meji")
            print(
                "O",
                o,
                "oznaka",
                j,
                t,
                "vzorci",
                len(patterns(t, o)),
                low,
                "meji 9x",
                bounds,
                flush=True,
            )
            self.amp.append(
                [
                    tuple(
                        sum(w for k, w in a if k % 3 == i and not dot(u, P[k // 3]))
                        for i in range(3)
                    )
                    for u in U
                ]
            )
            self.diag.append(
                sum(
                    self.Q[j * 2 + r - 1][j * 2 + h - 1]
                    * t[r]
                    * (262 * (r == h) - t[h])
                    for r, h in product((1, 2), repeat=2)
                )
                - self.T[j][j]
            )

    def pair(self, A, g, B, h):
        a, b = self.ts[g], self.ts[h]
        tot = -self.T[g][h]
        for i, j in product((1, 2), repeat=2):
            common = A[i].keys() & B[j].keys()
            check(len(common) == 1, "stik dveh premic")
            q = A[i][next(iter(common))]
            tot += self.Q[2 * g + i - 1][2 * h + j - 1] * (262 * q - a[i] * b[j])
        return 2 * 364 * tot

    def choices(self, t, rows):
        index, V = l.data(t, rows)
        a, b, c = desc(rows[1])
        V.extend(
            (
                1 - 364 * (max(rows[0]) >= 41),
                1 - 364 * (a >= 42),
                243,
                0,
                1 - 364 * (a == b == 41),
            )
        )
        en = tuple(vh(r)[0] for r in rows)
        qx = (index // 9) % 3
        labels = ((0,) if qx == 1 else (0, 1)) if t == F else (self.ts.index(t),)
        prices = {}
        for g in labels:
            w, z, _ = self.local[g]
            val = self.diag[g] + z[index] + sum(wi * V[i] for i, wi in w)
            val += sum(k * e for k, e in zip(self.amp[g][index % 27], en))
            if g == 1:
                val += shifted(rows, qx, V, self.ext)
            prices[g] = val
        return prices


def shifted(rows, qx, V, extra):
    """Opažanji pri p+jS±u. Če je odčitek u nič, štejemo isti nivo dvakrat."""
    vals = []
    for j, row in enumerate(rows):
        if qx:
            b, c = (j + 1) % 3, (j - 1) % 3
            q = three(row, F[j], F[b], F[c], 0, 1, cross(rows[b], rows[c]))
            all3 = [q[k] + q[k + 5] + q[k + 10] for k in range(5)]
        for k in range(3):
            i = 8 + 17 * j + 5 * k
            if qx:
                vals.extend(x - y for x, y in zip(all3, V[i : i + 5]))
            else:
                vals.extend(2 * x for x in V[i : i + 5])
            vals.append(486 - V[i] - vals[-5])
    return sum(vals[i] * w for i, w in extra)


def permitted(t, rows):
    return far101(rows[0]) and (t == L or desc(rows[1])[1] <= 41)


def others(t, rows, proof):
    views = []
    x, y, z = rows
    for k in range(3):
        sums = tuple(x[i] + y[(i + k) % 3] + z[(i - k) % 3] for i in range(3))
        p = desc(sums)
        if p in proof.bad:
            return None
        if p not in proof.ts:
            continue
        check(p <= t, "prednostni vrstni red")
        order = sorted(range(3), key=sums.__getitem__, reverse=True)
        a = tuple(
            {3 * r + (i + r * k) % 3: rows[r][(i + r * k) % 3] for r in range(3)}
            for i in order
        )
        B = tuple(tuple(r.values()) for r in a)
        if not permitted(p, B):
            return None
        views.append((p, B, a))
    return views


def scan(proof, t):
    count = Counter()
    peaks = {}
    n = 0
    for rows in grids(t, rule=lambda q: sum(q) < 102 or sum(q) <= 112 and contained(q)):
        if not permitted(t, rows):
            continue
        more = others(t, rows, proof)
        if more is None:
            continue
        n += 1
        val = proof.choices(t, rows)
        if not more:
            for g, x in val.items():
                check(x < 0, (rows, g, x))
                count[g,] += 1
                peaks[g,] = max(x, peaks.get((g,), x))
            continue
        a = tuple(
            {3 * i + j: x for j, x in enumerate(row)} for i, row in enumerate(rows)
        )
        layers = [a] + [c for p, r, c in more]
        choices = [val] + [proof.choices(p, r) for p, r, c in more]
        for labels in product(*choices):
            x = sum(v[g] for v, g in zip(choices, labels))
            for i, g in enumerate(labels):
                for j in range(i):
                    x += proof.pair(layers[i], g, layers[j], labels[j])
            check(x < 0, (rows, labels, x))
            key = tuple(sorted(labels))
            count[key] += 1
            peaks[key] = max(x, peaks.get(key, x))
    print(
        "O",
        proof.o,
        t,
        "mreže",
        n,
        "oznake",
        sum(count.values()),
        "največ 2x",
        2 * max(peaks.values()),
        flush=True,
    )
    for k in sorted(count):
        print(k, count[k], 2 * peaks[k])
    expected = {
        (0, F): (2933724, 4972169),
        (0, G): (2975096, 2975096),
        (0, L): (2955720, 2955720),
        (1, F): (2763769, 4685915),
    }
    check((n, sum(count.values())) == expected[proof.o, t], "pokritje")


def main(parts):
    check(set(parts) <= {"0F", "0G", "0L", "1F"}, "neznana veja")
    old.validate()
    old.verify()
    old.prepare()
    check(len(B196) == 196 and len(BAD) == 202, "vhod")
    check(set(q for q in critical(262) if q >= L) - BAD == {F, G, L}, "prednost")
    for o in (0, 1):
        p = Proof(o)
        for t, name in zip((F, G, L), ("F", "G", "L")):
            if t in p.ts and (not parts or str(o) + name in parts):
                scan(p, t)
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
