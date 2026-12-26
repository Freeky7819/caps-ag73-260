"""Nujne frekvence pri prvem I. Glej PRVI_I261.md."""

from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from skupaj_kj import (
    EXCEPT,
    mixed,
    cross,
    grids,
    desc,
    check,
    contained,
    rule,
    norm,
    rowinfo,
    critical,
    K,
    J,
)

I = (100, 99, 62)
CUTS = set(permutations(I))
CORE = {"Vx", "Hx", "Vy", "Hy", "Vz", "Hz", "M"}
# Prag, cela cena in pričakovani maksimum.
CERT = {
    "NN": [
        -1,
        {
            "Vx": -18827,
            "Hx": -188,
            "Vy": -16417,
            "Hy": -76,
            "Vz": -11905,
            "Hz": -153,
            "M": -2836,
            "xN": 4315165,
            "xF": 400239,
            "xO": 166832,
            "yN": 3540804,
            "yF": 689208,
            "yO": 101580,
            "Fx0": 4529,
            "Fz0": 2217,
            "Kx": 90,
            "Uy": 73,
        },
        -363968,
    ],
    "DN": [
        -1,
        {
            "Vx": -2915,
            "Hx": -43,
            "Vy": -5493,
            "Hy": -15,
            "Vz": -3548,
            "Hz": -44,
            "M": -919,
            "xD": 642628,
            "xL": 176746,
            "yN": 1026415,
            "yF": 273075,
            "yO": 24213,
            "Fx0": 1156,
            "L": 3738,
            "Ux": 82,
        },
        -2689274,
    ],
    "ND0": [
        90,
        {
            "Vx": -625190,
            "Hx": -3105,
            "Vy": -404288,
            "Hy": -5264,
            "Vz": -570465,
            "Hz": -7106,
            "M": -129194,
            "xN": 123272256,
            "xF": 22013396,
            "xO": 3896552,
            "yD": 63701312,
            "Fx0": 82554,
            "Fz0": 214213,
            "Ux": 4056,
            "Ky": 10599,
            "yd": 15654294,
            "rx1": 227,
            "Fx2": 4966,
            "Fy0": 105861,
            "Gy0": 10991,
            "Fy1": 25822,
            "Fy2": 2901,
            "Fz1": 44279,
            "Fz2": 1954,
            "extra": 4971570,
        },
        -4353948,
    ],
    "ND1": [
        34,
        {
            "Vx": -6470636,
            "Hx": -30208,
            "Vy": -3536560,
            "Hy": -46879,
            "Vz": -4284451,
            "Hz": -51527,
            "M": -1085780,
            "xN": 1377604619,
            "xF": 245347424,
            "xO": 41685402,
            "yD": 554249340,
            "Fx0": 1884438,
            "Fz0": 1274963,
            "Ux": 34544,
            "Ky": 11361,
            "Kz": 123484,
            "yd": 78261254,
            "Rx0": 118736,
            "Fx2": 270185,
            "Rx2": 27993,
            "Gy0": 3560,
            "Gy1": 40480,
            "ry2": 1231,
            "Gz0": 21285,
            "Fz1": 720836,
            "Gz2": 16973,
            "extra": 46733109,
        },
        -12747234,
    ],
    "ND2": [
        4,
        {
            "Vx": -6397391,
            "Hx": -37398,
            "Vy": -3594717,
            "Hy": -51511,
            "Vz": -4182999,
            "Hz": -52349,
            "M": -1045506,
            "xN": 1314778285,
            "xF": 216922591,
            "xO": 41128118,
            "yD": 346404556,
            "Fx0": 2030973,
            "Fz0": 1256093,
            "Ux": 13564,
            "Ky": 19271,
            "Kz": 91978,
            "yd": 188994476,
            "Rx0": 113110,
            "Rx2": 6500,
            "Gy1": 41755,
            "ry2": 1478,
            "Gz0": 21570,
            "Fz1": 840707,
            "Gz1": 15598,
            "extra": 48534797,
        },
        -969666,
    ],
    "DD0": [
        21,
        {
            "Vx": -115847,
            "Hx": -2315,
            "Vy": -87799,
            "Hy": -1604,
            "Vz": -79836,
            "Hz": -783,
            "M": -20678,
            "xD": 13207628,
            "yD": 10750940,
            "Fx0": 35207,
            "Fz0": 3311,
            "Kx": 152,
            "Ky": 2205,
            "Kz": 70,
            "yd": 5075230,
            "Gy1": 74,
            "Fy2": 1467,
            "Gy2": 110,
            "Fz2": 7649,
            "Rz2": 1193,
            "both": 1166473,
            "single": 6961415,
            "extra": 2109295,
        },
        -691715,
    ],
    "DDw": [
        18,
        {
            "Vx": -1737533,
            "Hx": -34653,
            "Vy": -1335652,
            "Hy": -24308,
            "Vz": -1232378,
            "Hz": -11845,
            "M": -315549,
            "xD": 241932164,
            "xL": 69167964,
            "yD": 158894159,
            "Fx0": 503187,
            "Fz0": 113357,
            "Kx": 252,
            "Ky": 32622,
            "Kz": 5441,
            "yd": 77668667,
            "Fy0": 78201,
            "Gy0": 7408,
            "Fy2": 37001,
            "Gy2": 4653,
            "Fz1": 3594,
            "Fz2": 75801,
            "Rz2": 20287,
            "both": 6459609,
            "extra": 32276975,
        },
        -4435637,
    ],
}


