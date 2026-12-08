#!/usr/bin/env python3
"""Sāyaṇa-bhāṣya book from the Wikisource text, for every maṇḍala: units, task files, English check, queue, document.

    python3 tools/rv/wsbook.py units M S          # the numbered units of a sūkta (what the translator renders)
    python3 tools/rv/wsbook.py task M S           # writes sayana_book/task/M<m>_S<sss>.md, prints its path
    python3 tools/rv/wsbook.py check M S          # checks sayana_book/en/M<m>_S<sss>.md against the units
    python3 tools/rv/wsbook.py queue [GROUPS [WORDS]]   # the next sūktas still without verified English, grouped for translators
    python3 tools/rv/wsbook.py gists VOL          # the volume's own Gist of the bhāṣya, per Ṛk → sayana_book/gist/vol<VOL>.jsonl
    python3 tools/rv/wsbook.py build VOL [--english on|off] [--gist on|off] [--out FILE]
                                                  # writes vol<VOL>/Rigveda_Samhita_Vol<VOL>_Sayana_Bhashya.md (a volume's own sūktas)

Source: refs/wikisource/index/ws.sqlite (tools/rv/ws_index.py; rebuild it first on a new checkout). M = 0 is Sāyaṇa's Ṛgveda-bhāṣya-bhūmikā
(his general introduction) in four parts S = 1–4; its "Ṛks" are the printed pages 89–137 of the compilation edition. Nothing is corrected.

REFERENCE NUMBERS. Every unit has one: SBh M.S.R.U = Sāyaṇa-bhāṣya, maṇḍala M, sūkta S, Ṛk R (0 = Sāyaṇa's
introduction to the sūkta), unit U in Sāyaṇa's order within it. A Ṛk's reference is SBh M.S.R. The volumes cite
"SBh 1.137.2" for the Ṛk; the book prints each unit under its own number, with an anchor.

UNITS. The page gives Sāyaṇa's text on a Ṛk as one or more paragraphs. A paragraph is cut after each ॥ (or ।।); a
piece under 12 words joins the one before; a piece over 90 words is cut at a । near its middle. A paragraph after
the first one of a Ṛk that announces the ritual use of the NEXT Ṛk (it has सूत्रितं, इत्येषा, सवने, शस्त्रे,
याज्या, पशौ, प्रस्थित…) is moved to the front of that Ṛk (Sāyaṇa states the use before the Ṛk); the moves are
listed in vol<N>/review/ws_structure.tsv so that they can be looked at.

GIST AND ENGLISH (user, Dec 7 2026). No new English is made of Sāyaṇa's Sanskrit any more. The book takes the volume's own Gist of the
bhāṣya (selected lines of the volume's English file, never rewritten; `gists VOL`) and prints it under the units of its Ṛk. The English
already written in sayana_book/en/ is kept as a second layer. `build` has two switches: --gist on|off (default on) and --english on|off
(default on); the Sanskrit, the transliteration and the index are always printed.

THE ENGLISH FILE has one section per unit, `## SBh M.S.R.U`, nothing else. Sanskrit is cited as ⟦…⟧ copied from
the unit (checked letter for letter, as in tools/rv/BHASHYA_BRIEF.md rule 4); the script adds the transliteration.
A doubt is marked `**NOTE**{question}`; the question goes to vol<N>/review/ws_notes.tsv.
"""
import collections, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'publish'))
sys.path.insert(0, str(ROOT / 'publish' / 'tools' / 'translit'))
import bhashya_check as bc                        # form rules of the older reader: reused, not copied
from add_iast import deva_to_iast

WS = ROOT / 'refs' / 'wikisource'
SB = ROOT / 'sayana_book'
DB = WS / 'index' / 'ws.sqlite'
USE = re.compile('सूत्रितं|इत्येषा|इत्यृच|सवने|शस्त्रे|याज्या|पशौ|प्रस्थित|षष्ठेऽहनि|सोमातिरेके')
SQ = bc.SQUEEZE


