"""Primerjava razširjenih osi in vseh meja C++ s Pythonom. Glej PREGLED_OSI.md."""

import argparse
from collections import Counter
import json
from itertools import product
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
A = HERE.parent / "X-20261219-kape-kompas" / "astra"
sys.path.insert(0, str(A))
from poravnave40 import blocks, encode, check
from osi40 import axes
from stikpqr import groups

# V kopiji dodamo samo drugo vstopno točko. Ključe najprej razširi expand iz rr101.cpp.
DRIVER = r"""
int main() {
    init40();
    int patterns;
    if (!(cin>>patterns)) return 1;
    for (int i=0;i<patterns;i++) {
        int n;
        cin>>n;
        vector<Axes::K> vec(n);
        for (auto &k:vec) for (int &v:k) cin>>v;
        Axes::Bounds limits(vec);
        for (auto &a:limits.need) for (auto &b:a) for (auto v:b)
            cout.put(char(33+v));
        cout<<endl;
    }
    for (int j=0;j<913;j++) {
        Axes a;
        a.read();
        for (int n=0;2*n<=40-a.x.n;n++) {
            for (auto side : {&a.left[n], &a.right[n]}) {
                for (auto &k:*side) {
                    const Pair t=a.expand(k,n,false);
                    if (t.a.n!=40-a.x.n-n || t.b.n!=n) return 2;
                    for (int i=0;i<t.a.n;i++) cout.put(char(33+t.a.el[i]));
                    for (int i=0;i<t.b.n;i++) cout.put(char(33+t.b.el[i]));
                }
                cout.put(10);
            }
        }
        cout.flush();
    }
    string extra;
    return (cin>>extra)?3:0;
}
"""


def prepare(path):
    text = (A / "stikpqr.cpp").read_text(encoding="utf-8-sig")
    marker = "int main(int argc,char **argv)"
    check(text.count(marker) == 1)
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(text.replace(marker, "int previous_main(int argc,char **argv)"))
        f.write("\n" + DRIVER)


def original(t):
    i, j, a, b, c, d = t
    rows = (40, 40 - i, 21 + i)
    cols = (40, 40 - j, 21 + j)
    B = [[a, b, 0], [c, d, 0], [0, 0, 0]]
    for r in range(2):
        B[r][2] = rows[r] - sum(B[r])
        B[2][r] = cols[r] - sum(B[z][r] for z in range(2))
    B[2][2] = rows[2] - sum(B[2])
    check(tuple(map(sum, zip(*B))) == cols)
    return B


def patterns():
    data = json.loads((HERE / "izbor361.json").read_bytes())
    raw = data["P"]["keep"] + data["QR"]["keep"]
    check(len(raw) == 361 and len(set(map(tuple, raw))) == 361)
    cert = json.loads((A / "stikpqr.json").read_bytes())
    check(sorted(raw) == sorted(cert["labels"]))
    D = groups(raw)
    rebuilt = set()
    for (a, p, q), V in D.items():
        for b, c, d, e in V:
            T = ((a, 40 - a - p, p), (40 - a - q, b, c), (q, d, e))
            rebuilt.add(T)
    check(len(rebuilt) == 361)
    # Ne predpišemo izbire ob izenačenju.
    for t in raw:
        B = original(t)
        candidates = set()
        for i, j, z in product((1, 2), (1, 2), (0, 1)):
            C = tuple(tuple(B[u][v] for v in (0, j, 3 - j)) for u in (0, i, 3 - i))
            candidates.add(tuple(zip(*C)) if z else C)
        check(bool(rebuilt & candidates))
    return D, cert["rows"]


def send(stream, items):
    stream.write((" ".join(map(str, items)) + "\n").encode("ascii"))
    stream.flush()


def line(stream):
    row = stream.readline()
    check(row.endswith(b"\n"))
    return row.rstrip(b"\r\n")


def compare_vectors(proc, D):
    send(proc.stdin, [len(D) * 2])
    n = 0
    for V in D.values():
        for vec in (V, [(a, c, b, d) for a, b, c, d in V]):
            send(proc.stdin, [len(vec)] + [v for k in vec for v in k])
            expected = bytes(
                33
                + min(
                    (a for a, b, c, d in vec if b <= u and c <= v and d <= w),
                    default=21,
                )
                for w, u, v in product(range(21), repeat=3)
            )
            check(line(proc.stdout) == expected)
            n += len(expected)
    print("Preverjeni vnosi need", n, flush=True)


def compare_keys(proc, D, records):
    shift = bytes((z + 33) % 256 for z in range(256))
    sizes = Counter()
    seen = set()
    rows = {
        (j, min(p, q), max(p, q)): r[1:8] for r in records for j, _, p, q in [r[:4]]
    }
    check(len(rows) == len(records) == 15666)
    for j, x, G, legs in blocks():
        proc.stdin.write(encode(x, G, legs))
        proc.stdin.flush()
        L, R = axes(x, G, legs)
        for n in range(len(L)):
            for name, side in (("L", L[n]), ("R", R[n])):
                expected = b"".join(k[n:] + k[:n] for k in sorted(side)).translate(
                    shift
                )
                check(line(proc.stdout) == expected)
                sizes[name] += len(side)
        for (a, p, q), V in D.items():
            if a != len(x):
                continue
            u, v = p, q
            if len(L[q]) * len(R[p]) < len(L[p]) * len(R[q]):
                u, v = q, p
            ell, r = len(L[u]), len(R[v])
            if ell * r:
                check(rows[j, p, q] == [a, u, v, len(V), ell, r, r])
                seen.add((j, p, q))
                sizes["obrat" if u != p else "brez obrata"] += 1
                sizes["pari"] += ell * r
    check(set(rows) == seen)
    check((sizes["L"], sizes["R"], sizes["pari"]) == (536299, 5519647, 4032884699))
    print("Preverjene osi in produkti", sorted(sizes.items()))
    print("Vsi bloki", len(seen))


def verify(exe):
    D, rows = patterns()
    with subprocess.Popen(
        [str(exe.resolve(strict=True))], stdin=subprocess.PIPE, stdout=subprocess.PIPE
    ) as proc:
        try:
            compare_vectors(proc, D)
            compare_keys(proc, D, rows)
            proc.stdin.close()
            check(not proc.stdout.read() and proc.wait() == 0)
        finally:
            if proc.poll() is None:
                proc.kill()
    print("OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("pripravi", "overi"))
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    (prepare if args.mode == "pripravi" else verify)(args.path)
