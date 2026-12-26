"""Prvi profil H pri 262 točkah. Vhodi in razlaga so v PRVI_H.md."""

from collections import Counter
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "X-20261220-kape-isti-dvig"
sys.path.insert(0, str(OLD))
from overi_i import grids, check, desc, vh
from rob262 import H, validate
from popolni import verify
from visoki import contained
from rang_h import charges, bin_index, dot
from izotropne import prepare
from sop_h import lower, views, overlap, P, U, SWAP

COST, TABLE, AMP, DUAL = [
    [
        [0, -564244],
        [1, -10662],
        [2, -564244],
        [3, -10662],
        [4, -304437],
        [5, -3815],
        [6, -96425],
        [7, 258361983],
        [25, 157053],
        [30, 42085],
        [35, 38012],
        [47, 392245],
        [52, 40694],
        [60, 124341237],
        [61, 11460],
        [63, 41325215],
    ],
    [
        30028514534,
        30265941888,
        30425827758,
        30207316784,
        30403000476,
        30542730485,
        30120013552,
        30377596767,
        30475583114,
        32069466904,
        32306894258,
        32446624267,
        32228113294,
        32443952846,
        32583682855,
        32160965923,
        32398393277,
        32516535484,
        31059065556,
        31316648771,
        31456378781,
        31237867807,
        31433551498,
        31593437368,
        31170720436,
        31408147790,
        31506134136,
        -63921911226,
        -63830737725,
        -63538177497,
        -63887804101,
        -63734731076,
        -63483914511,
        -63954951472,
        -63822034308,
        -63509318219,
        -61901114716,
        -61789785354,
        -61497225126,
        -61846851730,
        -61713934567,
        -61442962140,
        -61913999101,
        -61781081938,
        -61488521710,
        -62891360203,
        -62800186702,
        -62487470613,
        -62837097217,
        -62704180054,
        -62453363488,
        -62924400449,
        -62771327425,
        -62478767196,
    ],
    [[1, 490711], [2, 2360058], [5, 1043642], [12, 12808273], [14, 2094514]],
    [],
]
EXCL = {(106, 96, 60), (108, 96, 58), (111, 95, 56)}


def price(rows):
    x, y, z = rows
    a, b = bin_index(rows), bin_index((y, x, z))
    v = charges(rows)
    v[61] = overlap(rows)
    t = TABLE[a] + TABLE[b] + sum(w * (v[i] + v[SWAP[i]]) for i, w in COST)
    e = [vh(r)[0] for r in rows]
    for j, m in ((a, (0, 1, 2)), (b, (1, 0, 2))):
        for k, w in AMP:
            if not dot(U[j % 27], P[k // 3]):
                t += w * e[m[k % 3]]
    return t


def transverse(rows):
    x, y, z = rows
    for k in range(3):
        yield desc(x[i] + y[(i + k) % 3] + z[(i - k) % 3] for i in range(3))


def main():
    validate()
    verify()
    prepare()
    check(H == (100, 100, 62) and not DUAL, "vhod")
    # 'center' v lower pusti vse tipe. V ceni V[47] ostane nespremenjen.
    print("Spodnja meja 9x", lower(COST, TABLE, AMP, DUAL, "center"), flush=True)
    count = Counter()
    fail = Counter()
    peaks = {}
    for rows in grids(
        H,
        rule=lambda q: sum(q) < 103 or (sum(q) <= 112 and contained(q)),
        exceptions={(108, 96, 58)},
    ):
        if any(desc(r)[1] > 41 for r in rows[:2]):
            continue
        L = list(views(rows))
        if any(desc(r)[1] > 41 for X in L[1:] for r in X[:2]):
            continue
        n = len(L)
        score = sum(price(X) for X in L)
        count[n] += 1
        if score >= 0:
            blocked = tuple(sorted(EXCL.intersection(transverse(rows))))
            check(blocked, (rows, score))
            fail[blocked] += 1
        else:
            peaks[n] = max(peaks.get(n, score), score)
    check(count == {1: 3708694, 2: 21654, 3: 58}, "mreže")
    for n in sorted(count):
        print("Pogledov H", n, "mrež", count[n], "najvišja negativna cena", peaks[n])
    for key in sorted(fail):
        print("Nenegativna cena, prečno", key, "mrež", fail[key])
    check(
        fail == {((106, 96, 60),): 10, ((108, 96, 58),): 8, ((111, 95, 56),): 4},
        "izjeme",
    )
    print("Ob vhodih PRVI_H.md je prvi H izključen.")
    print("OK")


if __name__ == "__main__":
    main()