def load(m, s):
    """{'revision', 'intro', 'rks': [{'n', 'samhita', 'pada', 'bhashya'}]} from the index. For m = 0 the "Ṛks" are printed pages."""
    import sqlite3
    if not DB.exists():
        sys.exit('no index: run  python3 tools/rv/ws_index.py build')
    con = sqlite3.connect(DB)
    row = con.execute('select revid from sukta where m=? and s=?', (m, s)).fetchone()
    if not row: sys.exit(f'{m}.{s}: not in the index')
    paras = {}
    for r, d in con.execute('select r, deva from para where m=? and s=? order by r, p', (m, s)):
        paras.setdefault(r, []).append(d)
    if m == 0:
        return {'revision': row[0], 'intro': '', 'rks': [{'n': r, 'samhita': '', 'pada': '', 'bhashya': '\n'.join(v)} for r, v in sorted(paras.items())]}
    rks = [{'n': r, 'samhita': a or b, 'pada': pl or '', 'bhashya': '\n'.join(paras.get(r, []))}
           for r, a, b, pl in con.execute('select r, samhita_acc, samhita, pada from rik where m=? and s=? order by r', (m, s))]
    return {'revision': row[0], 'intro': '\n'.join(paras.get(0, [])), 'rks': rks}


def cut(par):
    pieces = [x.strip() for x in re.split(r'(?<=॥)\s+(?=\S)|(?<=।।)\s+(?=\S)', par) if x.strip()]
    out = []
    for p in pieces:                                  # join short pieces to the one before
        if out and len(p.split()) < 12:
            out[-1] += ' ' + p
        else:
            out.append(p)
    if len(out) > 1 and len(out[0].split()) < 12:      # a short first piece joins the next
        out[1] = out[0] + ' ' + out[1]; out = out[1:]
    res = []
    for p in out:
        todo = [p]
        while todo:
            q = todo.pop(0)
            w = q.split()
            if len(w) <= 90:
                res.append(q); continue
            idx = [i for i, x in enumerate(w) if x.endswith('।') and 20 < i < len(w) - 20]
            if not idx:
                res.append(q); continue
            k = min(idx, key=lambda i: abs(i - len(w) / 2)) + 1
            todo[:0] = [' '.join(w[:k]), ' '.join(w[k:])]
    return res


def units_v1(m, s):
    """First cut (paragraph and ॥ pieces): [(ref, n, deva)] in Sāyaṇa's order, and the moved paragraphs."""
    d = load(m, s)
    ref = lambda n, k: f'{m}.{s}.{n}.{k}'
    out, moved, pre = [], [], []
    def add(n, pars):
        merged = []
        for par in pars:
            for u in cut(par):
                if merged and len(u.split()) < 12 and len(merged[-1].split()) < 40:
                    merged[-1] += ' ' + u                   # a short piece joins the one before, over a paragraph break too
                else:
                    merged.append(u)
        for k, u in enumerate(merged, 1):
            out.append((ref(n, k), n, u))
    add(0, [p for p in d['intro'].split('\n') if p.strip()])
    for r in d['rks']:
        pars = [p for p in r['bhashya'].split('\n') if p.strip()]
        own, nxt, flag = [], [], False
        for i, p in enumerate(pars):
            if m != 0 and i > 0 and (flag or USE.search(p)) and r['n'] < d['rks'][-1]['n']:
                flag = True; nxt.append(p)
            else:
                own.append(p)
        add(r['n'], pre + own)
        for p in nxt:
            moved.append((f'{m}.{s}', r['n'], r['n'] + 1, p[:70]))
        pre = nxt
    return out, moved, d


TAIL = re.compile(r'[\s"“”‘’\'()\[\]०-९0-9.,:;*°]+$')
WEAK = ('यद्वा', 'अथवा', 'किंच', 'किञ्च', 'तथा')


def ends_open(u):
    """True if the unit stops before the end of a sentence: no ।/॥ at the end, a line-end hyphen, or a lone connective."""
    x = TAIL.sub('', u)
    if x.endswith('-'):
        return True
    if not (x.endswith('।') or x.endswith('॥')):
        return True
    w = TAIL.sub('', x.rstrip('।॥ ')).split()
    return bool(w) and w[-1] in WEAK


