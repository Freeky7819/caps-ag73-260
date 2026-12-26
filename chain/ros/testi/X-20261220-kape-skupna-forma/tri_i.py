"""Tri smeri I na eni projektivni premici. Samo celoštevilske omejitve iz FREKVENCE_I.md."""


def main():
    rows = []
    profiles = set()
    for c in range(8):
        for a in range(37):
            b = 62 - a - c
            if not (0 <= b <= a and (a - b) % 3 == 0):
                continue
            d = (75 + 3 * c, 3 * a, 3 * b)
            M = ((37 + c, b, a), (a, c, b), (b, a, 38 + c))
            sizes = (99, 62, 100)
            if (
                tuple(map(sum, M)) != sizes
                or tuple(map(sum, zip(*M))) != sizes
                or tuple(sum(M[i][(-j - i) % 3] for i in range(3)) for j in range(3))
                != sizes
                or tuple(sum(M[i][(i - j) % 3] for i in range(3)) for j in range(3))
                != d
                or len({n % 9 for n in d}) != 1
            ):
                raise ValueError(M)
            rows.append((a, b, c))
            profiles.add(tuple(sorted(d, reverse=True)))
            print(a, b, c, "četrta smer", *d)
    if len(rows) != 21 or len(profiles) != 15:
        raise ValueError((rows, profiles))
    print("Trojic", len(rows), "profilov četrte smeri", len(profiles))


if __name__ == "__main__":
    main()
