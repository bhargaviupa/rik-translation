#!/usr/bin/env python3
"""Apply a reader's decisions on the number NOTE rows left by notes_numbers.py.

  python3 tools/rv/notes_numbers_apply.py N [--write]

Input: volN/review/notes_numbers_decisions.tsv, columns  id | action | old | new | odd | reason
  id      line number in review/notes_numbers_left.tsv (header = line 1)
  action  keep  = the English already follows the supplied Kannada (or the Kannada place is unreadable/garbled and the English stays by the default rule)
          fix   = the supplied Kannada is clear and the English number differs: `old` (exact text, found once in the 400 characters before the mark or just after it) becomes `new`
  odd     1 = the printed number is impossible/unexpected: applied as printed and a row of second_pass/open.tsv
Effect (exact-once edits, all or nothing per row): fix → the English text changes; every decided row → its **NOTE** mark leaves the text and its row leaves notes.tsv
(marks = rows stays true); row goes to review/notes_numbers_closed.tsv; a fix is a line of repair_log.md. Digits are never typed from memory: `new` must be digits that occur in the
reader's quoted Kannada reason (checked: its digits, read as ASCII, must contain the digits of `new`). Preview unless --write."""
import datetime, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = str.maketrans('೦೧೨೩೪೫೬೭೮೯०१२३४५६७८९', '01234567890123456789')
vol = sys.argv[1]; write = '--write' in sys.argv
d = ROOT / f'vol{vol}'; rv = d / 'review'
left = [l.rstrip('\n').split('\t') + [''] * 5 for l in open(rv / 'notes_numbers_left.tsv', encoding='utf8') if l.strip()]
dec = [(l.rstrip('\n').split('\t') + [''] * 6)[:6] for l in open(rv / 'notes_numbers_decisions.tsv', encoding='utf8') if l.strip() and not l.startswith('id\t')]
lines = [l.rstrip('\n') for l in open(rv / 'notes.tsv', encoding='utf8') if l.strip()]
head, body = lines[0], [l.split('\t') + [''] * 5 for l in lines[1:]]
ep = d / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'; t = ep.read_text(encoding='utf8')
marks = [m.span() for m in re.finditer(r'\s?\*\*NOTE\*\*', t)]
assert len(marks) == len(body), 'marks != rows'
key = {(r[1], r[2], r[3]): i for i, r in enumerate(body)}
edits, close, fixes, odd, bad = [], {}, [], [], []
for did, action, old, new, o, why in dec:
    try: L = left[int(did) - 1]
    except Exception: bad.append((did, 'no such id')); continue
    i = key.get((L[2], L[3], L[4]))
    if i is None: bad.append((did, 'row not in notes.tsv (already closed?)')); continue
    if action == 'fix':
        s0, e0 = max(0, marks[i][0] - 400), marks[i][1] + 60; seg = t[s0:e0]
        if seg.count(old) != 1: bad.append((did, f'old text found {seg.count(old)}x')); continue
        dg = re.sub(r'\D', '', new.translate(D)); 
        if dg and dg not in re.sub(r'\D', '', why.translate(D)): bad.append((did, 'digits of new not in the quoted Kannada reason')); continue
        edits.append((s0 + seg.index(old), len(old), new)); fixes.append((did, old, new, why))
    elif action != 'keep': bad.append((did, 'action?')); continue
    close[i] = (did, action, why)
    if o.strip() == '1': odd.append(body[i])
print(f'vol{vol}: decisions {len(dec)}; closing {len(close)} ({len(fixes)} English fixes, {len(odd)} odd); refused {len(bad)}')
for b in bad[:15]: print('  refused', b)
if not write: sys.exit()
edits_at = sorted(edits, reverse=True); out = t
for pos, ln, new in edits_at: out = out[:pos] + new + out[pos + ln:]
# marks shift after the fixes; recompute their positions from the fixed text, in order
marks2 = [m.span() for m in re.finditer(r'\s?\*\*NOTE\*\*', out)]
for s, e in sorted((marks2[i] for i in close), reverse=True): out = out[:s] + out[e:]
ep.write_text(out, encoding='utf8')
(rv / 'notes.tsv').write_text('\n'.join([head] + [lines[1 + i] for i in range(len(body)) if i not in close]) + '\n', encoding='utf8')
p = rv / 'notes_numbers_closed.tsv'; new_f = not p.exists()
with open(p, 'a', encoding='utf8') as f:
    if new_f: f.write('window\tprinted page\tquestion\twords before the mark\tdecision\n')
    for i, (did, a, why) in sorted(close.items()): f.write('\t'.join(body[i][:4]) + f'\t{a}: {why} (reader decision {did})\n')
if odd:
    p = rv / 'second_pass' / 'open.tsv'; p.parent.mkdir(parents=True, exist_ok=True); n0 = not p.exists()
    with open(p, 'a', encoding='utf8') as f:
        if n0: f.write('kind\tpages\ttext\n')
        for r in odd: f.write(f'number-as-printed\t{r[1]}\t{r[2]}\n')
with open(rv / 'repair_log.md', 'a', encoding='utf8') as f:
    f.write(f'- {datetime.date.today()}: tools/rv/notes_numbers_apply.py: {len(close)} number NOTE rows decided by reading the supplied Kannada; {len(fixes)} English numbers corrected to the Kannada:\n')
    for did, old, new, why in fixes: f.write(f'  - {old} → {new} ({why})\n')