def regroup(us):
    """Join consecutive first-cut units of one Ṛk where the earlier one stops mid-sentence (not above 150 words).
    Returns [(ref, n, deva, [old refs])]; a line-end hyphen is dropped with the join."""
    out = []
    for ref, n, u in us:
        if out and out[-1][1] == n and ends_open(out[-1][2]) and len(out[-1][2].split()) + len(u.split()) <= 150:
            prev = out[-1]
            a = prev[2].rstrip()
            joined = (a[:-1].rstrip() + u.lstrip()) if TAIL.sub('', a).endswith('-') else a + ' ' + u
            out[-1] = (prev[0], n, joined, prev[3] + [ref])
        else:
            out.append((ref, n, u, [ref]))
    k, res = {}, []
    for ref, n, u, olds in out:                                   # renumber within each Ṛk
        k[n] = k.get(n, 0) + 1
        res.append((ref.rsplit('.', 1)[0] + f'.{k[n]}', n, u, olds))
    return res


def units(m, s):
    """[(ref, n, deva)] in Sāyaṇa's order (units cut at sentence ends), the moved paragraphs, the page data."""
    us, moved, d = units_v1(m, s)
    return [(r, n, u) for r, n, u, _ in regroup(us)], moved, d


def volume_for(m, s):
    """The volume whose English file has this sūkta (only the volume document needs it)."""
    for v in sorted(ROOT.glob('vol*/volcfg.json')):
        c = json.loads(v.read_text(encoding='utf-8'))
        f = ROOT / c.get('out', {}).get('en', '')
        if m in c.get('mandalas', []) and f.is_file() and re.search(rf'^## Sūkta {s} ', f.read_text(encoding='utf-8'), flags=re.M):
            return c['vol']
    return None


def paths(m, s, vol=None):
    return SB / 'task' / f'M{m}_S{s:03d}.md', SB / 'en' / f'M{m}_S{s:03d}.md'


def cmd_task(m, s):
    us, moved, d = units(m, s)
    tp, ep = paths(m, s)
    tp.parent.mkdir(parents=True, exist_ok=True)
    what = 'the Ṛgveda-bhāṣya-bhūmikā, part ' + str(s) + ' (printed pages ' + str(min(r['n'] for r in d['rks'])) + '–' + str(max(r['n'] for r in d['rks'])) + '; each "Ṛk" below is a printed page)' if m == 0 else f'{m}.{s}'
    L = [f'# Task: English of Sāyaṇa\'s bhāṣya on {what}; text of sa.wikisource.org rev. {d["revision"]}', '',
         f'Write your English to `{ep.relative_to(ROOT)}` — one section `## SBh M.S.R.U` for each unit below, in this order, '
         'nothing else (rules: tools/rv/BHASHYA_BRIEF.md 1, 2, 4, 5, 6, 8 and docs/WSBOOK_BRIEF.md).', '']
    byn = {}
    for r in us: byn.setdefault(r[1], []).append(r)
    rks = {r['n']: r for r in d['rks']}
    for n in sorted(byn):
        L.append(f'## {"Introduction" if n == 0 and m else ("Page " + str(n)) if m == 0 else "Ṛk " + str(n)}')
        if n and m:
            L += ['', '> Saṃhitā: ' + rks[n]['samhita'].replace('\n', ' / '), '> Pada: ' + rks[n]['pada'].replace('\n', ' / ')]
        for ref, _, u in byn[n]:
            L += ['', f'### SBh {ref}', '', '> ' + u]
        L.append('')
    tp.write_text('\n'.join(L), encoding='utf-8')
    print(f'task: {tp.relative_to(ROOT)}\nwrite your English to: {ep.relative_to(ROOT)}\n{len(us)} units')
    return 0


def render(raw, notes, where):
    def note(mm):
        notes.append((where, re.sub(r'[⟦⟧]', '', mm.group(1)).strip(), re.sub(r'[⟦⟧]', '', raw[max(0, mm.start() - 60):mm.start()]).replace('\n', ' ').strip()))
        return '**NOTE**'
    t = re.sub(r'\*\*NOTE\*\*\{([^{}]*)\}', note, raw)
    t = re.sub(r'(?<=\S)\*\*NOTE\*\*', ' **NOTE**', t)
    L = '[ऀ-॥॰-ॿ]'
    unh = lambda q: re.sub(f'(?<={L})-\\s*(?={L})', '', q.strip())
    return re.sub(r'⟦(.*?)⟧', lambda x: f'{unh(x.group(1))} (*{deva_to_iast(unh(x.group(1)))}*)', t, flags=re.S)