def validate():
    check(sorted(critical(261) - EXCEPT)[:3] == [K, J, I], "prvi profili")
    lower = {"NN": -1, "DN": -1, "ND0": 90, "ND1": 34, "ND2": 4, "DD0": 21, "DDw": 18}
    check({m: r[0] for m, r in CERT.items()} == lower, "veje")
    for mode, (bound, w, best) in CERT.items():
        check(best < 0 and CORE <= set(w), "cena")
        allowed = CORE | {"L"} | {"K" + i for i in "xyz"} | {"U" + i for i in "xy"}
        allowed |= {p + i + j for p in "FRrG" for i in "xyz" for j in "012"}
        for i, k in zip("xy", mode[:2]):
            allowed |= {
                i + q for q in ("NFO" if k == "N" else ("DL" if i == "x" else "Dd"))
            }
        if mode[0] == "D":
            allowed.add("both")
        if mode == "DD0":
            allowed.add("single")
        if bound >= 0:
            check(w["extra"] > 0, "dodatna predpostavka")
            allowed.add("extra")
        check(
            set(w) <= allowed
            and all(type(v) is int and (q in CORE or v >= 0) for q, v in w.items()),
            "predznaki",
        )


@lru_cache(None)
def row(mode, j, q, p, d):
    w = CERT[mode][1]
    i = "xyz"[j]
    n = I[j]
    V, H = rowinfo(q)[0]
    cost = w["V" + i] * V + w["H" + i] * H
    if j < 2:
        a, b, c = desc(q)
        if mode[j] == "N":
            if not contained(q):
                return
            cost += w.get(i + "N", 0) * (364 * (c <= 22) - 56)
            cost += w.get(i + "F", 0) * (364 * max(0, 22 - c) - 11 * (112 - n) + 9)
            cost += w.get(i + "O", 0) * (364 * (c if c <= 22 else a) - 121 * n)
        else:
            if b > 41:
                return
            cost += w.get(i + "D", 0) * (1 - 364 * (a >= 42))
            h = q.count(41)
            if j == 0:
                cost += w.get("xL", 0) * (3 - 364 * h)
                cost += w.get("both", 0) * (3 - 364 * ((h >= 1) + 2 * (h == 2)))
                cost += w.get("single", 0) * (1 - 364 * (h >= 1))
            else:
                cost += w.get("yd", 0) * (1 - 364 * (h == 2))
    L = 364 * (d == 0)
    ker = L * (norm(q) - n) + 121 * n - n * (243 - n) // 2
    cost += w.get("K" + i, 0) * ker + w.get("U" + i, 0) * ((364 - L) * 39 - ker)
    for k in range(3):
        key = i + str(k)
        a = q[(p + k * d) % 3]
        F = 364 * a - 121 * n
        R = 546 * a * (a - 1) - 60 * n * (n - 1) - (n - 1) * F
        cost += w.get("F" + key, 0) * F + w.get("R" + key, 0) * R
        cost += w.get("r" + key, 0) * ((n // 2) * (243 - F) - R)
    return cost


def main():
    validate()
    count = Counter()
    best = {}
    total = 0
    glist = {
        mode: [
            ("xyz".index(s[1]), int(s[2]), v) for s, v in w.items() if s.startswith("G")
        ]
        for mode, (_, w, _) in CERT.items()
    }
    for Q in grids(I, rule=rule, exceptions=EXCEPT):
        total += 1
        x, y, z = Q
        a, b, c = x
        e, f, g = y
        u, v, w = z
        cuts = (
            (a + e + u, b + f + v, c + g + w),
            (a + f + w, b + g + u, c + e + v),
            (a + g + v, b + e + w, c + f + u),
        )
        times = 1 + 364 * sum(T in CUTS for T in cuts)
        sx = (b - c) % 3
        sz = (w - v) % 3
        p = (sx, (-sx - sz) % 3, sz)
        d = (f - g) % 3
        M = mixed(I, Q)
        H = (cross(y, z), cross(z, x), cross(x, y))
        for mode, (bound, W, expect) in CERT.items():
            first = row(mode, 0, x, sx, d)
            if first is None:
                continue
            second = row(mode, 1, y, p[1], d)
            if second is None:
                continue
            cost = (
                first
                + second
                + row(mode, 2, z, sz, d)
                + W["M"] * M
                + W.get("L", 0) * (364 * (d == 0) - 121)
            )
            for i, k, weight in glist[mode]:
                j = (i + 1) % 3
                l = (i + 2) % 3
                cost += weight * (364 * H[i][(p[i] + k * d) % 3] - 121 * I[j] * I[l])
            if bound >= 0:
                z0 = times
                if mode == "ND1":
                    z0 = 364 * y.count(41)
                if mode == "ND2":
                    z0 = 364 * (desc(y) == (41, 40, 18))
                cost += W["extra"] * (bound - z0)
            check(cost < 0, (Q, mode, cost))
            count[mode] += 1
            if mode not in best or cost > best[mode]:
                best[mode] = cost
    print("I", I, "mreže", total)
    for mode, (bound, _, expect) in CERT.items():
        print(mode, count[mode], best[mode], "izključena meja", bound)
        check(best[mode] == expect, "maksimum")
    check(total == 3453384, "število mrež")
    print("OK")


if __name__ == "__main__":
    main()
