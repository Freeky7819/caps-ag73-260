"""Par 45-kap do osem izbrisov. Za podlago potrebujemo še maso okvirjev iz MEJA."""

from pathlib import Path
import sys
import itertools as it
import numpy as np
from numba import njit
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "X-20261219-kape-kompas" / "astra")
)
import stars

du = np.uint64
one = du(1)


def check(test, why):
    if not test:
        raise ValueError(why)


def third(k):
    V = np.array(list(it.product(range(3), repeat=k)), np.int16)
    return (((-V[:, None] - V[None, :]) % 3) @ (3 ** np.arange(k)[::-1])).astype(
        np.int32
    )


def cap(X, T):
    return len(set(X)) == len(X) and np.count_nonzero(
        np.isin(T[np.ix_(X, X)], X)
    ) == len(X)


def ref45():
    ms = [
        tuple(map(int, l.split()))
        for l in Path(stars.__file__).with_name("okviri.txt").read_text().splitlines()
    ]
    check(len(ms) == 3936, "okviri")
    return np.array([stars.matrix(m) for m in ms], np.int32), np.array(
        stars.allchoices(), np.int32
    )


# Vsak seznam je eno število, ki bi ga lahko sprostili z izbrisi.
# C so dolžine, X in Y sta disjunktni strani grafa predstavitev.
# Lestvico vrstimo po dolžini samo ob vstopu, nato ohranimo vrstni red.


@njit
def izwalk(C, X, Y, s, need, left, lev, counts):
    counts[lev] += 1
    if need <= 0:
        return True
    if s < need or not left:
        return False
    x = du(0)
    y = du(0)
    miss = 0
    for j in range(s):
        for i in range(C[lev, j]):
            v = X[lev, j, i]
            w = Y[lev, j, i]
            if ((x & v) | (y & w)) == 0:
                x |= v
                y |= w
                break
        else:
            miss += 1
            if miss >= need:
                break
    if miss < need:
        return False
    for j in range(s - need + 1):
        d = C[lev, j]
        if d > left:
            continue
        x = du(0)
        y = du(0)
        for i in range(d):
            x |= X[lev, j, i]
            y |= Y[lev, j, i]
        z = 0
        demand = need + d - 1
        for h in range(j + 1, s):
            cnt = 0
            for i in range(C[lev, h]):
                v = X[lev, h, i]
                w = Y[lev, h, i]
                if not ((x & v) | (y & w)):
                    X[lev + 1, z, cnt] = v
                    Y[lev + 1, z, cnt] = w
                    cnt += 1
            if cnt == 0:
                demand -= 1
            elif cnt <= left - d:
                C[lev + 1, z] = cnt
                z += 1
        # Obvezna je le ena stran vsakega roba. Obe odpišemo iz vseh preostalih seznamov.
        if izwalk(C, X, Y, z, demand, left - d, lev + 1, counts):
            return True
    return False


@njit
def isp45(U, V, T):
    for y in V:
        t = T[U[0], y]
        for x in U:
            z = T[x, t]
            if not (z in V):
                break
        else:
            return True
    return False


@njit(nogil=True)
def iztest(U, F, T, target=9, budget=8):
    counts = np.zeros(10, np.int64)
    C = np.empty((9, 243), np.int32)
    X = np.empty((9, 243, 8), np.uint64)
    Y = np.empty_like(X)
    C0 = np.empty(243, np.int32)
    A = np.empty((243, 8), np.uint64)
    B = np.empty_like(A)
    v = np.empty(45, np.int32)
    rank = np.empty(10, np.int32)
    mirror = 0
    other = 0
    for f in range(len(F)):
        for i in range(len(U)):
            for j in range(len(U)):
                C0[:] = 0
                for l in range(45):
                    v[l] = F[f, U[j, l]]
                for k in range(45):
                    x = U[i, k]
                    for l in range(45):
                        p = T[x, v[l]]
                        a = C0[p]
                        if a < budget:
                            A[p, a] = one << du(k)
                            B[p, a] = one << du(l)
                        C0[p] += 1
                rank[:] = 0
                for t in range(243):
                    if C0[t] <= budget:
                        rank[C0[t] + 1] += 1
                free = rank[1]
                if free == 22 and isp45(U[i], v, T):
                    # Osem izbrisov ne sprosti nobenega dodatnega mesta.
                    for t in range(243):
                        if C0[t] > 0 and C0[t] < 9:
                            return counts, mirror, other, (f, i, j, -2)
                        if C0[t] == 0:
                            for q in range(t):
                                if C0[q] == 0 and C0[T[t, q]] == 0:
                                    return counts, mirror, other, (f, i, j, -3)
                    mirror += 1
                    continue
                rank[1] = 0
                for r in range(1, budget + 1):
                    rank[r + 1] += rank[r]
                for t in range(243):
                    d = C0[t]
                    if d == 0 or d > budget:
                        continue
                    p = rank[d]
                    rank[d] += 1
                    C[0, p] = d
                    for k in range(d):
                        X[0, p, k] = A[t, k]
                        Y[0, p, k] = B[t, k]
                if izwalk(
                    C,
                    X,
                    Y,
                    rank[budget + 1],
                    np.int64(target - free),
                    np.int64(budget),
                    np.int64(0),
                    counts,
                ):
                    return counts, mirror, other, (f, i, j, free)
                other += 1
    return counts, mirror, other, (-1, -1, -1, 0)


def main(jobs=1):
    check(1 <= jobs <= 8, "niti")
    T = third(5)
    F, U = ref45()
    check(F.shape == (3936, 243) and U.shape == (22, 45), "vhod")
    check(all(set(f) == set(range(243)) for f in F), "bijekcije")
    check(all(cap(x, T) for x in U), "45-kape")
    check(
        all(np.array_equal(f[T[b]], T[f[b], f]) for f in F for b in (1, 3, 9, 27, 81)),
        "afine preslikave",
    )
    # Generatorski pogoj pri afini preslikavi dodatno preverimo za ničlo.
    check(np.all(F[:, 0] == 0), "linearnost")
    with ThreadPoolExecutor(jobs) as pool:
        parts = [
            pool.submit(iztest, U, F[start : start + 82], T, 9, 8)
            for start in range(0, len(F), 82)
        ]
        reports = [p.result() for p in parts]
    for i, (_, _, _, err) in enumerate(reports):
        check(err == (-1, -1, -1, 0), (i, err))
    cnt = np.sum([r[0] for r in reports], axis=0)
    mirror = sum(r[1] for r in reports)
    other = sum(r[2] for r in reports)
    check(mirror == 22 and mirror + other == 3936 * 484 and cnt[0] == other, "pari")
    print("Zrcalni", mirror, "drugi", other)
    print("Vozlišča", int(cnt.sum()), cnt.tolist())
    print("OK")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