def read_en(path):
    parts = re.split(r'^## (.+)$', path.read_text(encoding='utf-8'), flags=re.M)
    return parts[0], [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]


def check(m, s, quiet=False):
    us, _, _ = units(m, s)
    _, ep = paths(m, s)
    if not ep.exists():
        print(f'{m}.{s}: no English file yet ({ep.relative_to(ROOT)})'); return 2
    pre, got = read_en(ep)
    faults = []
    if pre.strip(): faults.append('text before the first heading')
    want = [f'SBh {r[0]}' for r in us]
    if [h for h, _ in got] != want:
        gh = [h for h, _ in got]
        miss = [w for w in want if w not in gh]; extra = [g for g in gh if g not in want]
        faults.append(f'headings differ from the units: missing {miss[:6]}, unexpected {extra[:6]}, order {"ok" if not miss and not extra else "?"}')
    deva = {f'SBh {r[0]}': r[2] for r in us}
    words = 0
    for h, body in got:
        u = deva.get(h)
        if u is None: continue
        ud = SQ.sub('', u)
        if not body.strip(): faults.append(f'{h}: empty')
        if body.count('⟦') != body.count('⟧'): faults.append(f'{h}: unbalanced ⟦ ⟧')
        quotes = re.findall(r'⟦(.*?)⟧', body, flags=re.S)
        for q in quotes:
            if SQ.sub('', q).replace('-', '') not in ud.replace('-', ''):
                faults.append(f'{h}: ⟦{q[:50]}⟧ is not in this unit letter for letter')
            if bc.PROSE.search(q):
                faults.append(f'{h}: ⟦{q[:60]}⟧ takes in Sāyaṇa\'s connecting words: cite only the word or rule')
        outside = re.sub(r'⟦.*?⟧', '', body, flags=re.S)
        mm = bc.DEVA.search(outside)
        if mm: faults.append(f'{h}: Devanagari outside ⟦ ⟧ near "{outside[max(0, mm.start() - 25):mm.start() + 15].strip()}"')
        refs = re.sub(r'[.–—]', '-', ud)
        for r in bc.REF.findall(re.sub(r'\*\*NOTE\*\*\{[^{}]*\}', '', outside)):
            if re.sub(r'[.–]', '-', r).translate(bc.TO_DEVA) not in refs:
                faults.append(f'{h}: the reference {r} is not in this unit')
        for g in bc.roman_gloss(outside):
            faults.append(f'{h}: Sanskrit in Roman letters inside brackets {g}')
        words += len(outside.split())
    print(f'{m}.{s}: {len(us)} units, {sum(len(r[2].split()) for r in us)} Sanskrit words → {words} English words')
    if faults:
        print('FAULTS:'); [print('  - ' + f) for f in faults]; return 1
    print('VERIFIED (form only: units complete and in order, citations copied from the unit, no typed Sanskrit in brackets)')
    return 0


def volume_pages(vol):
    """{(m, sūkta, ṛk): printed page where the volume's heading 'Ṛk n' stands}, and {(m, sūkta): first page}."""
    c = json.loads((ROOT / f'vol{vol}' / 'volcfg.json').read_text(encoding='utf-8'))
    m0 = (c.get('mandalas') or [None])[0]
    page, m, s, pg, spg = None, m0, None, {}, {}
    for l in (ROOT / c['out']['en']).read_text(encoding='utf-8').split('\n'):
        mm = re.match(r'### Printed p\. (\S+)', l)
        if mm: page = mm.group(1); continue
        mm = re.match(r'## Maṇḍala (\d+)\s*$', l)
        if mm: m = int(mm.group(1)); continue
        mm = re.match(r'## Sūkta (\d+)(?: \(Maṇḍala (\d+)\))?', l)
        if mm:
            s = int(mm.group(1)); m = int(mm.group(2)) if mm.group(2) else m
            spg[(m, s)] = page; continue
        mm = re.match(r'#### Ṛk (\d+)\s*$', l)
        if mm and s: pg[(m, s, int(mm.group(1)))] = page
    return pg, spg


GIST_DIR = SB / 'gist'
GIST_HEAD = '##### Gist of the bhāṣya'
GIST_LINE = re.compile(r'^\*\[?Gist')


