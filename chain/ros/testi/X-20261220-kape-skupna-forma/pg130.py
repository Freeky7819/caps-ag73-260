"""Simetrične kape iz PG130.md. Samostojen celoštevilski pregled."""

from collections import Counter
from itertools import product

W = (-2922, -55, -918, -324, 15417, 1422, 5400)


def check(ok, item):
    if not ok:
        raise ValueError(item)


def hill():
    # Koordinate iz popolni.py. Ta del potrebujemo le pri poti prek P102.
    V = list(product(range(3), repeat=6))
    supports = {
        tuple(map(int, s)) for s in "123 124 135 146 156 236 245 256 345 346".split()
    }
    H = set()
    for v in V:
        s = tuple(i + 1 for i, t in enumerate(v) if t)
        if s in supports or len(s) == 6 and v.count(2) % 2 == 0:
            H.add(v)
    check(len(H) == 112 and all(tuple(-a % 3 for a in v) in H for v in H), "Hill")
    D = Counter(
        tuple((a - b) % 3 for a, b in zip(u, v)) for u in H for v in H if u != v
    )
    check(all(D[v] == (1 if v in H else 20) for v in V if any(v)), "razlike")
    # Za v v H daje edino razliko (-v)-v. Vsaka nedegenerirana trojica v H
    # z vsoto nič bi dala drugo predstavitev take razlike.
    print(
        "Hill, število neničelnih razlik po večkratnosti",
        sorted(Counter(D.values()).items()),
    )


def global_bound():
    # (r+38)(r-4)(r-7) za r=262-3n.
    n = 262
    moments = (1093, -n // 2, n * (2187 - n) // 2, n * (2187 - n * n) // 2)
    s = sum(x * y for x, y in zip((1064, -390, 27, 1), moments))
    check(s == -683100, s)
    check(
        all((r + 38) * (r - 4) * (r - 7) >= 0 for r in range(-38, 263, 3)), "predznak"
    )
    print("Vsota polinoma", s)


def forms():
    largest = 0
    for rank in range(7):
        for d in range(1 + int(rank > 0)):
            h = [3 ** (6 - rank), 0, 0]
            for i in range(rank):
                a = 2 if i == 0 and d else 1
                h = [h[j] + 2 * h[j - a] for j in range(3)]
            check(sum(h) == 729, "število vektorjev")
            largest = max(largest, h[1] // 2 + 2 * (h[2] // 2))
    check(largest == 486, largest)
    print("Največja vsota vrednosti kvadratne forme", largest)


def v(x):
    a, b, c = x
    return a * a + b * b + c * c - a * b - b * c - c * a


def score(x, u):
    n, m = 101, 60
    a, b, c = x
    z0 = m - 2 * u
    r = sum(t * t for t in x)
    h = (3 * a - n) * (3 * b - n) * (3 * c - n)
    p = n * (b - c) % 3
    q = (n - x[p] + m - z0) % 3
    data = (
        364 * v(x) - n * (729 - n) // 2,
        364 * h - n * (729 - n * n),
        364 * v((z0, u, u)) - m * (729 - m) // 2,
        364 * (z0 * r + u * (n * n - r)) - 121 * n * n * m,
        364 * z0 - 121 * m,
        364 * x[p] - 121 * n,
        486 - 364 * q,
    )
    return sum(a * b for a, b in zip(W, data))


def local():
    histogram = Counter()
    for c in range(46):
        for b in range(c, 46):
            a = 101 - b - c
            if not b <= a <= 45:
                continue
            for u in range(c + 1):
                if not 0 <= 60 - 2 * u <= 45:
                    continue
                x = (a, b, c)
                z = score(x, u)
                check(z < 0, (x, u, z))
                histogram[z] += 1
    n = sum(histogram.values())
    top = max(histogram)
    check((n, top) == (1909, -162), (n, top))
    print("Razporeditve", n, "največja cena", top, "pojavitev vrha", histogram[top])


if __name__ == "__main__":
    hill()
    global_bound()
    forms()
    local()
    print("OK")
