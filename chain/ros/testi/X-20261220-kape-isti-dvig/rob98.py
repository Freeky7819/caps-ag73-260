"""Kontrolni pregled d=28 in k=14. Tudi če je teža dosežena, štejejo vse nadaljnje obveznosti."""

from collections import Counter
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "X-20261219-kape-kompas" / "astra")
)
from presek import seeds, step, sec, check, outside


def finish(C, D, edges, stats):
    stats["rep", len(C)] += 1
    check(len(C) < 14, "doseženih 14 zunanjih")
    # Še k-len(C) novih dodatkov. Vsak mora biti posamično združljiv.
    good = sum(
        1 for x in outside if x not in C and step(C, D, edges, x, 28) is not None
    )
    stats["vsota", len(C)] += good
    check(good < 14 - len(C), ("preveč nadaljevanj", C, good))


def flat(C, D, edges, need, pool, stats):
    stats["nic", len(C)] += 1
    if need <= 0:
        return finish(C, D, edges, stats)
    if len(pool) < need:
        return
    opts = []
    for i, x in enumerate(pool):
        st = step(C, D, edges, x, 28)
        if st is not None:
            opts.append((x, st))
        if len(opts) + len(pool) - i - 1 < need:
            return
    choices = [x for x, _ in opts]
    for j, (x, (d, e)) in enumerate(opts):
        if len(opts) - j < need:
            break
        flat(C + (x,), d, e, need - 1, choices[j + 1 :], stats)


def positive(C, D, edges, need, pool, mid, stats):
    stats["plus", len(C)] += 1
    if need <= 0:
        flat(C, D, edges, 14 - len(C) + need, mid, stats)
    if len(C) >= 14:
        return
    remaining = sum(w for w, x in pool)
    for j, (w, x) in enumerate(pool):
        if remaining < need:
            break
        remaining -= w
        st = step(C, D, edges, x, 28)
        if st is not None:
            d, e = st
            positive(C + (x,), d, e, need - w, pool[j + 1 :], mid, stats)


def verify(choose=range(18)):
    bases = list(seeds())
    check(len(bases) == 18, "baze")
    allstats = Counter()
    for i in choose:
        x, T = bases[i]
        obj = [(sum(bool(e & T) for e in sec[y]) - 3, y) for y in outside if y != x]
        pos = sorted(((w, y) for w, y in obj if w > 0), reverse=True)
        mid = [y for w, y in obj if w == 0]
        stats = Counter()
        positive((x,), T, [], 1, pos, mid, stats)
        allstats += stats
        print(
            i,
            x,
            [
                sum(v for (c, n), v in stats.items() if c == q)
                for q in ("plus", "nic", "rep", "vsota")
            ],
            flush=True,
        )
    print(sorted(allstats.items()))
    print("OK")


if __name__ == "__main__":
    verify()
