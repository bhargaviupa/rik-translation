#!/usr/bin/env python3
"""Write the English contents of a volume INTO its English md as the one standard section (Nov 28 2026; docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

  python3 publish/tools/frontmatter/contents_to_md.py N [--write] [--show 20]

Reads volN/contents_en.json (src = line of the Kannada contents source) and the Kannada contents (volN/pubcfg.json `contents`: source, start, end, fixes),
parsed by contents_parse.  Makes
    ## Table of Contents
    ### <heading of the contents>          (Maṇḍala / adhyāya lines)
    **45 — The forty-fifth sūkta, beginning ⟦…⟧** — p. 269
    <entry> — p. 269
and inserts it before the first adhyāya/sūkta heading of the md (replacing an earlier '## Table of Contents' section made by this tool).
Pages exactly as printed (the sūkta's page = the page of its first entry, or the page at the end of its own line).  An entry without a page is written
without ' — p.' and listed.  Without --write nothing is changed.  The edit is logged in volN/review/repair_log.md.  Never types Sanskrit: ⟦ ⟧ words come from the json."""
import re, sys, json, pathlib, datetime
PUB = pathlib.Path(__file__).resolve().parents[2]; ROOT = PUB.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import contents_parse
KD = dict(zip('೦೧೨೩೪೫೬೭೮೯', '0123456789'))
def build(n):
    cfg = json.loads((ROOT / f'vol{n}/pubcfg.json').read_text(encoding='utf8')); c = cfg['contents']
    en = {e['src']: e for e in json.loads((ROOT / cfg.get('contents_en', f'vol{n}/contents_en.json')).read_text(encoding='utf8'))}
    tr = ROOT / f'vol{n}/contents_src/contents_kn.md'          # the user's scan transcription, where there is one (end line: 'end of contents')
    if tr.exists():
        if 'end of contents' in tr.read_text(encoding='utf8'): c = {**c, 'source': f'vol{n}/contents_src/contents_kn.md', 'end': 'end of contents', 'start': 'ವಿಷಯಾನುಕ್ರಮಣಿಕೆ', 'fixes': None}
        else: c = {'source': f'vol{n}/contents_src/contents_kn.md', **c}          # an older transcription (Vols 28-30): the volume's own start/end words
    lines = (ROOT / c.get('source', cfg['supplied_md'])).read_text(encoding='utf-8').split('\n')
    fxp = ROOT / c['fixes'] if c.get('fixes') else None
    f = json.loads(fxp.read_text(encoding='utf8')) if fxp and fxp.exists() else {}
    blocks = contents_parse.parse(lines, c.get('start', 'ವಿಷಯಾನುಕ್ರಮಣಿಕೆ'), c.get('end', 'ಸಂಕೇತಾಕ್ಷರಗಳ'), f)
    for b in blocks:
        if b['t'] == 'item' and isinstance(f.get(str(b['src'])), int): b['page'] = f[str(b['src'])]
    first, cur = {}, None
    for b in blocks:
        if b['t'] == 'sukta': cur = b['src']
        elif b['t'] == 'item' and cur is not None and cur not in first: first[cur] = b.get('page')
    out, probs, nsuk, nent, pages = ['## Table of Contents', ''], [], 0, 0, []
    for b in blocks:
        t = en.get(b['src'], {}).get('en', '').strip()
        if not t: probs.append(f'line {b["src"]}: no English'); continue
        if b['t'] == 'item' and not b.get('page'):
            if re.fullmatch(r'(?i)publish|page number|.*\bartifacts\.?', t): probs.append(f'line {b["src"]}: dropped (not an entry of the print): {t}'); continue
            if re.search(r'(?i)adhy[āa]ya|aṣṭaka|maṇḍala|appendix|pariśiṣṭa', t): out += [f'### {t}', '']; continue      # a heading the parser took for an item
        if b['t'] in ('mandala', 'center'): out += [f'### {t}', '']; continue
        if b['t'] == 'sukta':
            nsuk += 1; pg = first.get(b['src']); mp = re.search(r'\s(\d{1,4})\s*$', b['text'])
            if mp: pg = int(mp.group(1))
            m = re.match(r'\s*(\d+)\.\s+(.*)', t, re.S)
            if not m: probs.append(f'line {b["src"]}: sūkta row has no number: {t[:40]}'); continue
            body = f'**{m.group(1)} — {m.group(2).rstrip(".")}**'
        else: pg = b.get('page'); body = t
        nent += 1
        if pg: pages.append(pg)
        else: probs.append(f'line {b["src"]}: no page: {t[:50]}')
        out += [body + (f' — p. {pg}' if pg else ''), '']
    return '\n'.join(out).rstrip() + '\n', dict(entries=nent, sutras=nsuk, first=pages[0] if pages else None, last=pages[-1] if pages else None,
                                              down=[(a, b) for a, b in zip(pages, pages[1:]) if b < a], probs=probs)