def cmd_gists(vol):
    """The volume's own Gist of the bhāṣya, selected (never rewritten), one record per paragraph: {vol, m, s, r (0 = the sūkta's introduction), text}.
    Two layouts: a `##### Gist of the bhāṣya` heading (Vols 11, 16–21), and a paragraph beginning `*Gist` / `*[Gist` (Vols 12, 14, 15)."""
    c = json.loads((ROOT / f'vol{vol}' / 'volcfg.json').read_text(encoding='utf-8'))
    m0 = (c.get('mandalas') or [None])[0]
    lines = (ROOT / c['out']['en']).read_text(encoding='utf-8').split('\n')
    m, s, r, recs, i = m0, None, 0, [], 0
    while i < len(lines):
        l = lines[i]
        mm = re.match(r'## Maṇḍala (\d+)\s*$', l)
        if mm: m = int(mm.group(1))
        mm = re.match(r'## Sūkta (\d+)(?: \(Maṇḍala (\d+)\))?', l)
        if mm: s = int(mm.group(1)); m = int(mm.group(2)) if mm.group(2) else m; r = 0
        mm = re.match(r'#### Ṛk (\d+)', l)
        if mm: r = int(mm.group(1))
        if s and (l.startswith(GIST_HEAD) or GIST_LINE.match(l)):
            j = i + 1 if l.startswith(GIST_HEAD) else i
            body = []
            while j < len(lines) and (l.startswith(GIST_HEAD) and not lines[j].startswith('#') or not l.startswith(GIST_HEAD) and lines[j].strip()):
                body.append(lines[j]); j += 1
            text = '\n'.join(body).strip()
            if text: recs.append({'vol': vol, 'm': m, 's': s, 'r': r, 'text': text})
            i = j; continue
        i += 1
    GIST_DIR.mkdir(exist_ok=True)
    out = GIST_DIR / f'vol{vol}.jsonl'
    out.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in recs), encoding='utf-8')
    rks = {(x['m'], x['s'], x['r']) for x in recs}
    print(f'{out.relative_to(ROOT)}: {len(recs)} gist paragraphs for {len(rks)} Ṛks/introductions in {len({(x["m"], x["s"]) for x in recs})} sūktas')
    return 0


PDF_STOP = re.compile(r'^(WORD MEANING|PURPORT|SPECIAL TOPICS|P ?A ?D ?A P|Printed English|S Ā YA|Ṛk \d+\.\d+\.\d+)')
PDF_FURN = re.compile(r'^(REVIEW COPY|build \d+ ·|Kannada edition p\.|\d{1,4}$|Maṇḍala \d+ ·.*Sūkta)')
PDF_START = re.compile(r'^(["“]|\(?(Translation|Sense|Meaning|Gist|Kannada Commentary|Summary|Printed))')


