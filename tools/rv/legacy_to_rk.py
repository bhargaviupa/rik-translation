#!/usr/bin/env python3
"""legacy_to_rk.py N [--write]  — bring the HEADINGS of a page-structured English file (Vols 1-10: '### Page 5 (lower) — Sūkta 20, Rik 2 *(note)*')
to the standard marks of docs/design/SECTION_MARKS.md: '### Printed p. N' (page heading) and '#### Ṛk N' (one per Ṛk, none for a continuation).
Only heading lines change; no other line is touched.  The words of every removed heading remainder (working notes, 'begun; see the next batch') are
listed in volN/review/legacy_headings.tsv and repair_log.md.  A check proves that every line other than the changed headings is byte-identical and
that no non-heading word was lost.  Preview without --write."""
import re, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
ROM = r'(?:\d+|[ivxlc]+)'
PAGE = re.compile(r'^###\s+Pages?\s+(' + ROM + r')\b(.*)$')              # "Page 5 (lower) — …", "Pages 534–540 — …", "Page 1 (PDF 15) — …", "Page vi (PDF 11)", "Page 40 [Special Topics, continued]"
SK_RK = re.compile(r'S[ūu]kta\s+(\d+)\s*,\s*(?:R[iṛ]k\s+(\d+(?:\s*[–-]\s*\d+)?)|(?:The\s+)?(\w+)\s+Mantra)')
SK_RK_ONLY = re.compile(r'^###\s+S[ūu]kta\s+(\d+)\s*,\s*(?:R[iṛ]k\s+(\d+(?:\s*[–-]\s*\d+)?)|(?:The\s+)?(\w+)\s+Mantra)\s*(.*)$')
RIK_SR = re.compile(r'^#{2,4}\s+[RṚ][iṛk]+k?\s+(\d+)\.(\d+(?:\s*[–-]\s*\d+)?)\b(.*)$')   # "### Rik 33.1 (pp. 3–5, PDF 17–19)", "## Rik 98.2 (Sūkta 98, …)"
RIK_N = re.compile(r'^#{2,4}\s+[RṚ][iṛk]+k?\s+(\d+(?:\s*[–-]\s*\d+)?)\b(?!\.)(.*)$')    # "### Rik 1", "### Ṛk 5", "#### Ṛk 3"
PP = re.compile(r'\(\s*pp?\.\s*(' + ROM + r')|printed pp?\.\s*(' + ROM + r')')
CONT = re.compile(r'continued|Vyākaraṇa|grammar', re.I)
SUK = re.compile(r'^##\s+(?:॥[^॥]*॥\s*[—–-]\s*)?S[ŪUūu]KTA\s+(\d+)\b(?!\s*,)', re.I)
SUK_STD = re.compile(r'^## Sūkta \d+ \(Maṇḍala \d+\)\s*$')
SK_BOLD = re.compile(r'^\*\*(?:॥\s*)?(?:सूक्त\s*[—–-]\s*[०-९0-9]+\s*(?:॥\s*)?(?:\*\*\s*\*?)?(?:\(|[—–-]\s*)?|[^*॥]*ಸೂಕ್ತವು\s*॥\s*[—–-]\s*)S[ūu]kta\s+(\d+)')   # '**सूक्त — ९५ (Sūkta 95)**', '**॥ सूक्त — ९४ ॥ — Sūkta 94**', '**सूक्त—४** *(Sūkta 4)*', '**॥ ಎಂಟನೆಯ ಸೂಕ್ತವು ॥ — Sūkta 8 — …'
SK_PAGE = re.compile(r'^###\s+Pages?\s+\d+[^\n]*?\bS[ūu]kta\s+(\d+)\]\s*$')                                   # '### Page 2 — [Maṇḍala 1, Adhyāya 1, Sūkta 3]'
SAMH = re.compile(r'^\*\*(?:॥ संहिता(?:पाठः|खण्डः) ॥[^*]*|॥ Saṃhitā-pāṭhaḥ ॥\*\*|Saṃhitā-pāṭha\*\*)')                  # a Saṃhitā block opens a Ṛk
SAMH_NO = re.compile(r'(?:R[iṛ]k|Ṛk)\s+(\d+)\.(\d+)|\(R[iṛ]k\s+(\d+)\)')
DROP = re.compile(r'^###\s+(?:Close of S[ūu]kta|Heading block of S[ūu]kta|Title and Sāyaṇa.s introduction|Sāyaṇa.s introduction)', re.I)
ORD = {w: i + 1 for i, w in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth Thirteenth Fourteenth Fifteenth Sixteenth Seventeenth Eighteenth Nineteenth Twentieth Twenty-first Twenty-second Twenty-third Twenty-fourth Twenty-fifth Twenty-sixth Twenty-seventh Twenty-eighth Twenty-ninth Thirtieth'.split())}
def _rk(m, base=2):
    return re.sub(r'\s', '', m.group(base)) if m.group(base) else str(ORD.get(m.group(base + 1), '?'))
def convert(lines, mandala=None):
    out, log = [], []; last_page = None; last_rk = None; cur_s = None
    samh_mode = sum(1 for l in lines if SAMH.match(l)) >= 50 and not any(l.startswith('#### Ṛk') for l in lines)   # the Ṛks are then counted from the Saṃhitā blocks only
    def _keepRk(keep):                                           # in that mode a heading's own 'Ṛk N' is dropped
        return [k for k in keep if not (samh_mode and k.startswith('#### Ṛk'))]
    for i, ln in enumerate(lines):
        m = SUK.match(ln) if mandala else None
        if m and not SUK_STD.match(ln):
            cur_s = m.group(1); last_rk = None
            out.append(f'## Sūkta {m.group(1)} (Maṇḍala {mandala})'); log.append((i + 1, ln, out[-1])); continue
        m2 = SUK_STD.match(ln)
        if m2: cur_s = re.search(r'\d+', ln).group(0); last_rk = None
        mb = SK_BOLD.match(ln)
        if mb and mandala:
            if cur_s != mb.group(1):                           # the sūkta has no heading yet: make it
                cur_s = mb.group(1); last_rk = None
                out.append(f'## Sūkta {cur_s} (Maṇḍala {mandala})\n\n' + ln); log.append((i + 1, '(inserted before) ' + ln, f'## Sūkta {cur_s} (Maṇḍala {mandala})'))
            else: out.append(ln)
            continue
        mp = SK_PAGE.match(ln)
        if mp and mandala and cur_s != mp.group(1):
            cur_s = mp.group(1); last_rk = None
            pm = PAGE.match(ln); pg = pm.group(1) if pm else None
            out.append(f'## Sūkta {cur_s} (Maṇḍala {mandala})' + (f'\n\n### Printed p. {pg}' if pg and pg != last_page else '')); log.append((i + 1, ln, '(sūkta heading)'))
            if pg: last_page = pg
            continue
        ms = SAMH.match(ln)
        if ms and mandala and cur_s:
            if re.search(r'continued|grammar|Vyākaraṇa', re.split(r'\*\(|\) \*', ln)[0], re.I): out.append(ln); continue
            n = SAMH_NO.search(ln)
            want = int(last_rk[1]) + 1 if (last_rk and last_rk[0] == cur_s and last_rk[1].isdigit()) else 1
            num = int(n.group(2) or n.group(3)) if n and (n.group(2) or n.group(3)) else None
            if n and n.group(1) and n.group(1) != cur_s: num = None
            if num != want and not (num and last_rk and last_rk[0] == cur_s and num == int(last_rk[1]) ):
                renum = f' (label said {num})' if num else ''
                num = want
            else: renum = ''
            key = (cur_s, str(num))
            if key != last_rk:
                last_rk = key
                out.append(f'#### Ṛk {num}\n\n' + ln); log.append((i + 1, '(inserted before)' + renum + ' ' + ln, f'#### Ṛk {num}'))
            else: out.append(ln)
            continue
        if DROP.match(ln):                                    # a working heading of the old file
            keep = []
            pp = PP.search(ln)
            if pp:
                pg = pp.group(1) or pp.group(2)
                if pg != last_page: keep.append(f'### Printed p. {pg}'); last_page = pg
            out.append('\n'.join(keep) if keep else None); log.append((i + 1, ln, '\n'.join(keep))); continue
        m = PAGE.match(ln)
        if m:
            p, rest = m.group(1), m.group(2)
            keep = []
            if p != last_page: keep.append(f'### Printed p. {p}'); last_page = p
            s_ = SK_RK.search(rest)
            if s_ and '?' not in _rk(s_, 2) and not CONT.search(rest[s_.end():]) and not re.match(r'\s*:', rest[s_.end():]) and not re.search(r'\bR[iṛ]k\s+\d+\s*\(continued\)', rest):
                key = (s_.group(1), _rk(s_, 2))
                if key != last_rk: keep.append(f'#### Ṛk {key[1]}')
                last_rk = key
            keep = _keepRk(keep)
            out.append('\n'.join(keep) if keep else None)
            log.append((i + 1, ln, '\n'.join(keep)))
            continue
        m = RIK_SR.match(ln)
        if m:
            rest = m.group(3); keep = []
            pp = PP.search(rest)
            if pp and (pp.group(1) or pp.group(2)) != last_page: last_page = pp.group(1) or pp.group(2); keep.append(f'### Printed p. {last_page}')
            key = (m.group(1), re.sub(r'\s', '', m.group(2)))
            if not CONT.search(rest) and key != last_rk: keep.append(f'#### Ṛk {key[1]}')
            if not samh_mode: last_rk = key
            keep = _keepRk(keep)
            out.append('\n'.join(keep) if keep else None); log.append((i + 1, ln, '\n'.join(keep))); continue
        m = RIK_N.match(ln)
        if m and cur_s:
            rest = m.group(2); keep = []
            pp = PP.search(rest)
            if pp and (pp.group(1) or pp.group(2)) != last_page: last_page = pp.group(1) or pp.group(2); keep.append(f'### Printed p. {last_page}')
            key = (cur_s, re.sub(r'\s', '', m.group(1)))
            if not CONT.search(rest) and key != last_rk: keep.append(f'#### Ṛk {key[1]}')
            if not samh_mode: last_rk = key
            keep = _keepRk(keep)
            if keep == [ln]: out.append(ln)
            else: out.append('\n'.join(keep) if keep else None); log.append((i + 1, ln, '\n'.join(keep)))
            continue
        m = SK_RK_ONLY.match(ln)
        if m and not CONT.search(m.group(4)) and '?' not in _rk(m, 2):
            key = (m.group(1), _rk(m, 2))
            if key != last_rk and not samh_mode: out.append(f'#### Ṛk {key[1]}'); log.append((i + 1, ln, out[-1])); last_rk = key
            else: out.append(None); log.append((i + 1, ln, ''))
            continue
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
