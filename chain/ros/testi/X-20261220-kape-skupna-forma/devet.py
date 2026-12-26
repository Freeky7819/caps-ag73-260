"""V primeru brez E nujna množica P in Q v rezu. Glej DEVET.md."""

from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys
import prvi_l as l
from prvi_l import E, F, G, L, H, check, desc, dot, old, P, U, vh, grids, contained
from prvi_g import B196, far101
from overi_i import critical
from sam_f import FREE, CENTERS, psd, lower, weights, shifted

BAD = B196 | {
    E,
    (103, 96, 63),
    (103, 95, 64),
    (103, 94, 65),
    (102, 97, 63),
    (102, 96, 64),
}
CERTS = json.loads(Path(__file__).with_name("devet.json").read_text(encoding="utf-8"))
PRIORITY = (F, G, H, L)
MARKS = (F, F, G, H, L)
ROWS = ({1: 0, 2: 1}, {1: 2, 2: 3}, {1: 4, 2: 5}, {2: 6}, {1: 7, 2: 8})


@lru_cache(None)
def patterns(t, o):
    h = (t[1] - t[2]) % 3
    shift = int(t in (F, H))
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


class Proof:
    def __init__(self, o):
        c = CERTS[o]
        self.o = o
        self.local = c["local"]
        self.ext = c["extra"]
        self.Q = c["gram"]
        self.T = c["T"]
        check(
            o == c["center"]
            and len(self.local) == 5
            and len(self.Q) == 9
            and len(self.T) == 5,
            "glava",
        )
        psd(self.Q)
        check(all(len(t) == 5 and all(type(x) == int for x in t) for t in self.T), "T")
        if o:
            u = [
                {i: 262 * (a == (t[1] - t[2]) % 3) - t[a] for a, i in r.items()}
                for t, r in zip(MARKS, ROWS)
            ]
            psd(
                [
                    [
                        sum(
                            x * y * self.Q[i][j]
                            for i, x in u[g].items()
                            for j, y in u[h].items()
                        )
                        - 261 * self.T[g][h]
                        for h in range(5)
                    ]
                    for g in range(5)
                ]
            )
        else:
            psd([[-b for b in a] for a in self.T])
        weights(self.ext, 54)
        self.amp = []
        self.diag = []
        for g, t in enumerate(MARKS):
            w, z, a = self.local[g]
            weights(w, 64, FREE)
            weights(a, 39)
            check(len(z) == 54 and all(type(x) == int for x in z), "odčitki")
            W = dict(w)
            check(
                (t == H or not W.get(62))
                and (t != L or not W.get(60) and not W.get(63)),
                "veliki sloji",
            )
            low = min(
                W.get(61, 0)
                + s * W.get(7, 0)
                + sum(x * W.get(i, 0) for x, i in zip(p, CENTERS))
                for s, p in patterns(t, o)
            )
            check(low >= 0, ("točke", g, low))
            bounds = [lower(t, g, self.local[g], s) for s in (0, 1)]
            check(bounds == c["bounds"][g], "spodnji meji")
            print(
                "O",
                o,
                "oznaka",
                g,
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
                    self.Q[j][k] * t[r] * (262 * (r == s) - t[s])
                    for r, j in ROWS[g].items()
                    for s, k in ROWS[g].items()
                )
                - self.T[g][g]
            )

    def pair(self, A, g, B, h):
        a, b = MARKS[g], MARKS[h]
        tot = -self.T[g][h]
        for i, k in ROWS[g].items():
            for j, r in ROWS[h].items():
                common = A[i].keys() & B[j].keys()
                check(len(common) == 1, "stik dveh premic")
                q = A[i][next(iter(common))]
                tot += self.Q[k][r] * (262 * q - a[i] * b[j])
        return 4 * 364 * tot

    def choices(self, t, rows, swap=True):
        index, V = l.data(t, rows)
        a, b, _ = desc(rows[0])
        c, d, _ = desc(rows[1])
        if t != H:
            V[23] = 364 * (a == 40 and b >= 39)
            V[24] = 8 - V[23]
        V.extend(
            (
                1 - 364 * (a >= (42 if t == H else 41)),
                1 - 364 * (c >= 42),
                243,
                1 - 364 * (a == b == 41),
                1 - 364 * (c == d == 41),
            )
        )
        en = tuple(vh(r)[0] for r in rows)
        qx = (index // 9) % 3
        labels = ((0,) if qx == 1 else (0, 1)) if t == F else (MARKS.index(t),)
        prices = {}
        for g in labels:
            w, z, _ = self.local[g]
            val = self.diag[g] + z[index] + sum(wi * V[i] for i, wi in w)
            val += sum(k * e for k, e in zip(self.amp[g][index % 27], en))
            if g == 1:
                val += shifted(rows, qx, V, self.ext)
            if t != H:
                val *= 2
            elif swap:
                val += self.choices(t, (rows[1], rows[0], rows[2]), False)[g]
            prices[g] = val
        return prices


def permitted(t, rows):
    first = desc(rows[0])[1] <= 41 if t == H else far101(rows[0])
    return first and (t == L or desc(rows[1])[1] <= 41)


def others(t, rows, proof):
    views = []
    x, y, z = rows
    for k in range(3):
        sums = tuple(x[i] + y[(i + k) % 3] + z[(i - k) % 3] for i in range(3))
        p = desc(sums)
        if p in BAD or t == L and p == H:
            return None
        if p not in PRIORITY:
            continue
        check(PRIORITY.index(t) <= PRIORITY.index(p), "prednostni vrstni red")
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
    for rows in grids(
        t,
        rule=lambda q: sum(q) < 102 or sum(q) <= 112 and contained(q),
        exceptions=(L,) if t == H else (),
    ):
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
        max(peaks.values()),
        flush=True,
    )
    for k in sorted(count):
        print(k, count[k], peaks[k])

    expected = {
        F: (2929831, 4965252),
        G: (2971229, 2971229),
        H: (2929327, 2929327),
        L: (2932508, 2932508),
    }
    check((n, sum(count.values())) == expected[t], "pokritje")


def main(parts):
    check(set(parts) <= {str(o) + a for o in (0, 1) for a in "FGHL"}, "neznana veja")
    old.validate()
    old.verify()
    old.prepare()
    check(len(B196) == 196 and len(BAD) == 202, "vhod")
    check(set(q for q in critical(262) if q >= H) - BAD == set(PRIORITY), "prednost")
    for o in (0, 1):
        p = Proof(o)
        for t, name in zip(PRIORITY, "FGHL"):
            if not parts or str(o) + name in parts:
                scan(p, t)
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