def cmd_gists_pdf(vol, pdf=None):
    """Volumes 1-10 (user, Dec 8 2026): the gist is read from the review PDF (`volN/review/volN_full_Eng.pdf`, on main), where each Ṛk (`Ṛk M.S.R`)
    has a `Gist of the Bhāṣya` heading followed by the Sanskrit/IAST bhāṣya and then the English. The English (from its first label or quotation mark
    to WORD MEANING / PURPORT / next heading) is copied unchanged apart from joining lines; Ṛks without the heading get no gist. Vol 1 is skipped (user)."""
    import subprocess, collections
    pdf = pdf or str(ROOT / f'vol{vol}' / 'review' / f'vol{vol}_full_Eng.pdf')
    if not os.path.exists(pdf):
        print(f'{pdf} not found (it is on origin/main: git show origin/main:vol{vol}/review/vol{vol}_full_Eng.pdf)'); return 1
    L = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True, check=True).stdout.split('\n')
    got, key, skipped, cur = collections.OrderedDict(), None, 0, None
    for i, l in enumerate(L):
        m = re.match(r'^Ṛk (\d+)\.(\d+)\.(\d+)', l)
        if m: key = tuple(map(int, m.groups())); continue
        m = re.match(r'^Sūkta (\d+) \(Maṇḍala (\d+)\)\s*$', l)
        if m: cur = (int(m.group(2)), int(m.group(1)))
        if not l.startswith('Gist of the Bh'): continue
        body = []
        for j in range(i + 1, len(L)):
            t = L[j]
            if PDF_STOP.match(t) or t.startswith('Gist of the Bh'): break
            if not PDF_FURN.match(t): body.append(t)
        st = next((x for x, t in enumerate(body) if PDF_START.match(t) and not re.search(r'[\u0900-\u097F]', t)), None)
        if st is None:   # Vols 22+: the English follows the heading directly, without a label
            st = next((x for x, tt in enumerate(body) if tt.strip()), None)
            if st is not None and re.search(r'[\u0900-\u097F]', body[st]) and not re.search(r'[A-Za-z]{4}', body[st]): st = None
        if st is None or key is None: skipped += 1; continue
        k2 = key if (cur is None or cur == key[:2]) else (cur[0], cur[1], 0)   # the sūkta's introduction precedes its first Ṛk heading
        txt = ''
        for t in (x.strip() for x in body[st:] if x.strip()):
            txt = txt[:-1] + t if txt.endswith('\u2010') else (txt + ' ' + t if txt else t)
        got.setdefault(k2, []).append(txt)
    recs = [{'vol': vol, 'm': k[0], 's': k[1], 'r': k[2], 'text': t} for k, v in got.items() for t in v]
    GIST_DIR.mkdir(exist_ok=True)
    out = GIST_DIR / f'vol{vol}.jsonl'
    out.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in recs), encoding='utf-8')
    print(f'{out.relative_to(ROOT)}: {len(recs)} gist paragraphs for {len(got)} Ṛks; {skipped} gist headings had no English or no Ṛk and were left out')
    return 0


def load_gists(vol):
    f = GIST_DIR / f'vol{vol}.jsonl'
    if not f.exists(): cmd_gists(vol)
    g = {}
    for l in f.read_text(encoding='utf-8').splitlines():
        x = json.loads(l); g.setdefault((x['m'], x['s'], x['r']), []).append(x['text'])
    return g


