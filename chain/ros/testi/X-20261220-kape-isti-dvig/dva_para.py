"""Dve smeri s 41/41 v oddaljeni 99- ali 100-kapi. Predpogoj osem.py in OD98."""

from pathlib import Path
import sys
import itertools as it
import numpy as np
from numba import njit
from collections import defaultdict
from osem import third, cap, check, du, one

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X-20261220-kape-zunaj"))
import stik

TT = third(4)
TT5 = third(5)


# Model odstranimo le ob izrecni dopolnitvi do 45 točk.
def split_models(bank):
    H = set()
    extra = []
    for row in bank:
        for F in stik.faces(row):
            H.add(tuple(sorted(map(len, F), reverse=True)))
        u = np.array(list(row), np.int32)
        check(len(u) == 41 and cap(u, TT5), "model")
        v = np.setdiff1d(np.arange(243), TT5[np.ix_(u, u)])
        q = np.r_[u, v]
        if len(q) == 45 and cap(q, TT5):
            continue
        extra.append(row)
    return H, extra


def shared(bank):
    # Enako kot stik.classify pri pragu 10, zgolj za preostale modele.
    cells = []
    index = defaultdict(list)
    for X in bank:
        for F in stik.faces(X):
            for i, T in enumerate(F):
                if len(T) < 10:
                    continue
                y, z = (F[j] for j in range(3) if j != i)
                key = stik.sig(T)
                for k in index[key]:
                    x, pairs = cells[k]
                    g = next(stik.affine(T, x), None)
                    if g is not None:
                        break
                else:
                    x = stik.row(T)
                    pairs = set()
                    index[key].append(len(cells))
                    cells.append((x, pairs))
                    g = bytes(range(81))
                pairs.add(stik.canonical([g[t] for t in y], [g[t] for t in z]))
    for x, pairs in cells:
        G = list(stik.affine(x, x))
        left, right = stik.axes(pairs, G)
        check(pairs.issubset(set(right)) and len(G) > 0, "orbite osi")
        yield x, left, right


def rawrect(n, a, b, d, e, Hsh):
    c = 41 - a - b
    g = 41 - a - d
    f = 41 - d - e
    h = 41 - b - e
    i = n - 164 + a + b + d + e
    if not (0 <= i <= 20 and 0 <= f <= 20 and 0 <= h <= 20):
        return
    if any(
        tuple(sorted(row0, reverse=True)) not in Hsh
        for row0 in [(a, b, c), (a, d, g), (d, e, f), (b, e, h)]
    ):
        return
    diag = [(a, e, i), (b, f, g), (c, d, h), (a, f, h), (b, d, i), (c, e, g)]
    if sum(sum(x) >= 42 for x in diag) > 1 or max(map(sum, diag)) > 45:
        return
    if any(sum(x) == 41 and tuple(sorted(x, reverse=True)) not in Hsh for x in diag):
        return
    return e, f, h, i


def sizes(n, H):
    table = np.zeros((21, 21, 21, 22, 4), np.int16)
    rows = set(it.chain.from_iterable(it.permutations(t) for t in H))
    # Že tu zajamemo vse velikosti od 0 do 20, vključno z majhnimi vogali.
    for a, b, c in sorted(rows):
        for p, d, g in sorted(rows):
            if a != p:
                continue
            for e in range(21):
                q = rawrect(n, a, b, d, e, H)
                if q is None:
                    continue
                check(min(a, b, d, e) >= 10, (n, a, b, d, e))
                table[a, b, d, 0, 0] += 1
                table[a, b, d, table[a, b, d, 0, 0]] = q
    print(n, "oblike", int(table[:, :, :, 0, 0].sum()), flush=True)
    return table


@njit(inline="always")
def pc(x):
    x = x - ((x >> du(1)) & du(0x5555555555555555))
    x = (x & du(0x3333333333333333)) + ((x >> du(2)) & du(0x3333333333333333))
    return np.int64(
        (((x + (x >> du(4))) & du(0x0F0F0F0F0F0F0F0F)) * du(0x0101010101010101))
        >> du(56)
    )


