"""Pri notranjem težišču in prisotni E je potreben rez z vsaj devet P ali Q."""

import json
from pathlib import Path
import sys
import prvi_l as l
from prvi_l import E, F, G, check, desc, dot, old, P, U, vh
from prvi_g import B196
from overi_i import critical
from sam_f import CENTERS, FREE, patterns, psd, weights, forms
from sop_h import energy
from notranji_f import MARKS, ROWS, scan

CERTS = json.loads(Path(__file__).with_name("devet_e.json").read_text(encoding="utf-8"))


def lower(t, local, s):
    """Devetkrat spodnja meja tabele in produktov. Na 101 točkah je rang vsaj dve."""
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
            if (tuple(c) == (1, 0, 0) or (t == E and tuple(c) == (0, 1, 0))) and r[
                0
            ] < 2:
                continue
            val = sum(a * b for a, b in zip(vals, v))
            for k, w in amp:
                if k // 3 == i:
                    val += 9 * w * energy(*r, t[k % 3], h0)
            prices.append(val)
        total += min(prices)
    check(total >= 0, ("tabela", t, s, total))
    return total


class Proof:
    def __init__(self, id):
        c = CERTS[id]
        self.local = c["local"]
        self.Q = c["gram"]
        self.T = c["T"]
        self.S = ([(1, 1), (-1, 20)], [(1, 21)])[id]
        self.R = c["R"]
        check(len(self.T) == len(self.local) == 3 and len(self.Q) == 5, "glava")
        check(
            len(self.R) == len(self.S)
            and all(
                len(r) == 3 and all(type(x) == int and x >= 0 for x in r)
                for r in self.R
            ),
            "cene štetja",
        )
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
                + sum(s * r[g] * ((t == E) - v) for (s, v), r in zip(self.S, self.R))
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
        return 364 * (
            2 * tot
            + sum(
                s * (r[g] * (b == E) + r[h] * (a == E))
                for (s, v), r in zip(self.S, self.R)
            )
        )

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
        for i in range(2 if t == E else 1):
            j = 23 + 17 * i
            a, b, _ = desc(rows[i])
            V[j] = 364 * (a == 40 and b >= 39)
            V[j + 1] = 8 - V[j]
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


def main(parts):
    old.validate()
    old.verify()
    old.prepare()
    check(
        len(B196) == 196
        and set(p for p in critical(262) if p >= G) - B196 == set(MARKS),
        "prednost",
    )

    check(set(parts) <= {str(u) + p for u in (0, 1) for p in "EFG"}, "argument")
    for u in (0, 1):
        p = Proof(u)
        print("E", p.S, flush=True)
        for t, k in zip(MARKS, "EFG"):
            if not parts or str(u) + k in parts:
                scan(p, t)
    print("OK")


if __name__ == "__main__":
    main(sys.argv[1:])
