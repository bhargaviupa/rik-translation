#!/usr/bin/env python3
"""Add the `## Sūkta N (Maṇḍala M)` headings that an English file lacks (Vol 14: Sūktas 184–191 and 1–5 of the legacy format stand under
"Table of Contents"; later headings read "## Sūkta 16" without the Maṇḍala).

  python3 tools/rv/en_headings_missing.py N [--write]

The heading is put before the sūkta's title block, found as one of: "**Sūkta—N**", "**Sūkta N — heading lines …**", "**Sūkta N: Sāyaṇa's introduction**",
or "**Sūkta heading (printed as plain lines)**" whose next lines carry the Devanagari number.  The Maṇḍala is read from the line
"Maṇḍala M ‖ …" (or the "Sūkta heading" block's "मंडल—M") that follows, else from the nearest `## Maṇḍala M` above.  Only heading lines are added or
completed; nothing else changes; the change is logged in volN/review/repair_log.md."""
import re, sys, pathlib, datetime
root = pathlib.Path(__file__).resolve().parents[2]
vol = int(sys.argv[1]); write = '--write' in sys.argv
f = root / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'
L = f.read_text(encoding='utf8').split('\n')
DV = {c: str(i) for i, c in enumerate('०१२३४५६७८९')}
def dv(s): return int(''.join(DV.get(c, c) for c in s))
have = {}
for i, l in enumerate(L):
    m = re.match(r'## Sūkta (\d+)(?: \(Maṇḍala (\d+)\))?\s*$', l)
    if m: have[i] = (int(m.group(1)), m.group(2))
mand_at = [(i, int(m.group(1))) for i, l in enumerate(L) for m in [re.match(r'## Maṇḍala (\d+)\s*$', l)] if m]
def mandala_above(i):
    c = [m for p, m in mand_at if p < i]; return c[-1] if c else 1
found = {}
for i, l in enumerate(L):
    m = re.match(r'\*\*Sūkta—(\d+)\*\*', l) or re.match(r'\*\*Sūkta (\d+) — heading lines', l) or re.match(r"\*\*Sūkta (\d+): Sāyaṇa's introduction\*\*", l)
    n = int(m.group(1)) if m else None
    if n is None and l.startswith('**Sūkta heading (printed as plain lines)**'):
        mm = next((re.search(r'सूक्त[—-]([०-९]+)', x) for x in L[i + 1:i + 8] if re.search(r'सूक्त[—-]([०-९]+)', x)), None)
        if mm: n = dv(mm.group(1))
    if n is None: continue
    found.setdefault(n, i)                     # the first (the introduction comes before the title line)
fix = []; add = []
mh = {s: m for s, m in ((v[0], v[1]) for v in have.values())}
for i, (n, m) in have.items():
    if m is None: fix.append((i, n, mandala_above(i)))
have_nums = {v[0] for v in have.values()}
for n, i in sorted(found.items(), key=lambda x: x[1]):
    if n in have_nums and not any(abs(i - h) < 300 for h, v in have.items() if v[0] == n): pass
    near = [h for h, v in have.items() if v[0] == n and h <= i + 5]
    if near: continue                          # the sūkta has its heading
    add.append((i, n, mandala_above(i)))
# the Maṇḍala of the first sūkta of the volume (before any '## Maṇḍala'): 1 when no heading above
# the body of the volume starts with a Maṇḍala heading (A3/N9): put it after the page mark of printed p. 1, when no Maṇḍala heading stands before the first sūkta
first_suk = min([h for h in have] + [i for i, _, _ in add] or [len(L)])
mh_add = None
if not any(p < first_suk for p, _ in mand_at):
    p1 = next((i for i, l in enumerate(L[:first_suk]) if re.match(r'### Printed p\. 1\s*$', l)), None)
    toc = next((i for i, l in enumerate(L[:first_suk]) if l.startswith('## Table of Contents')), -1)
    if p1 is not None and p1 > toc:
        fm = min(add)[2] if add and min(add)[0] <= min(have or [len(L)]) else (int(have[min(have)][1] or mandala_above(min(have))) if have else 1)
        mh_add = (p1 + 1, fm)
print(f'Vol {vol}: {len(add)} headings to add: {[(n, m) for _, n, m in add]}; {len(fix)} headings to complete')
if mh_add: print(f'  + Maṇḍala {mh_add[1]} heading after the page mark of printed p. 1 (line {mh_add[0]})')
if write and (add or fix or mh_add):
    out = list(L)
    for i, n, m in fix: out[i] = f'## Sūkta {n} (Maṇḍala {m})'
    for i, n, m in sorted(add, reverse=True):
        out[i:i] = [f'## Sūkta {n} (Maṇḍala {m})', '']
    if mh_add:
        at = mh_add[0] + 1 if mh_add[0] < len(out) and not out[mh_add[0]].strip() else mh_add[0]
        out[at:at] = ['', f'## Maṇḍala {mh_add[1]}', '']
    f.write_text('\n'.join(out), encoding='utf8')
    with (root / f'vol{vol}' / 'review' / 'repair_log.md').open('a', encoding='utf8') as g:
        g.write(f'- {datetime.date.today()}: tools/rv/en_headings_missing.py: {len(add)} Sūkta headings added before the title block of their sūkta, {len(fix)} headings completed with the Maṇḍala, Maṇḍala heading {'added' if mh_add else 'not needed'} (heading lines only; no other text changed).\n')
