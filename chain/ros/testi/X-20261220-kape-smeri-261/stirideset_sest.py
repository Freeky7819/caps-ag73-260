"""Prvi I pri 261 točkah zahteva vsaj 46 nastopov. Glej STIRIDESET_SEST.md."""

from functools import lru_cache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X-20261220-kape-skupna-forma"))
from prvi_i261 import (
    I,
    EXCEPT,
    mixed,
    cross,
    grids,
    desc,
    check,
    rule,
    rowinfo,
    validate,
)
from sredisce_i import ker

# Prve tri cene za izbrani I s T != 0, drugi dve za T = 0 pri vseh I.
# (indeks referenčnega histograma, uteži, največja cena)
CERT = [
    [
        4,
        {
            "Vx": -4360219,
            "Hx": -86243,
            "Vy": -3042893,
            "Hy": -55253,
            "Vz": -2589726,
            "Hz": -28911,
            "M": -714849,
            "xD": 435898063,
            "yD": 311469937,
            "Fx0": 834119,
            "Fz0": 299939,
            "Kz": 29971,
            "yd": 95613004,
            "Gx1": 724,
            "Fx2": 104530,
            "Gy0": 515,
            "Gy1": 913,
            "Rz0": 30132,
            "Fz1": 80308,
            "Fz2": 368721,
            "Rz2": 64293,
            "both": 33406159,
            "single": 281069152,
            "T": 6303781,
            "n": 66349686,
            "z0": -12377753,
            "z1": 13806469,
        },
        -741199,
    ],
    [
        0,
        {
            "Vx": -8624,
            "Hx": -159,
            "Vy": -6615,
            "Hy": -109,
            "Vz": -6160,
            "Hz": -67,
            "M": -1706,
            "xD": 768561,
            "yD": 470095,
            "Fx0": 797,
            "Kx": 32,
            "yd": 217533,
            "Gx0": 147,
            "Gx1": 24,
            "Gx2": 36,
            "Ry1": 53,
            "Ry2": 39,
            "Rz1": 21,
            "Rz2": 247,
            "both": 207411,
            "single": 102357,
            "T": 15260,
            "n": 166519,
            "z0": 154129,
        },
        -1753642,
    ],
    [
        2,
        {
            "Vx": -131902,
            "Hx": -2615,
            "Vy": -92526,
            "Hy": -1717,
            "Vz": -75238,
            "Hz": -882,
            "M": -21222,
            "xD": 12868258,
            "yD": 10344092,
            "Fx0": 19457,
            "Fz0": 3566,
            "Kz": 1117,
            "yd": 3533029,
            "Rx2": 488,
            "Gy0": 251,
            "Rz0": 1421,
            "Fz2": 6686,
            "Rz2": 229,
            "single": 4571066,
            "T": 181745,
            "n": 1964084,
            "z0": -365830,
            "z1": -6017416,
        },
        -11402201,
    ],
    [
        4,
        {
            "Vx": -1577889,
            "Hx": -31208,
            "Vy": -1257664,
            "Hy": -23542,
            "Vz": -1033778,
            "Hz": -11157,
            "M": -282699,
            "xD": 159246501,
            "yD": 149232660,
            "Fx0": 122116,
            "yd": 77481367,
            "Fy0": 243587,
            "Rz0": 38879,
            "Gz0": 136,
            "both": 17243215,
            "single": 85647675,
            "n": 24726140,
            "z0": -4416152,
            "z1": -1152863,
        },
        -9219674,
    ],
    [
        0,
        {
            "Vx": -4454,
            "Hx": -82,
            "Vy": -3976,
            "Hy": -70,
            "Vz": -3736,
            "Hz": -33,
            "M": -947,
            "xD": 450538,
            "yD": 387047,
            "Fz0": 5045,
            "yd": 137232,
            "Gx0": 179,
            "Gy0": 64,
            "both": 53631,
            "single": 148189,
            "z0": 88059,
            "z1": -25733,
        },
        -71471,
    ],
]
CUTS = {(a, b, c) for a in I for b in I for c in I if desc((a, b, c)) == I}