def drop_adhoc(lines):
    """an ad-hoc contents section of the draft ('## Viṣayānukramaṇike (Table of Contents) …'; to the next '## ' heading) is replaced by the standard one"""
    out, skip, n = [], False, 0
    for l in lines:
        if re.match(r'#{1,2} ', l):          # the section ends at the next '#' or '##' heading ('---' and '###' lines stay inside it)
            skip = l.startswith('## ') and bool(re.search(r'(?i)table of contents|viṣayānukramaṇike', l)) and l.strip() != '## Table of Contents'
            n += skip
        if not skip: out.append(l)
    return out, n
def cut_own(lines):
    """take out an earlier '## Table of Contents' section of this tool (to the next '#'/'##' heading or the '---' that closes it)"""
    s = next((i for i, l in enumerate(lines) if l.strip() == '## Table of Contents'), None)
    if s is None: return lines
    e = next((i for i in range(s + 1, len(lines)) if re.match(r'#{1,2} ', lines[i]) or lines[i].strip() == '---'), len(lines))
    if e < len(lines) and lines[e].strip() == '---': e += 1
    while e < len(lines) and not lines[e].strip(): e += 1
    return lines[:s] + lines[e:]
def place(lines):
    """the contents come AFTER the Preface (user, Nov 28 2026): before the first '#'/'##' heading after the preface heading, or before the first
    arabic '### Printed p. N' (the roman pages i, ii … are the preface), whichever comes first.  No preface: before the first adhyāya/sūkta heading."""
    pf = next((i for i, l in enumerate(lines) if re.match(r'(?i)## .*(preface|pīṭhike|pithike)', l)), None)
    if pf is not None:
        for i in range(pf + 1, len(lines)):
            if re.match(r'#{1,2} ', lines[i]) or re.match(r'### Printed p\. \d+\b', lines[i]): return i
        return len(lines)
    i = next((i for i, l in enumerate(lines) if i and re.match(r'(?i)## .*(s[ūu]kta|adhy[āa]ya|॥)', l)), None)
    if i is None: raise SystemExit('no place found')
    return i
def insert(md, sec):
    lines, nad = drop_adhoc(md.split('\n'))
    if nad: print(f'  ad-hoc contents sections replaced: {nad}')
    lines = cut_own(lines); i = place(lines); j = i
    while j > 0 and lines[j - 1].strip() in ('', '---'): j -= 1
    return '\n'.join(lines[:j] + [''] + sec.split('\n') + ['---', ''] + lines[i:])
def main(a):
    n = int(next(x for x in a if x.isdigit())); sec, st = build(n)
    sh = int(a[a.index('--show') + 1]) if '--show' in a else 0
    print(f'vol{n}: {st["entries"]} entries, {st["sutras"]} sūktas, pages {st["first"]}–{st["last"]}, going down: {st["down"]}')
    for p in st['probs']: print('  PROBLEM', p)
    if sh: print('\n'.join(sec.split('\n')[:sh]))
    if '--write' in a:
        p = ROOT / f'vol{n}/Rigveda_Samhita_Vol{n}_English_Translation.md'; md = p.read_text(encoding='utf8')
        new = insert(md, sec)
        if new != md:
            p.write_text(new, encoding='utf8')
            lg = ROOT / f'vol{n}/review/repair_log.md'; lg.parent.mkdir(exist_ok=True)
            with open(lg, 'a', encoding='utf8') as f:
                f.write(f'\n- {datetime.date.today()} — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py '
                        f'({st["entries"]} entries, {st["sutras"]} sūktas, pp. {st["first"]}–{st["last"]}); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).\n')
            print('written', p)
if __name__ == '__main__': main(sys.argv[1:])