def cmd_build(vol, english=True, gist=True, out_path=None):
    gists = load_gists(vol) if gist else {}
    pg, spg = volume_pages(vol) if (ROOT / f'vol{vol}' / 'volcfg.json').exists() else ({}, {})
    if not spg:      # Vols 2-10, 22-30: no labelled volume text; the sūktas are those between the first and last sūkta that have a gist, pages unknown
        pg, spg = {}, {}
        recs = [json.loads(l) for l in (GIST_DIR / f'vol{vol}.jsonl').read_text(encoding='utf-8').split('\n') if l.strip()]
        major = collections.Counter(x['m'] for x in recs).most_common(1)[0][0]
        ks = sorted({(x['m'], x['s']) for x in recs if abs(x['m'] - major) <= 1 and (x['m'], x['s']) >= (major, 0)} or {(x['m'], x['s']) for x in recs})
        import sqlite3
        spg = {(m, s): '?' for m, s in sqlite3.connect(DB).execute('select m, s from sukta order by m, s').fetchall() if ks[0] <= (m, s) <= ks[-1]}
    keys = sorted(spg)
    mands = sorted({m for m, _ in keys})
    notes, moved_all, cover, body = [], [], [], []
    for m, s in keys:
        us, moved, d = units(m, s)
        moved_all += moved
        _, ep = paths(m, s)
        en = dict(read_en(ep)[1]) if ep.exists() else {}
        have = sum(1 for r in us if f'SBh {r[0]}' in en and en[f'SBh {r[0]}'].strip())
        byn = {}
        for r in us: byn.setdefault(r[1], []).append(r)
        gh = sum(1 for n in byn if gists.get((m, s, n)))
        cover.append((m, s, len(d['rks']), len(us), have, gh, len(byn), d['revision']))
        body += [f'', f'## Sūkta {m}.{s}', '',
                 f'*Volume {vol}: Sūkta {s} begins at printed p. {spg.get((m, s), "?")}. Text of sa.wikisource.org, revision {d["revision"]}.*', '']
        rks = {r['n']: r for r in d['rks']}
        for n in sorted(byn):
            title = 'Sāyaṇa\'s introduction' if n == 0 else f'Ṛk {n}'
            where = '' if n == 0 else f' — Volume {vol}, printed p. {pg.get((m, s, n), "?")}'
            body += [f'<a id="SBh-{m}.{s}.{n}"></a>', f'### SBh {m}.{s}.{n} · {title}{where}', '']
            if n:
                r = rks[n]
                body += ['**Saṃhitā**', '', '> ' + '  \n> '.join(r['samhita'].split('\n')), '',
                         '> *' + '*  \n> *'.join(deva_to_iast(x) for x in r['samhita'].split('\n')) + '*', '',
                         '**Pada**', '', '> ' + '  \n> '.join(r['pada'].split('\n')), '',
                         '> *' + '*  \n> *'.join(deva_to_iast(x.replace('ऽ', '-')) for x in r['pada'].split('\n')) + '*', '']
            for ref, _, u in byn[n]:
                h = f'SBh {ref}'
                e = en.get(h, '').strip()
                body += [f'<a id="SBh-{ref}"></a>', f'**{h}**', '', '> ' + u, '', f'*{deva_to_iast(u)}*', '']
                if english:
                    body += [render(e, notes, ref), ''] if e else ['**[English not yet written]**', '']
            if gist and gists.get((m, s, n)):
                body += [f'**Gist of the bhāṣya (Volume {vol})**', ''] + [x + '\n' for x in gists[(m, s, n)]]
    tot_units = sum(x[3] for x in cover); tot_have = sum(x[4] for x in cover)
    tot_g = sum(x[5] for x in cover); tot_gn = sum(x[6] for x in cover)
    msel = ', '.join(str(m) for m in mands)
    parts = ['Sanskrit', 'transliteration'] + (['the volume\'s Gist'] if gist else []) + (['English'] if english else [])
    head = [f'# Sāyaṇa\'s Ṛgveda-bhāṣya, Volume {vol} (Maṇḍala {msel}, Sūktas {keys[0][1]}–{keys[-1][1]}): ' +
            ' and '.join(', '.join(parts[:-1]) and [', '.join(parts[:-1]), parts[-1]] or parts),
            '', '*The Sanskrit is the text of sa.wikisource.org (revision numbers below), not the volume\'s machine-read text. '
            'Nothing in it has been compared with the printed edition.' +
            (' The Gist of each Ṛk is the volume\'s own Gist of the bhāṣya, as printed in the volume.' if gist else '') +
            (' The English of the Sanskrit units is a direct translation made unit by unit; it has not yet had a second reading by a person.' if english else '') + '*', '',
            '## How to cite', '',
            'Every unit has a number **SBh M.S.R.U**: Sāyaṇa-bhāṣya, maṇḍala M, sūkta S, Ṛk R (**0** = Sāyaṇa\'s introduction to the sūkta), '
            'unit U in Sāyaṇa\'s order. A Ṛk is **SBh M.S.R**; the volume\'s Ṛk headings can say "Sāyaṇa: SBh 1.137.2". Each unit is shown in Devanagari, '
            'in transliteration (made by script, accents not shown)' + (' and in English' if english else '') + '. The index gives, for every Ṛk, its units and the printed page of the volume where the Ṛk begins.', '',
            f'Coverage: {len(keys)} sūktas, {sum(x[2] for x in cover)} Ṛks, {tot_units} units' +
            (f'; the volume\'s Gist for {tot_g} of {tot_gn} Ṛks and introductions' if gist else '') +
            (f'; English written for {tot_have} units' if english else '') + '.', '',
            '## Index', '', '| Sūkta | Ṛk | Units | Volume p. |', '|---|---|---|---|']
    for m, s in keys:
        us, _, d = units(m, s)
        byn = {}
        for r in us: byn.setdefault(r[1], []).append(r[0])
        for n in sorted(byn):
            a, b = byn[n][0], byn[n][-1]
            head.append(f'| {m}.{s} | {"intro" if n == 0 else n} | [{a}](#SBh-{m}.{s}.{n}) – {b.rsplit(".", 1)[1]} | {"—" if n == 0 else pg.get((m, s, n), "?")} |')
    vd = ROOT / f'vol{vol}'
    doc = pathlib.Path(out_path) if out_path else (vd / f'Rigveda_Samhita_Vol{vol}_Sayana_Bhashya.md' if vd.exists() else SB / 'book' / f'Rigveda_Samhita_Vol{vol}_Sayana_Bhashya.md')
    doc.parent.mkdir(parents=True, exist_ok=True)
    doc.write_text('\n'.join(head + body) + '\n', encoding='utf-8')
    rv = doc.parent / ('review' if vd.exists() else 'review_v%d' % vol); rv.mkdir(exist_ok=True)
    (rv / 'ws_structure.tsv').write_text('sūkta\tparagraph at end of Ṛk\tmoved to the front of Ṛk\tbeginning of the paragraph\n' +
                                         ''.join('\t'.join(map(str, x)) + '\n' for x in moved_all), encoding='utf-8')
    if english: (rv / 'ws_notes.tsv').write_text('unit\tquestion\tbefore\n' + ''.join('\t'.join(x) + '\n' for x in notes), encoding='utf-8')
    print(f'{doc.relative_to(ROOT) if doc.is_relative_to(ROOT) else doc}: {len(keys)} sūktas, {tot_units} units; '
          f'gist {"on" if gist else "off"} ({tot_g}/{tot_gn} Ṛks), English {f"on ({tot_have} of {tot_units} units written)" if english else "off"}; {len(notes)} NOTEs; {len(moved_all)} paragraphs moved to the next Ṛk')
    return 0


