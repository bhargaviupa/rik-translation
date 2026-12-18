#!/usr/bin/env python3
"""Settle the NOTE rows of a prose volume by the default rule (user, Nov 25 2026; docs/prompts/CLEANUP_SETTLE_PROMPT.md section 2).
  python3 tools/nk/notes_settle.py N [--write]
notes.tsv rows are `paragraph-id<TAB>question` (no header). Nothing in the text or in notes.tsv is changed (marks = rows stays true).
A row whose question speaks of a garbled / broken / lost / misprinted Kannada word or stray mark -> review/kn_misprints.tsv (English kept);
any other doubt -> review/decided_by_default.tsv (English kept unchanged). Rows already listed are skipped. Preview unless --write."""
import datetime, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
n = sys.argv[1]; write = '--write' in sys.argv
d = ROOT / f'vol{n}' / 'review'
MIS = re.compile(r'misprint|misread|garbl|broken|lost|damaged|missing|stray|illegible|unclear|unintelligible|obscure|corrupt|cut off|truncat|ellipsis|printed (?:for|as)|as printed|typo|wrong|reversed|impossible|OCR', re.I)
DEC_M = 'English kept (Kannada misprint, garbling or loss; default rule, user Nov 25 2026)'
DEC_D = 'English kept unchanged (default rule, user Nov 25 2026)'
def seen(name):
    p = d / name
    return {tuple(l.split('\t')[:4]) for l in open(p, encoding='utf8')} if p.exists() else set()
done = seen('kn_misprints.tsv') | seen('decided_by_default.tsv')
mis, dflt = [], []
for l in open(d / 'notes.tsv', encoding='utf8'):
    l = l.rstrip('\n')
    if not l.strip(): continue
    pid, _, q = l.partition('\t')
    place = q.split(':', 1)[0][:80]
    row = [pid, place, '', q, 'doubt cannot be settled from the supplied text alone', '']
    if tuple(row[:4]) in done: continue
    (mis if MIS.search(q) else dflt).append(row)
for r in mis: r[5] = DEC_M
for r in dflt: r[5] = DEC_D
print(f'vol{n}: {len(mis)} Kannada misprints/garbling, {len(dflt)} other doubts')
if not write: print('preview only; --write applies'); sys.exit()
for name, rs in (('kn_misprints.tsv', mis), ('decided_by_default.tsv', dflt)):
    p = d / name; new = not p.exists()
    with open(p, 'a', encoding='utf8', newline='') as f:
        if new: f.write('page\tplace\tas_found\tquestion\twhy_not_settled\tdecision\n')
        for r in rs: f.write('\t'.join(x.replace('\t', ' ') for x in r) + '\n')
with open(d / 'repair_log.md', 'a', encoding='utf8') as f:
    f.write(f'- {datetime.date.today()}: tools/nk/notes_settle.py: {len(mis)+len(dflt)} NOTE rows settled by the default rule (English kept): {len(mis)} to kn_misprints.tsv, {len(dflt)} to decided_by_default.tsv; NOTE marks and text unchanged.\n')
