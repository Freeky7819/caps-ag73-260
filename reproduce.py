#!/usr/bin/env python3
"""Reruns the main chain for a(7) <= 260 from this package. Needs Python >= 3.11 and g++ with OpenMP.

python3 reproduce.py list                 print the 47 steps
python3 reproduce.py quick  [-j N]        steps 1-9 (minutes)
python3 reproduce.py closing [-j N]       step 47: 29 verifiers, compared with the archived output
python3 reproduce.py all    [-j N]        all 47 steps (many core-hours); N is at most 16
Work is done in _work/, logs go to logs/, the summary to REPRODUCTION_SUMMARY.txt.
"""
import argparse, datetime, os, platform, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHAIN = ROOT / 'chain'
ASTRA = 'ros/testi/X-20261219-kape-kompas/astra'
sys.path.insert(0, str(CHAIN / ASTRA))
sys.dont_write_bytecode = True
import ponovi260

GROUPS = {'quick': ('osnove', 'glave'), 'closing': ('zakljucek',)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('scope', choices=['list', 'quick', 'closing', 'all'])
    ap.add_argument('-j', type=int, default=min(16, os.cpu_count() or 1), choices=range(1, 17))
    args = ap.parse_args()
    steps = list(ponovi260.programi(args.j, False))
    assert len(steps) == 47
    if args.scope == 'list':
        for i, (group, folder, cmd) in enumerate(steps, 1):
            print(i, group, Path(folder).name, ' '.join(cmd[:1] + [c.splitlines()[0] for c in cmd[1:]]))
        return 0
    work = ROOT / '_work'
    if work.exists():
        raise SystemExit('_work exists; move it away first')
    shutil.copytree(CHAIN, work)
    logs = ROOT / 'logs'
    logs.mkdir(exist_ok=True)
    for var in ('TEMP', 'TMP', 'TMPDIR'):
        os.environ[var] = str(work)
    out = (ROOT / 'REPRODUCTION_SUMMARY.txt').open('w', encoding='utf8')

    def say(*a):
        print(*a, flush=True)
        print(*a, file=out, flush=True)

    say('start', datetime.datetime.now().isoformat(timespec='seconds'), platform.platform(),
        'Python', platform.python_version(), 'cores', os.cpu_count(), 'workers', args.j, 'scope', args.scope)
    bad = 0
    for i, (group, folder, cmd) in enumerate(steps, 1):
        if args.scope != 'all' and group not in GROUPS[args.scope]:
            continue
        cwd, log = work / folder, logs / f'{i:02d}.txt'
        t = time.time()
        with log.open('wb') as f:
            rc = subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT).returncode
        ref = None
        if group == 'zakljucek':
            ref = cwd / 'rezultati/veriga260.txt'
        elif group == 'para' and cmd[-2].endswith('.py'):
            ref = cwd / 'rezultati' / (Path(cmd[-2]).stem + '.txt')
        note = ''
        if ref is not None:
            same = log.read_bytes().replace(b'\r', b'') == ref.read_bytes().replace(b'\r', b'')
            note = 'output identical to archive' if same else 'OUTPUT DIFFERS'
            rc = rc or not same
        bad += bool(rc)
        say(f'[{i}/47] {group} {Path(folder).name} {Path(cmd[-1]).name if len(cmd) < 3 else cmd[len(ponovi260.PY)] if cmd[:len(ponovi260.PY)] == ponovi260.PY and cmd[len(ponovi260.PY)] != "-c" else cmd[0] + " " + Path(cmd[-1]).name[:30].splitlines()[0]}'
            f' rc={int(rc)} {time.time() - t:.0f}s {note}')
    if args.scope in ('closing', 'all'):
        say((logs / '47.txt').read_text('utf8').strip().splitlines()[-1])
    say('failed steps', bad)
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
