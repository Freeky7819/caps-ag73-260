"""Dodaten izračun iz preverjenih maksimumov v globalni_h.py."""

import ast
from pathlib import Path
import subprocess
import sys
from globalni_h import CASES, check


def peaks(repeat):
    here = Path(__file__).resolve().parent
    ref = (here / "rezultati/globalni_h.txt").read_text("utf-8").splitlines()
    if repeat:
        cmd = [sys.executable, "-B", "-X", "utf8", "globalni_h.py"]
        got = subprocess.check_output(cmd, cwd=here, encoding="utf-8")
        check(got.splitlines() == ref, "izpis globalni_h.py")
    rows = [s for s in ref if " pogledov H " in s]
    check(len(rows) == 3 and ref[-1] == "OK", "vhod")
    top = []
    for n, line in enumerate(rows, 1):
        nums, scores = line.split(" največ ")
        check(nums.startswith(f"{n} pogledov H "), "vrstni red")
        a = ast.literal_eval(scores)
        check(len(a) == 8 and all(type(x) is int and x < 0 for x in a), "cene")
        top.append([-x for x in a[-2:]])
    return list(zip(*top))


def solve(m, maxima):
    d = (62 * m) % 262
    out = []
    for (t, weights, *_), (a, b, c) in zip(CASES[-2:], maxima, strict=True):
        w = sum(k for j, k in weights if j == 44)
        g = sum(k for j, k in weights if j == 61)
        budget = 2 * 364 * (w * abs(t - m) * m - g * d * (262 - d))
        coeff = c + 3 * a - 3 * b
        check(coeff > 0, "predznak")
        out.append((budget - a * (365 - m) * m - b * (m * (m - 1) // 2)) // coeff)
    return min(out)


if __name__ == "__main__":
    check(sys.argv[1:] in ([], ["--ponovi"]), "argumenti")
    maxima = peaks(bool(sys.argv[1:]))
    upper = {m: solve(m, maxima) for m in range(51, 87)}
    print("Število H in zgornja meja za šope s tremi H")
    for m, n in upper.items():
        print(m, n)
    check(max(upper.values()) == 23 and upper[51] == upper[86] == 0, "meji")
    check([m for m in upper if upper[m] == 23] == [68], "vrh")
    print("OK")
