"""Kontrola naštevanja mrež s tremi prejšnjimi izidi H264 iz #267."""

from overi_i import grids, desc, check


def classes(q):
    a, b, c = desc(q)
    return b <= 41, c <= 23 or (a <= 41 and b <= 37)


def old_rule(q):
    a, b, c = desc(q)
    n = a + b + c
    return n <= 102 or (
        n <= 112
        and (
            c <= 22
            or (a <= 40 and b <= 36)
            or (
                n == 103
                and b <= 41
                and (12 <= c <= 23 or (c >= 26 and a <= 41 and b <= 37))
            )
        )
    )


def main():
    dd = bd = bb = total = 0
    for x, y, z in grids((100, 100, 64), rule=old_rule):
        total += 1
        dx, bx = classes(x)
        dy, by = classes(y)
        dd += dx and dy
        bd += bx and dy
        bb += bx and by
    print("H264", total, dd, bd, bb)
    check((dd, bd, bb) == (3314316, 2913441, 2616662), "H264")
    print("OK")


if __name__ == "__main__":
    main()
