"""Pripravi dva natančna posnetka in preveri uvoze ter po izbiri zaključek za 262."""

import argparse
import hashlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tarfile

A = "1fcfb3c56332ce46dc11c5551ff67f638ec1c802"
S = "5a04310bf8a88be7e90f310208afb6f7504d41bf"
TESTI = "ros/testi/"
ASTRA = TESTI + "X-20261219-kape-kompas/astra"
ZUNAJ = TESTI + "X-20261220-kape-zunaj"
DVIG = TESTI + "X-20261220-kape-isti-dvig"
VIRI = (
    (S, [ZUNAJ, DVIG, TESTI + "X-20261219-kape-sence/znotraj"]),
    (A, [ASTRA, TESTI + "X-20261219-kape-pogledi"]),
)
PY = [sys.executable, "-I", "-S", "-B", "-u", "-X", "utf8"]
IMPORTS = """
import sys
from pathlib import Path
a,z=map(Path,sys.argv[1:3])
sys.path[:0]=[str(a),str(z)] if sys.argv[3]=="A" else [str(z),str(a)]
if sys.argv[3]=="A":
    import stik40_astra,skupaj102,polni40,petqq
    import os43,stik40
else:
    import os43,stik40
    import stik40_astra,skupaj102,polni40,petqq
if not (Path(stik40_astra.__file__).resolve()==a/"stik40_astra.py" and
        Path(stik40.__file__).resolve()==z/"stik40.py" and
        os43.models is stik40.models and petqq.s is stik40_astra and
        skupaj102.base is stik40_astra.base and polni40.views is stik40_astra.views):
    raise RuntimeError("Napačen uvoz")
print("Uvozi",sys.argv[3],"OK")
"""


def export(root, env):
    repo = Path(__file__).resolve().parents[3]
    for sha, dirs in VIRI:
        subprocess.run(
            ["git", "cat-file", "-e", sha + "^{commit}"], cwd=repo, env=env, check=True
        )
    root.mkdir(exist_ok=False)
    for sha, dirs in VIRI:
        data = subprocess.check_output(
            ["git", "-c", "core.autocrlf=false", "archive", "--format=tar", sha, "--", *dirs],
            cwd=repo,
            env=env,
        )
        entries = subprocess.check_output(
            ["git", "ls-tree", "-rz", sha, "--", *dirs], cwd=repo, env=env
        )
        expected = {}
        for line in entries.rstrip(b"\0").split(b"\0"):
            header, name = line.split(b"\t", 1)
            mode, kind, oid = header.split()
            if kind != b"blob" or mode not in (b"100644", b"100755"):
                raise ValueError(name)
            expected[name.decode("utf-8")] = oid.decode("ascii")
        n = 0
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
            for item in archive:
                if item.isdir():
                    continue
                dest = (root / item.name).resolve()
                if (
                    not item.isfile()
                    or not dest.is_relative_to(root)
                    or not any(item.name.startswith(d + "/") for d in dirs)
                ):
                    raise ValueError(item.name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(item) as source, dest.open("xb") as target:
                    content = source.read()
                    header = b"blob %d\0" % len(content)
                    if hashlib.sha1(header + content).hexdigest() != expected.pop(item.name):
                        raise ValueError(f"Vsebina se razlikuje od Gita pri {item.name}")
                    target.write(content)
                n += 1
        if expected:
            raise ValueError(("Manjkajo datoteke", sorted(expected)))
        print(sha, n, "datotek", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mapa", type=Path, help="nov imenik, ki še ne obstaja")
    parser.add_argument(
        "--zakljucek",
        type=int,
        metavar="N",
        help="ponovi veriga262.py z N delavci v PRESEK98",
    )
    parser.add_argument(
        "--os43",
        type=Path,
        metavar="EXE",
        help="preveri še 69 vrstic z že prevedenim os43",
    )
    opt = parser.parse_args()
    if opt.zakljucek is not None and opt.zakljucek < 1:
        parser.error("N mora biti pozitiven.")
    root = opt.mapa.resolve()
    exe = opt.os43.resolve(strict=True) if opt.os43 else None
    env = dict(
        os.environ, TMP=str(root.parent), TEMP=str(root.parent), TMPDIR=str(root.parent)
    )
    export(root, env)
    a, z, s = root / ASTRA, root / ZUNAJ, root / DVIG
    env.update(TMP=str(root), TEMP=str(root), TMPDIR=str(root))
    for first in ["A", "S"]:
        subprocess.run(
            [*PY, "-c", IMPORTS, str(a), str(z), first], cwd=root, env=env, check=True
        )
    if exe:
        subprocess.run([*PY, "os43.py", str(exe), "2"], cwd=z, env=env, check=True)
    if opt.zakljucek:
        ref = (
            (a / "rezultati" / "veriga262.txt")
            .read_text(encoding="utf-8-sig")
            .splitlines()
        )
        cmd = [*PY, "veriga262.py", str(s), str(opt.zakljucek)]
        got = []
        with subprocess.Popen(
            cmd, cwd=a, env=env, stdout=subprocess.PIPE, encoding="utf-8"
        ) as p:
            for line in p.stdout:
                got.append(line.rstrip("\r\n"))
                if len(got) % 25 == 0:
                    print("Zaključek, vrstic", len(got), flush=True)
            rc = p.wait()
        if rc:
            raise subprocess.CalledProcessError(rc, cmd)
        for i, (r, g) in enumerate(zip(ref, got), 1):
            if r != g:
                raise ValueError((i, r, g))
        if (
            len(got) != len(ref)
            or len(ref) != 297
            or got[-1] != "Ob vhodih VERIGA262.md je a(7) <= 262"
        ):
            raise ValueError(("izpis", len(got), len(ref)))
        print("Zaključek 297/297, vse vrstice enake.")
    print("OK")


if __name__ == "__main__":
    main()
