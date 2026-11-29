#!/usr/bin/env python3
"""Close the NOTE rows that are only about a number or reference, where the English already carries the number the supplied Kannada prints.

  python3 tools/rv/notes_numbers.py N [N…] [--write]

User, Nov 29 2026: the supplied Kannada files are correct for numbers, so a NOTE whose whole doubt is "is this number right?" is settled by the supplied text.
A row is CLOSED when (a) its question is about a number/reference, (b) it quotes the Kannada number(s) (Kannada digits), (c) every quoted number
appears, digit for digit (Kannada, Devanagari and ASCII digits all read as digits; separators – . space read as '-'), in the 300 characters of English
before the mark, and (d) the question names no competing reading or other doubt (garbled, elsewhere, again, duplicate, differs, vs, whereas, also, but, abbreviation, read as …).
Closing = the **NOTE** mark leaves the text, the row leaves notes.tsv (marks = rows stays true), the row goes to review/notes_numbers_closed.tsv, a line to
review/repair_log.md; if the question says the printed number is impossible/unexpected the row also goes to review/second_pass/open.tsv (applied as printed).
Every other number row stays and is listed in review/notes_numbers_left.tsv (class: differ | no_kannada_number | competing) for reading against the Kannada.
Preview unless --write."""
import csv, datetime, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = str.maketrans('೦೧೨೩೪೫೬೭೮೯०१२३४५६७८९', '01234567890123456789')
NUMQ = re.compile(r'digit|numeral|number|reference|[೦-೯]', re.I)
KREF = re.compile(r'[೦-೯]+(?:\s*[\-–.]\s*[೦-೯]+)*')
HARD = re.compile(r'garbled|elsewhere|again|duplicate|differ|\bvs\b|whereas|\bbut\b|\balso\b|doubled|damaged|illegible|two readings|disagree|abbreviation|read as|Bṛ\. De|Telugu', re.I)
ODD = re.compile(r'cannot|impossible|does not fit|unexpected|expected|not in the|not a ', re.I)
def norm(s): return re.sub(r'(?<=\d)\s*[\-–.]\s*(?=\d)', '-', re.sub(r'(?<=\d)\s+(?=\d)', '-', s.translate(D)))
def run(vol, write):
    d = ROOT / f'vol{vol}'; nf = d / 'review' / 'notes.tsv'
    lines = [l.rstrip('\n') for l in open(nf, encoding='utf8') if l.strip()]
    head, body = lines[0], [l.split('\t') + [''] * 5 for l in lines[1:]]
    ep = d / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'; t = ep.read_text(encoding='utf8')
    marks = [m.span() for m in re.finditer(r'\s?\*\*NOTE\*\*', t)]
    if len(marks) != len(body): print(f'vol{vol}: marks {len(marks)} != rows {len(body)}: skipped'); return
    close, left, odd = set(), [], []
    for i, r in enumerate(body):
        q = r[2]
        if not NUMQ.search(q): continue
        ks = [norm(k) for k in KREF.findall(q)]
        if not ks: left.append((r, 'no_kannada_number')); continue
        ctx = norm(t[max(0, marks[i][0] - 300):marks[i][0]])
        if not all(k in ctx for k in ks): left.append((r, 'differ')); continue
        if HARD.search(q): left.append((r, 'competing')); continue
        close.add(i)
        if ODD.search(q): odd.append(r)
    print(f'vol{vol}: {len(body)} rows; closed {len(close)} (of which listed as odd-but-as-printed {len(odd)}); number rows left {len(left)}')
    if not write: return
    out = t
    for s, e in sorted((marks[i] for i in close), reverse=True): out = out[:s] + out[e:]
    ep.write_text(out, encoding='utf8')
    keep = [l for i, l in enumerate(lines[1:]) if i not in close]
    nf.write_text('\n'.join([head] + keep) + '\n', encoding='utf8')
    with open(d / 'review' / 'notes_numbers_closed.tsv', 'w', encoding='utf8') as f:
        f.write('window\tprinted page\tquestion\twords before the mark\tdecision\n')
        for i in sorted(close): f.write('\t'.join(body[i][:4]) + '\tEnglish number = supplied Kannada number (user rule Nov 29 2026); mark and row removed\n')
    with open(d / 'review' / 'notes_numbers_left.tsv', 'w', encoding='utf8') as f:
        f.write('class\twindow\tprinted page\tquestion\twords before the mark\n')
        for r, c in left: f.write(c + '\t' + '\t'.join(r[:4]) + '\n')
    if odd:
        p = d / 'review' / 'second_pass' / 'open.tsv'; p.parent.mkdir(parents=True, exist_ok=True); new = not p.exists()
        with open(p, 'a', encoding='utf8') as f:
            if new: f.write('kind\tpages\ttext\n')
            for r in odd: f.write(f'number-as-printed\t{r[1]}\t{r[2]}\n')
    with open(d / 'review' / 'repair_log.md', 'a', encoding='utf8') as f:
        f.write(f'- {datetime.date.today()}: tools/rv/notes_numbers.py: {len(close)} NOTE rows about a number closed (English equals the supplied Kannada number); marks and rows removed; {len(odd)} also in second_pass/open.tsv; {len(left)} number rows left in review/notes_numbers_left.tsv.\n')
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    for v in a: run(v, '--write' in sys.argv)