def cmd_queue(ngroups=6, maxwords=3000):
    """Next sūktas (in order: the bhūmikā parts first, then maṇḍala 1…) whose English is missing or does not pass `check`, and that are not
    listed in sayana_book/in_progress.txt (one "M S" per line, kept by the dispatcher). Grouped for translators up to MAXWORDS Sanskrit words."""
    import sqlite3, io, contextlib
    con = sqlite3.connect(DB)
    busy = set()
    f = SB / 'in_progress.txt'
    if f.exists():
        for l in f.read_text(encoding='utf-8').split('\n'):
            if l.split(): busy.add(tuple(int(x) for x in l.split()[:2]))
    allsk = con.execute('select m, s from sukta order by m, s').fetchall()
    groups, cur, w = [], [], 0
    for m, s in allsk:
        if (m, s) in busy: continue
        ep = paths(m, s)[1]
        if ep.exists():
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                rc = check(m, s)
            if rc == 0: continue
        nw = sum(len(x[2].split()) for x in units(m, s)[0])
        if cur and (w + nw > maxwords or cur[-1][0] != m):
            groups.append((cur, w)); cur, w = [], 0
            if len(groups) >= ngroups: break
        cur.append((m, s)); w += nw
    else:
        if cur: groups.append((cur, w))
    for g, w in groups[:ngroups]:
        print(' '.join(f'{m}.{s}' for m, s in g), f'  ({w} Sanskrit words)')
    return 0


def main(a):
    if not a: sys.exit(__doc__)
    if a[0] == 'queue': return cmd_queue(*(int(x) for x in a[1:3]))
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == 'gists-pdf': return cmd_gists_pdf(int(a[1]), a[2] if len(a) > 2 else None)
    if a[0] == 'gists': return cmd_gists(int(a[1])) if int(a[1]) >= 11 else cmd_gists_pdf(int(a[1]), a[2] if len(a) > 2 else None)
    if a[0] == 'build':
        opt = {'english': True, 'gist': True, 'out': None}
        rest = a[2:]
        while rest:
            k = rest.pop(0)
            if k in ('--english', '--gist') and rest and rest[0] in ('on', 'off'): opt[k[2:]] = rest.pop(0) == 'on'
            elif k == '--out' and rest: opt['out'] = rest.pop(0)
            else: sys.exit(f'build: unknown option {k}')
        return cmd_build(int(a[1]), opt['english'], opt['gist'], opt['out'])
    if a[0] == 'queue': return cmd_queue(*(int(x) for x in a[1:3]))
    m, s = int(a[1]), int(a[2])
    if a[0] == 'units':
        us, moved, _ = units(m, s)
        for r in us: print(f'SBh {r[0]}  ({len(r[2].split())} words)  {r[2][:110]}')
        print(f'{len(us)} units; moved: {moved}'); return 0
    if a[0] == 'task': return cmd_task(m, s)
    if a[0] == 'check': return check(m, s)
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
