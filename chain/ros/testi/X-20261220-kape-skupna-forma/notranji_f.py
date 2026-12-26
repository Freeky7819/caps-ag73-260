"""Spodnja meja za F pri notranjem težišču. Glej NOTRANJI_F.md."""

from collections import Counter
import json
from pathlib import Path
import sys
import prvi_l as l
from prvi_l import E, F, G, check, desc, dot, old, P, U, vh, grids, contained
from prvi_g import B196, far101
from overi_i import critical
from sam_f import CENTERS, FREE, patterns, psd, weights, forms
from sop_h import energy

MARKS = (E, F, G)
ROWS = ({2: 0}, {1: 1, 2: 2}, {1: 3, 2: 4})
BOUND = 1


def lower(t, local, s):
    """Devetkrat spodnja meja tabele in produktov. Vsi rangi so dovoljeni."""
    _, z, amp = local
    total = -4 * ((243 if s else 0) * sum(z[:27]) + (121 if s else 364) * sum(z[27:]))
    for i, c in enumerate(P):
        vals = [0] * 6
        for j, u in enumerate(U):
            q = dot(c, u)
            vals[q] += z[j]
            vals[q + 3] += z[27 + j]
        prices = []
        for v, r, h0 in forms(s):
            val = sum(a * b for a, b in zip(vals, v))
            for k, w in amp:
                if k // 3 == i:
                    val += 9 * w * energy(*r, t[k % 3], h0)
            prices.append(val)
        total += min(prices)
    check(total >= 0, ("tabela", t, s, total))
    return total


def permitted(t, rows):
    return far101(rows[0]) and (far101(rows[1]) if t == E else desc(rows[1])[1] <= 41)


def others(t, rows):
    x, y, z = rows
    views = []
    for k in range(3):
        sums = tuple(x[i] + y[(i + k) % 3] + z[(i - k) % 3] for i in range(3))
        p = desc(sums)
        if p in B196:
            return None
        if p not in MARKS:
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
        views.append((MARKS.index(p), B, a))
    return views


class Proof:
    def __init__(self):
        c = json.loads(
            Path(__file__).with_name("notranji_f.json").read_text(encoding="utf-8")
        )
        self.local = c["local"]
        self.Q = c["gram"]
        self.T = c["T"]
        self.R = c["R"]
        check(
            c["bound"] == BOUND
            and len(self.R) == len(self.T) == len(self.local) == 3
            and len(self.Q) == 5,
            "glava",
        )
        check(all(type(x) == int and x >= 0 for x in self.R), "cene štetja")
        check(all(len(t) == 3 and all(type(x) == int for x in t) for t in self.T), "T")
        psd(self.Q)
        u = [
            [262 * (a == (t[1] - t[2]) % 3) - t[a] for a in ri]
            for t, ri in zip(MARKS, ROWS)
        ]
        check(u == [[202], [-100, -61], [163, -62]], "težišče")
        psd(
            [
                [
                    sum(
                        x * y * self.Q[i][j]
                        for i, x in zip(ROWS[g].values(), u[g])
                        for j, y in zip(ROWS[h].values(), u[h])
                    )
                    - 261 * self.T[g][h]
                    for h in range(3)
                ]
                for g in range(3)
            ]
        )
        self.amp = []
        self.diag = []
        for g, t in enumerate(MARKS):
            w, z, a = self.local[g]
            weights(w, 64, FREE)
            weights(a, 39)
            check(len(z) == 54 and all(type(x) == int for x in z), "odčitki")
            W = dict(w)
            check(not W.get(62) and (t != E or not W.get(63)), "veliki sloji")
            low = min(
                W.get(61, 0)
                + s * W.get(7, 0)
                + sum(x * W.get(i, 0) for x, i in zip(p, CENTERS))
                for s, p in patterns(t, 1)
            )
            check(low >= 0, ("točke", g, low))
            bounds = [lower(t, self.local[g], s) for s in (0, 1)]
            check(bounds == c["bounds"][g], "spodnji meji")
            print(
                "oznaka",
                g,
                t,
                "vzorci",
                len(patterns(t, 1)),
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
                    self.Q[j][k] * t[r] * (262 * (r == s) - t[s])
                    for r, j in ROWS[g].items()
                    for s, k in ROWS[g].items()
                )
                - self.T[g][g]
                + self.R[g] * (BOUND - (t == F))
            )

    def pair(self, g, A, h, B):
        a, b = MARKS[g], MARKS[h]
        tot = -self.T[g][h]
        for i, k in ROWS[g].items():
            for j, r in ROWS[h].items():
                common = A[i].keys() & B[j].keys()
                check(len(common) == 1, "stik dveh premic")
                q = A[i][next(iter(common))]
                tot += self.Q[k][r] * (262 * q - a[i] * b[j])
        return 364 * (2 * tot - self.R[g] * (b == F) - self.R[h] * (a == F))

    def local_price(self, g, rows):
        t = MARKS[g]
        index, V = l.data(t, rows)
        a, b, _ = desc(rows[1])
        V.extend(
            (
                1 - 364 * (max(rows[0]) >= 41),
                1 - 364 * (a >= (41 if t == E else 42)),
                243,
                0,
                1 - 364 * (a == b == 41),
            )
        )
        en = tuple(vh(r)[0] for r in rows)
        w, z, _ = self.local[g]
        return (
            z[index]
            + sum(wi * V[i] for i, wi in w)
            + sum(k * e for k, e in zip(self.amp[g][index % 27], en))
        )

    def twice(self, g, rows):
        p = self.local_price(g, rows)
        return (
            2 * self.diag[g]
            + p
            + (self.local_price(g, (rows[1], rows[0], rows[2])) if MARKS[g] == E else p)
        )


def scan(proof, t):
    count = Counter()
    peaks = {}
    g = MARKS.index(t)
    for rows in grids(t, rule=lambda q: sum(q) < 102 or sum(q) <= 112 and contained(q)):
        if not permitted(t, rows):
            continue
        more = others(t, rows)
        if more is None:
            continue
        x = proof.twice(g, rows)
        key = (g,)
        if more:
            a = tuple(
                {3 * i + j: x for j, x in enumerate(r)} for i, r in enumerate(rows)
            )
            layers = [(g, rows, a)] + more
            key = tuple(sorted(h for h, _, _ in layers))
            for i, (h, r, B) in enumerate(layers):
                if i:
                    x += proof.twice(h, r)
                for j in range(i):
                    k, _, C = layers[j]
                    x += 2 * proof.pair(h, B, k, C)
        check(x < 0, (rows, key, x))
        count[key] += 1
        peaks[key] = max(x, peaks.get(key, x))
    n = sum(count.values())
    print(t, "mreže", n, "največ 2x", max(peaks.values()), flush=True)
    for k in sorted(count):
        print(k, count[k], peaks[k])
    check(n == (2966923, 3034619, 3079504)[g], "pokritje")


def main(parts):
    old.validate()
    old.verify()
    old.prepare()
    check(
        len(B196) == 196
        and set(p for p in critical(262) if p >= G) - B196 == set(MARKS),
        "prednost",
    )
    proof = Proof()
    for part in parts or "EFG":
        scan(proof, {"E": E, "F": F, "G": G}[part])
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