@njit
def axesB(P, TT):
    U = np.zeros((len(P), 2, 81, 2), np.uint64)
    for i in range(len(P)):
        for j in range(2):
            for r in range(P[i, j, 0]):
                x = P[i, j, r + 1]
                for h in range(81):
                    v = TT[x, h]
                    U[i, j, h, v // 64] |= one << du(v % 64)
    return U


def listpt(U):
    P = np.zeros((len(U), 2, 21), np.int32)
    for i, (y, z) in enumerate(U):
        for j, r in enumerate((y, z)):
            P[i, j, 0] = len(r)
            P[i, j, 1 : len(r) + 1] = list(r)
    return P


@njit(inline="always")
def free2(A, x, r, B, y, s):
    lo = du(0xFFFFFFFFFFFFFFFF)
    hi = du(0x1FFFF)
    for j in range(A[x, r, 0]):
        v = A[x, r, 1 + j]
        lo &= ~B[y, s, v, 0]
        hi &= ~B[y, s, v, 1]
    return lo, hi


def pairsEX(a, L, ar):
    return [
        (u, v)
        for y, z in L
        for u, v in [(y, z), (z, y)]
        if np.any(ar[a, len(u), :, 0, 0])
    ]


def setupEX(X, L, R, ar):
    a = len(X)
    U = listpt([(X, ())])
    A = listpt(pairsEX(a, L, ar))
    B = listpt(pairsEX(a, R, ar))
    dx, da, db = axesB(U, TT), axesB(A, TT), axesB(B, TT)
    return a, A, B, dx[0, 0], da, db, ar


def geom6():
    V = np.array(list(it.product(range(3), repeat=6)), np.int16)
    tt = ((-(V[:, None] + V[None, :])) % 3 @ np.array([243, 81, 27, 9, 3, 1])).astype(
        np.int32
    )
    sc = ((V @ V.T)[np.arange(729) < np.arange(729)[tt[0]]] % 3).astype(np.int8)
    check(sc.shape == (364, 729), "normale")
    return sc, tt


sc6, tt6 = geom6()


@njit
def rebuild(aa, A, x, B, y, sel, k, sc, tt, outside):
    base = np.empty(729, np.int32)
    j = 0
    for v in aa:
        base[j] = v
        j += 1
    for b in range(2):
        for h in range(A[x, b, 0]):
            base[j] = A[x, b, h + 1] + 81 * (b + 1)
            j += 1
        for h in range(B[y, b, 0]):
            base[j] = B[y, b, h + 1] + 243 * (b + 1)
            j += 1
    fix = j
    for h in range(k):
        c = sel[h, 0]
        base[j] = 81 * (4 + c % 2 + 3 * (c // 2)) + sel[h, 1]
        j += 1
    # Iz prve rešitve predlagamo 112-kapo. Velikost in lastnost kape preverimo neposredno.
    wr = np.zeros(729, np.int32)
    cnt = np.empty(3, np.int32)
    for i in range(364):
        cnt[:] = 0
        for h in range(j):
            cnt[sc[i, base[h]]] += 1
        for d in range(3):
            if cnt[d] <= 22:
                for p in range(729):
                    if sc[i, p] == d:
                        wr[p] += 1
    M = np.empty(729, np.int32)
    size = 0
    for p in range(729):
        if wr[p] == 11:
            M[size] = p
            size += 1
    if size != 112:
        return -1
    for i in range(112):
        for l in range(i):
            if wr[tt[M[i], M[l]]] == 11:
                return -2
    outside[:, :] = 0
    for c in range(4):
        for p in range(81):
            if wr[81 * (4 + c % 2 + 3 * (c // 2)) + p] != 11:
                outside[c, p // 64] |= one << du(p % 64)
    need = j - 83
    for h in range(fix):
        need -= wr[base[h]] != 11
    return max(0, need)


@njit(inline="always")
def lowbit(a, b):
    if a:
        return pc((a & (-a)) - one)
    return 64 + pc((b & (-b)) - one)


@njit(inline="always")
def remove(S, d, i, v):
    S[d, i, v // 64] &= ~(one << du(v % 64))


@njit
def nwalk(S, H, sel, Q, T, k, stats, outside, need):
    stats[k] += 1
    if need > 0:
        can = 0
        for i in range(4):
            can += min(
                H[k, i], pc(S[k, i, 0] & outside[i, 0]) + pc(S[k, i, 1] & outside[i, 1])
            )
        if can < need:
            return False
    # Najmanj rezerve. Med prvimi best+1 točkami bo vsaj ena izbrana.
    best = 100
    j = -1
    for i in range(4):
        if not H[k, i]:
            continue
        slack = pc(S[k, i, 0]) + pc(S[k, i, 1]) - H[k, i]
        if slack < 0:
            return False
        if slack < best:
            best = slack
            j = i
    if j < 0:
        return True
    for trial in range(best + 1):
        v = lowbit(S[k, j, 0], S[k, j, 1])
        remove(S, k, j, v)
        for i in range(4):
            H[k + 1, i] = H[k, i] - (i == j)
            S[k + 1, i, 0] = S[k, i, 0] & ~Q[j, i, v, 0]
            S[k + 1, i, 1] = S[k, i, 1] & ~Q[j, i, v, 1]
        for l in range(k):
            if sel[l, 0] == j:
                remove(S, k + 1, j, T[v, sel[l, 1]])
        sel[k, 0] = j
        sel[k, 1] = v
        if nwalk(
            S,
            H,
            sel,
            Q,
            T,
            k + 1,
            stats,
            outside,
            need - np.int64((outside[j, v // 64] >> du(v % 64)) & one),
        ):
            return True
    return False


@njit(nogil=True)
def nearcheck(a, A, B, dx, da, db, ar, T, aa, sc, tt, stop=1):
    outside = np.zeros((4, 2), np.uint64)
    S = np.zeros((82, 4, 2), np.uint64)
    Q = np.zeros((4, 4, 81, 2), np.uint64)
    H = np.zeros((82, 4), np.int32)
    sel = np.zeros((82, 2), np.int32)
    stats = np.zeros(87, np.int64)
    open0 = np.empty((stop, 3), np.int32)
    # Celice E,F,H,I so po vrsti 0,1,2,3. Q kodira prepovedi med njimi.
    Q[0, 3] = dx
    Q[3, 0] = dx
    Q[1, 2] = dx
    Q[2, 1] = dx
    for y in range(len(B)):
        d = B[y, 0, 0]
        Q[0, 1] = db[y, 0]
        Q[1, 0] = db[y, 0]
        Q[2, 3] = db[y, 1]
        Q[3, 2] = db[y, 1]
        for x in range(len(A)):
            b = A[x, 0, 0]
            m = ar[a, b, d, 0, 0]
            if m == 0:
                continue
            stats[82] += 1
            r, s = free2(A, x, 0, db, y, 0)
            i = pc(r) + pc(s)
            if i < ar[a, b, d, 1, 3]:
                continue
            fm, fn = free2(A, x, 0, db, y, 1)
            f = pc(fm) + pc(fn)
            if f < ar[a, b, d, m, 1]:
                continue
            hm, hn = free2(A, x, 1, db, y, 0)
            h = pc(hm) + pc(hn)
            if h < ar[a, b, d, m, 2]:
                continue
            em, en = free2(A, x, 1, db, y, 1)
            e = pc(em) + pc(en)
            stats[83] += 1
            Q[0, 2] = da[x, 0]
            Q[2, 0] = da[x, 0]
            Q[1, 3] = da[x, 1]
            Q[3, 1] = da[x, 1]
            for j in range(1, m + 1):
                if (
                    ar[a, b, d, j, 0] > e
                    or ar[a, b, d, j, 1] > f
                    or ar[a, b, d, j, 2] > h
                    or ar[a, b, d, j, 3] > i
                ):
                    continue
                for l in range(4):
                    H[0, l] = ar[a, b, d, j, l]
                S[0, 0, 0] = em
                S[0, 0, 1] = en
                S[0, 1, 0] = fm
                S[0, 1, 1] = fn
                S[0, 2, 0] = hm
                S[0, 2, 1] = hn
                S[0, 3, 0] = r
                S[0, 3, 1] = s
                outside[:, :] = 0
                if nwalk(S, H, sel, Q, T, 0, stats, outside, 0):
                    stats[85] += 1
                    need = rebuild(aa, A, x, B, y, sel, H[0].sum(), sc, tt, outside)
                    # Ponovni začetek s prvotnimi možnostmi in številom obveznih zunanjih točk.
                    if need >= 0:
                        stats[86] += 1
                        S[0, 0, 0] = em
                        S[0, 0, 1] = en
                        S[0, 1, 0] = fm
                        S[0, 1, 1] = fn
                        S[0, 2, 0] = hm
                        S[0, 2, 1] = hn
                        S[0, 3, 0] = r
                        S[0, 3, 1] = s
                        if not nwalk(S, H, sel, Q, T, 0, stats, outside, need):
                            continue
                    idx = stats[84]
                    open0[idx, 0] = x
                    open0[idx, 1] = y
                    open0[idx, 2] = j
                    stats[84] += 1
                    if stats[84] >= stop:
                        return stats, open0, sel
    return stats, open0, sel


def main():
    H, extra = split_models(stik.bank41())
    cells = list(shared(extra))
    print(
        "Profili",
        len(H),
        "modeli brez dopolnitve",
        len(extra),
        "skupne celice",
        len(cells),
        "pari pred orientacijo",
        sum(len(u) * len(v) for _, u, v in cells),
        flush=True,
    )
    for n in (99, 100):
        ar = sizes(n, H)
        total = np.zeros(87, np.int64)
        blocks = 0
        for i, (X, L, R) in enumerate(cells):
            a, A, B, *etc = setupEX(X, L, R, ar)
            if not len(A) or not len(B):
                continue
            cnt, op, sel = nearcheck(
                a, A, B, *etc, TT, np.array(list(X), np.int32), sc6, tt6, 1
            )
            check(cnt[84] == 0 and cnt[85] == cnt[86], ("odprto", n, i, op[0], sel))
            total += cnt
            blocks += 1
        check(blocks and total[0] > 0, "prazno")
        print(
            n,
            "bloki",
            blocks,
            "pari",
            int(total[82]),
            "po prvi meji",
            int(total[83]),
            "vhodov in ponovitev",
            int(total[0]),
            "vozlišč",
            int(total[:82].sum()),
            "prič",
            int(total[86]),
            "odprto",
            int(total[84]),
            flush=True,
        )
    print("OK")


if __name__ == "__main__":
    main()