def histograms():
    for rank in range(7):
        for sign in range(1 + int(rank > 0)):
            v = [3 ** (6 - rank), 0, 0]
            for j in range(rank):
                c = 2 if j == 0 and sign else 1
                v = [v[i] + 2 * v[i - c] for i in range(3)]
            yield tuple(i // 2 for i in v)


def check_cert():
    validate()
    hist = list(histograms())
    check(len(set(hist)) == 13 and all(sum(h) == 364 for h in hist), "histogrami")
    free = {"Vx", "Hx", "Vy", "Hy", "Vz", "Hz", "M", "z0", "z1"}
    terms = free | {"xD", "yD", "both", "single", "yd", "n", "Kx", "Kz"}
    terms |= {a + b + c for a in "FRG" for b in "xyz" for c in "012"}
    for i, (_, w, _) in enumerate(CERT):
        check(set(w) <= terms | ({"T"} if i < 3 else set()), "členi")
        check(
            all(type(v) is int and (k in free or v >= 0) for k, v in w.items()), "uteži"
        )
    return hist


def transverse(A):
    x, y, z = A
    zero_ok = (y[1] - y[2]) % 3 == 0
    count = 0
    a, b, c = x
    d, e, f = y
    g, h, k = z
    cuts = (
        (a + d + g, b + e + h, c + f + k),
        (a + e + k, b + f + g, c + d + h),
        (a + f + h, b + d + k, c + e + g),
    )
    for j, tr in enumerate(cuts):
        if tr not in CUTS:
            continue
        count += 1
        for n in (100, 99):
            i = tr.index(n)
            r = (x[i], y[(i + j) % 3], z[(i - j) % 3])
            if desc(r)[1] > 41:
                return None
            if n == 99 and (r[1] - r[2]) % 3:
                zero_ok = False
    return count, zero_ok


@lru_cache(None)
def fee(i, j, a, p, t):
    w = CERT[i][1]
    key = "xyz"[j]
    v, h = rowinfo(a)[0]
    n = I[j]
    ans = w["V" + key] * v + w["H" + key] * h + w.get("K" + key, 0) * ker(a, t)
    if j < 2:
        ans += w[key + "D"] * (1 - 364 * (max(a) >= 42))
        u = a.count(41)
        if j == 0:
            ans += w.get("both", 0) * (3 - 364 * ((u > 0) + 2 * (u == 2)))
            ans += w["single"] * (1 - 364 * (u > 0))
        else:
            ans += w["yd"] * (1 - 364 * (u == 2))
    for k in range(3):
        site = key + str(k)
        r = a[(p + k * t) % 3]
        F = 364 * r - 121 * n
        ans += w.get("F" + site, 0) * F
        ans += w.get("R" + site, 0) * (
            546 * r * (r - 1) - 60 * n * (n - 1) - (n - 1) * F
        )
    return ans


def main():
    hist = check_cert()
    pairs = []
    for _, w, _ in CERT:
        pairs.append(
            [
                ("xyz".index(s[1]), int(s[2]), v)
                for s, v in w.items()
                if s.startswith("G")
            ]
        )
    counts = [0, 0]
    best = [None] * len(CERT)
    total = 0
    for A in grids(I, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = A
        if desc(x)[1] > 41 or desc(y)[1] > 41:
            continue
        result = transverse(A)
        if result is None:
            continue
        u, zero_ok = result
        counts[0] += 1
        counts[1] += zero_ok
        t = (y[1] - y[2]) % 3
        px = (x[1] - x[2]) % 3
        pz = (z[2] - z[1]) % 3
        p = (px, (-px - pz) % 3, pz)
        M = mixed(I, A)
        H = cross(y, z), cross(z, x), cross(x, y)
        qx = (100 - x[px]) % 3
        qs = (261 - x[px] - y[p[1]] - z[pz]) % 3
        for i in range(5 if zero_ok else 3):
            ref, w, _ = CERT[i]
            value = fee(i, 0, x, px, t) + fee(i, 1, y, p[1], t) + fee(i, 2, z, pz, t)
            value += w["M"] * M + w.get("n", 0) * (45 - 1 - 364 * u)
            value += w.get("T", 0) * (121 - 364 * (t == 0))
            for j, k, weight in pairs[i]:
                value += weight * (
                    364 * H[j][(p[j] + k * t) % 3]
                    - 121 * I[(j + 1) % 3] * I[(j + 2) % 3]
                )
            q = qx if i < 3 else qs
            value += w["z0"] * (364 * (q == 0) - hist[ref][0])
            value += w.get("z1", 0) * (364 * (q == 1) - hist[ref][1])
            check(value < 0, (i, A, value))
            if best[i] is None or value > best[i]:
                best[i] = value
    print("I", I, "osnovne mreže", total, "dopustne", counts)
    check(total == 3453384 and counts == [3425166, 1154906], "mreže")
    for group in (range(3), range(3, 5)):
        covered = set()
        for i in group:
            ref, w, target = CERT[i]
            check(best[i] == target, "maksimum")
            reach = []
            for j, (z, o, _) in enumerate(hist):
                # Ista cena po zamenjavi referenčne konstante z dejansko.
                offset = w["z0"] * (hist[ref][0] - z) + w.get("z1", 0) * (
                    hist[ref][1] - o
                )
                if best[i] + offset < 0:
                    reach.append(j)
            print("cena", i, "pri", hist[ref], "največ", best[i], "pokrije", reach)
            covered.update(reach)
        check(covered == set(range(len(hist))), "manjkajoči histogram")
    print("OK, prvi I ima vsaj 46 smeri")


if __name__ == "__main__":
    main()
