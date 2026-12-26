"""Vhod za osem_std.cpp iz 3936 okvirjev MEJA in standardne 45-kape."""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X-20261219-kape-kompas" / "astra"))
import stars


def check(ok):
    if not ok:
        raise ValueError("osem izbrisov")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("osem_std.py EXE")
    exe = Path(sys.argv[1]).resolve(strict=True)
    file = Path(stars.__file__).with_name("okviri.txt")
    base = [
        tuple(map(int, line.split()))
        for line in file.read_text(encoding="utf-8").splitlines()
    ]
    check(
        len(base) == 3936
        and all(len(b) == 5 and all(0 <= i < 243 for i in b) for b in base)
    )
    choices = stars.allchoices()
    check(len(choices) == 22)
    for a in choices:
        check(len(a) == len(set(a)) == 45 and set(a) <= set(range(243)))
        check(
            all(stars.N[stars.A[x][y]] not in a for i, x in enumerate(a) for y in a[:i])
        )
    frames = [stars.matrix(b) for b in base]
    for f in frames:
        check(f[0] == 0 and set(f) == set(range(243)))
        check(
            all(
                f[stars.A[x][p]] == stars.A[f[x]][f[p]]
                for x in (1, 3, 9, 27, 81)
                for p in range(243)
            )
        )
    data = "".join(" ".join(map(str, row)) + "\n" for row in [*choices, *frames])
    out = subprocess.check_output([str(exe)], input=data.encode("ascii"))
    refl, *nodes = map(int, out.split())
    check(
        refl == 22
        and nodes == [1905002, 239604602, 200526975, 2484144, 9321, 963, 13, 0, 0]
    )
    print("Zrcalni", refl, "drugi", nodes[0])
    print("Vozlišča", sum(nodes), nodes)
    print("OK")


if __name__ == "__main__":
    main()
