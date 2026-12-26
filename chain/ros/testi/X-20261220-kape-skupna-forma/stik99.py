"""Preseki 41 proti 41 dveh smeri (41,40,18) pri 99. Glej STIK99.md."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import sys
import time


V = Path(__file__).resolve().parent
A = V.parent / "X-20261219-kape-kompas" / "astra"
Z = V.parent / "X-20261220-kape-zunaj"
sys.path.insert(0, str(Z))
from ozki101 import jobs
from stik102 import check


def header(mode):
    rows = (Z / "rezultati" / ("ozki101_" + mode + ".txt")).read_text(encoding="ascii")
    return [list(map(int, t.split()[:6])) for t in rows.splitlines()]


def prepare(path):
    text = (A / "stikpqr.cpp").read_text(encoding="utf-8-sig")
    marker = "int main(int argc,char **argv)"
    check(text.count(marker) == 1)
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(text.split(marker)[0])


def one(exe, item):
    j, d, a, lo, L, R, p, q = item
    pr = subprocess.run([exe, "99"], input=p + q, stdout=subprocess.PIPE, check=True)
    stats = list(map(int, pr.stdout.split()))
    check(len(stats) == 10 and stats[:5] == [j, d, L, R, L * R] and stats[-1] == 0)
    return [j, d, a, lo, *stats[2:]]


def generate(mode, exe, workers, first, last, dest):
    start = time.monotonic()
    head = header(mode)
    check(0 <= first < last <= len(head) and 1 <= workers <= 16)
    tasks = set()
    count = 0
    with dest.open("x", encoding="ascii", newline="\n") as out:

        def collect(t):
            nonlocal count
            row = t.result()
            print(*row, file=out, flush=True)
            count += 1
            if count % 25 == 0 or count == last - first:
                print(
                    mode,
                    first,
                    last,
                    count,
                    round(time.monotonic() - start, 1),
                    flush=True,
                )

        with ThreadPoolExecutor(workers) as pool:
            for i, item in enumerate(jobs(mode, min(2, workers))):
                check(list(item[:6]) == head[i])
                if i < first:
                    continue
                if i >= last:
                    break
                tasks.add(pool.submit(one, exe, item))
                if len(tasks) >= 2 * workers:
                    future = next(as_completed(tasks))
                    tasks.remove(future)
                    collect(future)
            for future in as_completed(tasks):
                collect(future)
    check(count == last - first)


CASES = {"15": (0, 250, "15"), "16": (1183, 2128, "16h")}


def verify(mode, source=None):
    begin, end, label = CASES[mode]
    archive = V / "rezultati" / ("stik99_" + label + ".txt")
    head = header(mode)
    check(len(head) == (250 if mode == "15" else 2128))

    def read(path):
        rows = [
            list(map(int, t.split()))
            for t in path.read_text(encoding="ascii").splitlines()
        ]
        check(len(rows) == end - begin)
        rows.sort()
        check([r[:6] for r in rows] == sorted(head[begin:end]))
        for line in rows:
            check(len(line) == 12 and min(line) >= 0)
            j, d, a, lo, L, R, pairs, passed, nodes, tried, near, opened = line
            check(
                d == 4141
                and (
                    (mode == "15" and a == 15)
                    or (mode == "16" and 16 <= a <= 20 and j >= 9)
                )
            )
            check(pairs == L * R and 0 <= near <= passed <= pairs and opened == 0)
            check(nodes >= tried >= passed)
        return rows

    rows = read(archive)
    if source is not None:
        check(read(source) == rows)
    print("Razred", label, "blokov", len(rows), "od", len(head), "obseg", begin, end)
    print(
        "Pari, prešli, vozlišča, oznake, s pričo, odprto",
        *[sum(x) for x in list(zip(*rows))[6:]]
    )


def main():
    if len(sys.argv) == 1:
        for mode in CASES:
            verify(mode)
        print("Le kontrola arhiva. Pregled pri 16 do 20 je delen.")
        return
    if sys.argv[1] == "primerjaj":
        verify(sys.argv[2], Path(sys.argv[3]))
        return
    if sys.argv[1] == "pripravi":
        prepare(Path(sys.argv[2]))
        return
    mode, ex, workers, first, last, dest = sys.argv[1:]
    check(mode in ("15", "16"))
    generate(
        mode,
        str(Path(ex).resolve(strict=True)),
        int(workers),
        int(first),
        int(last),
        Path(dest),
    )


if __name__ == "__main__":
    main()
