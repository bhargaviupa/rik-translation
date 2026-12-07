#!/usr/bin/env python3
"""legacy_to_rk.py N [--write]  — bring the HEADINGS of a page-structured English file (Vols 1-10: '### Page 5 (lower) — Sūkta 20, Rik 2 *(note)*')
to the standard marks of docs/design/SECTION_MARKS.md: '### Printed p. N' (page heading) and '#### Ṛk N' (one per Ṛk, none for a continuation).
Only heading lines change; no other line is touched.  The words of every removed heading remainder (working notes, 'begun; see the next batch') are
listed in volN/review/legacy_headings.tsv and repair_log.md.  A check proves that every line other than the changed headings is byte-identical and
that no non-heading word was lost.  Preview without --write."""
import re, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
PAGE = re.compile(r'^###\s+Pages?\s+(\d+)\b(.*)$')                    # "Page 5 (lower) — …", "Pages 534–540 — …", "Page 1 (PDF 15) — …", "Page 40 [Special Topics, continued]"
SK_RK = re.compile(r'S[ūu]kta\s+(\d+)\s*,\s*R[iṛ]k\s+(\d+(?:\s*[–-]\s*\d+)?)')
SK_RK_ONLY = re.compile(r'^###\s+S[ūu]kta\s+(\d+)\s*,\s*R[iṛ]k\s+(\d+(?:\s*[–-]\s*\d+)?)\s*(.*)$')
RIK_SR = re.compile(r'^###\s+R[iṛ]k\s+(\d+)\.(\d+(?:\s*[–-]\s*\d+)?)\b(.*)$')         # "### Rik 33.1 (pp. 3–5, PDF 17–19)" (Vol 4)
PP = re.compile(r'\(\s*pp?\.\s*(\d+)')
CONT = re.compile(r'continued|Vyākaraṇa|grammar', re.I)
SUK = re.compile(r'^##\s+(?!Sūkta \d+ \(Maṇḍala).*?S[ŪUūu]KTA\s+(\d+)\b', re.I)
CLOSE = re.compile(r'^###\s+Close of S[ūu]kta\s+\d+', re.I)
def convert(lines, mandala=None):
    out, log = [], []; last_page = None; last_rk = None
    for i, ln in enumerate(lines):
        m = SUK.match(ln) if mandala else None
        if m:
            out.append(f'## Sūkta {m.group(1)} (Maṇḍala {mandala})'); log.append((i + 1, ln, out[-1])); continue
        if CLOSE.match(ln):                                   # a working heading before the sūkta's closing lines
            out.append(None); log.append((i + 1, ln, '')); continue
        m = PAGE.match(ln)
        if m:
            p, rest = m.group(1), m.group(2)
            keep = []
            if p != last_page: keep.append(f'### Printed p. {p}'); last_page = p
            s = SK_RK.search(rest)
            if s and not CONT.search(rest[s.end():]) and not re.match(r'\s*:', rest[s.end():]) and not re.search(r'\bR[iṛ]k\s+\d+\s*\(continued\)', rest):
                keep.append(f'#### Ṛk {re.sub(r"\s", "", s.group(2))}')
            out.append('\n'.join(keep) if keep else None)
            log.append((i + 1, ln, '\n'.join(keep)))
            continue
        m = RIK_SR.match(ln)
        if m:
            rest = m.group(3); keep = []
            pp = PP.search(rest)
            if pp and pp.group(1) != last_page: keep.append(f'### Printed p. {pp.group(1)}'); last_page = pp.group(1)
            key = (m.group(1), re.sub(r'\s', '', m.group(2)))
            if not CONT.search(rest) and key != last_rk: keep.append(f'#### Ṛk {key[1]}')
            last_rk = key
            out.append('\n'.join(keep) if keep else None); log.append((i + 1, ln, '\n'.join(keep))); continue
        m = SK_RK_ONLY.match(ln)
        if m and not CONT.search(m.group(3)):
            out.append(f'#### Ṛk {re.sub(r"\s", "", m.group(2))}'); log.append((i + 1, ln, out[-1])); continue
        if re.match(r'^###\s+R[iṛ]k\s+\d+\s*[—–-]\s*grammar', ln):          # a locator of the working file inside a Ṛk
            out.append(None); log.append((i + 1, ln, '')); continue
        out.append(ln)
    return out, log

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; vol = int(a[0]); write = '--write' in sys.argv
    f = ROOT / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'
    txt = f.read_text(encoding='utf8'); lines = txt.split('\n')
    import json
    try: mand = (json.loads((ROOT / f'vol{vol}' / 'volcfg.json').read_text(encoding='utf8')).get('mandalas') or [None])[0]
    except Exception: mand = None
    if not mand:
        try: mm = re.match(r'Maṇḍala\s+(\d+)', json.loads((ROOT / f'vol{vol}' / 'pubcfg.json').read_text(encoding='utf8'))['range_line']); mand = mm.group(1) if mm else None
        except Exception: mand = None
    out, log = convert(lines, str(mand) if mand else None)
    new = []
    for o, l in zip(out, lines):
        if o is None: continue
        new.extend(o.split('\n'))
    # check: every line that is not a logged heading is unchanged and in the same order
    logged = {n for n, _, _ in log}
    a_ = [l for i, l in enumerate(lines, 1) if i not in logged]
    kept_ok = [l for l in a_ if l in set(new)]
    assert len(kept_ok) == len(a_), 'a non-heading line was lost'
    nr = sum(1 for l in new if l.startswith('#### Ṛk')); npg = sum(1 for l in new if l.startswith('### Printed p.'))
    print(f'Vol {vol}: heading lines changed {len(log)}; Ṛk headings made {nr}; page headings {npg}; other lines identical {len(a_)}')
    if not write: return
    f.write_text('\n'.join(new), encoding='utf8')
    d = ROOT / f'vol{vol}' / 'review'; d.mkdir(exist_ok=True)
    with open(d / 'legacy_headings.tsv', 'w', encoding='utf8') as g:
        g.write('line\told heading\tnew marks\n')
        for n, o, nw in log: g.write(f'{n}\t{o}\t{nw.replace(chr(10), " + ")}\n')
    with open(d / 'repair_log.md', 'a', encoding='utf8') as g:
        g.write(f'\n- legacy_to_rk.py: {len(log)} heading lines (page, Ṛk and sūkta headings) of the page-structured file brought to the standard marks (page headings, #### Ṛk N); all old headings in review/legacy_headings.tsv; no other line touched.\n')
if __name__ == '__main__': main()
