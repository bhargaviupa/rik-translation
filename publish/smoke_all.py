#!/usr/bin/env python3
"""Smoke test of the English build of every volume, without PDFs (user, Nov 29 2026: "we can build any volume at any time").

  python3 publish/smoke_all.py [N …] [--jobs K]

Runs each volume's English builder (the same command `build_all.py` uses) with a stand-in for WeasyPrint (publish/tools/smoke_stub), so the
whole path runs (text -> HTML -> printfix -> embedder) and only the PDF rendering is skipped; the finished HTML of each volume is kept in
html/ at the repository root (user, Nov 29 2026).  Reports per volume: builder, did it run, which front-page slots the embedder filled (original_preface, contents,
abbreviations; introduction only for Vols 1 and 5), the print-step counts, the first error.  Writes publish/SMOKE_STATUS.md.
Changes nothing in any volume.  Needs `bash publish/setup_env.sh` first."""
import sys, os, re, subprocess, pathlib, datetime, json
from concurrent.futures import ThreadPoolExecutor
PUB = pathlib.Path(__file__).resolve().parent; ROOT = PUB.parent
sys.path.insert(0, str(PUB)); sys.argv = [a for a in sys.argv if a != '--kan']
import build_all
NEED = {'original_preface', 'contents', 'abbreviations'}
def one(n):
    cmd, cwd = build_all.builder(n)
    if not cmd: return dict(n=n, builder='none', ok=False, note='no English builder in build_all.builder()', slots='', counts='')
    env = dict(os.environ, PYTHONPATH=str(PUB / 'tools' / 'smoke_stub') + os.pathsep + os.environ.get('PYTHONPATH', ''), RIK_SMOKE_OUT=str(ROOT / 'html'))
    try: r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=900)
    except subprocess.TimeoutExpired: return dict(n=n, builder=' '.join(pathlib.Path(c).name for c in cmd[1:]), ok=False, note='timeout (900 s)', slots='', counts='')
    out = r.stdout + r.stderr
    m = re.search(r"\[embed\] vol (\d+): slots \{(.*?)\}; skipped \[(.*?)\]", out)
    filled = set(re.findall(r"'(\w+)':", m.group(2))) if m else set()
    skipped = set(re.findall(r"'(\w+)'", m.group(3))) if m else set()
    need = NEED | ({'introduction'} if n in (1, 5) else set())
    missing = sorted(need - filled)
    pf = re.search(r'\[printfix\] (.*)', out)
    err = '' if r.returncode == 0 else (out.strip().split('\n') or [''])[-1][:160]
    note = err or ('no [embed] line: the embedder did not run' if not m else ('slots not filled: ' + ', '.join(missing) if missing else ''))
    return dict(n=n, builder=' '.join(pathlib.Path(c).name for c in cmd[1:]), ok=(r.returncode == 0 and bool(m) and not missing), note=note,
                slots=','.join(sorted(filled)), counts=(pf.group(1)[:90] if pf else ''))
def work_state():
    r = subprocess.run(['git', 'status', '--porcelain', '--', 'publish/work'], cwd=ROOT, capture_output=True, text=True).stdout
    return set(r.split('\n')) - {''}
def main():
    a = sys.argv[1:]; jobs = 3
    if '--jobs' in a: i = a.index('--jobs'); jobs = int(a[i + 1]); del a[i:i + 2]
    vols = [int(x) for x in a if x.isdigit()] or list(range(1, 31))
    (ROOT / 'html').mkdir(exist_ok=True)
    before = work_state()                                        # the old builders rewrite their clean-up work files (publish/work/volN_*.md): put them back
    with ThreadPoolExecutor(jobs) as ex: rows = list(ex.map(one, vols))
    for line in sorted(work_state() - before):
        f = line[3:]
        if line.startswith('??'): (ROOT / f).unlink(missing_ok=True)
        else: subprocess.run(['git', 'checkout', '--', f], cwd=ROOT)
    L = [f'# Smoke test of the English build, all volumes (no PDFs)\n', f'*{datetime.date.today()}. `python3 publish/smoke_all.py`; stand-in for WeasyPrint, so only the PDF rendering is skipped. OK = builder ran, embedder ran, preface/contents/abbreviations filled (introduction too for Vols 1 and 5).*\n',
         '| Vol | Result | Builder | Front-page slots filled | Note |', '|---|---|---|---|---|']
    for r in rows: L.append(f"| {r['n']} | {'OK' if r['ok'] else 'FAIL'} | {r['builder']} | {r['slots']} | {r['note']} |")
    L.append(f"\n{sum(r['ok'] for r in rows)} of {len(rows)} volumes pass.")
    if len(vols) == 30: (PUB / 'SMOKE_STATUS.md').write_text('\n'.join(L) + '\n', encoding='utf8')      # the record only for a run of all volumes
    print('\n'.join(L))
if __name__ == '__main__': main()
