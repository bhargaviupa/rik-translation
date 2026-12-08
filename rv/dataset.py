"""`rv dataset VOL [VOL …]`: the searchable dataset of the volumes (pilot, Nov 29 2026; docs/DATASET.md).

Made from each volume's units (volN/data/units.jsonl, DESIGN §3) and the "Table of Contents" section of its English file; nothing is typed and no
volume file is changed.  Writes (generated, not committed):
  dataset/out/rigveda.sqlite   tables units, words, contents, topics + full-text search (FTS5) that ignores script and diacritics
  dataset/out/index.html       one self-contained page: search, read a Ṛk with all its parts, browse topics and the original's contents
Every row carries the standard address Maṇḍala.Sūkta.Ṛk and the page of the Kannada edition, so that other people's data can be joined to it.
Layers stay apart (sa = Sanskrit, kn = the edition's Kannada, en = our English), because their sources and licences differ."""
import re, os, csv, json, sqlite3, unicodedata, collections, html
from .common import *
from . import grammar

ACCENTS = re.compile('[॒॑᳐-᳿꣠-ꣿ]')          # Vedic accent marks: taken out before a search key is made
KIND_ORDER = ['preface', 'intro', 'samhita', 'pada', 'bhashya', 'summary', 'pratipada', 'bhavartha', 'english', 'vishesha', 'grammar', 'loose']
NOTE = re.compile(r'\s*(?:⟨NOTE(?::\d+)?⟩|\*\*NOTE\*\*(?:\{[^}]*\})?)')      # the mark of an open question: it never goes into the dataset's text
WORD = re.compile(r'^-\s*(.+?)\s*\(\*(.+?)\*\)\s*[—–-]+\s*(.+)$')        # a line of the word meanings: - देव (*deva*)—meaning

RUNIN = re.compile(r'([ऀ-ॿ][ऀ-ॿ\s]*?)\s*\(\*([^*]+)\*\)\s*[—–]+\s*(.*?)(?=\s*[ऀ-ॿ][ऀ-ॿ\s]*\(\*[^*]+\*\)\s*[—–]|$)')      # word meanings run on in one paragraph (older volumes): देव (*deva*)—meaning. अग्ने (*agne*)—…

BOLDW = re.compile(r'\*\*\s*\(?([ऀ-ॿ][ऀ-ॿ\s।()]*?)\)?\s*(?:\(+\*?([^)*]+?)\*?\)+)?\s*\*\*\s*[—–:-]+\s*(.*?)(?=\s*[|;,.]?\s*(?:-\s*)?\*\*\s*\(?[ऀ-ॿ]|$)')      # the old volumes: **देव (deva)** — meaning | **अग्ने** — …
PGMARK = re.compile(r'^\*?\(pp?\.\s*[\divxlc–-]+\)\*?\s*[—–]?\s*["“]?')      # a page mark the older files put before a part's text: *(p. 107)* — "…  (it is not a headword)
LATW = re.compile(r'\(?\*{1,2}([^*]{1,60}?)\*{1,2}\)?\s*[—–]\s*(.*?)(?=[;.]\s*\(?\*{1,2}[^*]{1,60}\*{1,2}\)?\s*[—–]|$)')      # *indraḥ* — Indra; *gavām* — of cows; … (headwords in Latin letters only)

def fold(s):
    """the search key: Latin letters without diacritics, lower case (Savitṛ, savitr and सवितृ meet in 'savitr')"""
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'[mn](?=[kgcjtdpb])', 'n', s)                 # anusvāra and the class nasal meet too: iṃdra (the edition) = indra (the reference), saṃgha = saṅgha

def to_deva(kn_lines):
    return [kn2deva(l) for l in kn_lines]                    # the project's own transliteration (publish/tools/translit), as in the books

def to_iast(deva):
    return deva_to_iast(ACCENTS.sub('', deva))

def flat(items, want):
    """text of a unit's item list; want = 'text' (running text) or 'block' (Sanskrit lines)"""
    out = []
    for it in items or []:
        if it[0] == 'text' and want == 'text': out.append(it[1])
        elif it[0] == 'block' and want == 'block': out += it[1]
    return out

_REF = {}
def ref_count(m, s):
    """number of verses of sūkta m.s in the reference text (0: the reference has no such sūkta)"""
    if m not in _REF:
        c = collections.Counter()
        for (m_, s_, r_) in read_reference([m]): c[s_] = max(c[s_], r_)
        _REF[m] = c
    return _REF[m][s]

def prose_volume(vol):
    """a volume of chapters with a few sūktas at its end (Vol 1): more than half of its pages stand in units without a Ṛk"""
    path = os.path.join(vol_paths(vol)['data'], 'units.jsonl'); n = collections.Counter()
    for l in open(path, encoding='utf8'): n[bool(json.loads(l).get('rk'))] += l.count('["page",')
    return n[False] > n[True]

def volume_rows(vol, english=True, rks_only=False):
    """-> (units, words) as lists of dicts, in the order of the book.  english=False: the volume's English is not laid into its units (an old
    volume, whose English file goes by pages): the units give the Sanskrit and the Kannada of each Ṛk only"""
    path = os.path.join(vol_paths(vol)['data'], 'units.jsonl')
    U = [json.loads(l) for l in open(path, encoding='utf8')]
    units, words, page, seq = [], [], None, 0; seen = collections.Counter()
    for u in U:
        start_page = page
        for it in u.get('kn') or []:
            if it[0] == 'page':
                if start_page is None or not any(x[0] in ('text', 'block') for x in (u.get('kn') or [])[:(u.get('kn') or []).index(it)]): start_page = it[1]
                page = it[1]
        kind = u['kind']; m, s, rk = u.get('m'), u.get('s'), u.get('rk')
        if rks_only and not rk: continue
        en_items = (u.get('en') or []) if english else []
        en = NOTE.sub('', '\n'.join(flat(en_items, 'text'))).strip()
        kn = '\n'.join(flat(u.get('kn'), 'text')).strip()
        if kind == 'samhita' and u.get('ref'): sa = list(u['ref'])
        else:
            blk = u.get('kn_corrected') or flat(u.get('kn'), 'block')
            sa = to_deva(blk) if blk else flat(en_items, 'block')            # an introduction keeps Sāyaṇa's lines among its English items, already in Devanagari
        sa = '\n'.join(sa).strip()
        if not (en or kn or sa): continue
        if kind == 'appendix':                                                   # the Pariśiṣṭa after a sūkta: prose, one row per English paragraph; its Kannada on the first row
            paras = [x for x in (NOTE.sub('', y).strip() for y in flat(en_items, 'text')) if x] or ['']
            for k, para in enumerate(paras):
                seq += 1
                units.append(dict(id=f"{u['id']}.{k + 1:04d}", rk_to=None, vol=vol, mandala=m, sukta=s, rk=None, kind='prose', seq=seq, page=start_page if k == 0 else None, title='', en=para,
                                  sa='', sa_iast='', kn=kn if k == 0 else '', state=u.get('state') or '', open_notes=len(u.get('notes') or []) if k == 0 else 0,
                                  grp=f'{vol}:{m}.{s}.appendix', label=f'RV {m}.{s} · Pariśiṣṭa', gtitle=f'Pariśiṣṭa after Maṇḍala {m} · Sūkta {s}'))
            continue
        if kind == 'unplaced':                                                   # English of an old volume that could not be placed at Ṛk level (rv import, parse_old): prose rows, as before
            for k, para in enumerate(x for x in (NOTE.sub('', y).strip() for y in flat(en_items, 'text')) if x):
                seq += 1
                units.append(dict(id=f"{u['id']}.{k + 1:04d}", rk_to=None, vol=vol, mandala=m, sukta=s, rk=None, kind='prose', seq=seq, page=u.get('page'), title='', en=para, sa='', sa_iast='', kn='',
                                  state=u.get('state') or '', open_notes=0, grp=f"{vol}:{u['id']}", label=(f'RV {m}.{s} · ' if m and s else '') + f'Vol {vol}', gtitle=((f'Maṇḍala {m} · Sūkta {s} · ' if m and s else '') + (u.get('head') or 'not placed at Ṛk level'))))
            continue
        seq += 1; seen[u['id']] += 1; to = u.get('rk_to') if rk else None
        uid = u['id'] if seen[u['id']] == 1 else f"{u['id']}~{seen[u['id']]}"          # an id the units give twice (a part printed twice in the supplied text) stays apart
        rks = f'{rk}–{to}' if to else rk
        title = ''
        if kind == 'vishesha' and en:                                            # a special-topic note opens with the word it discusses: "Indra—The commentator …"
            t = re.match(r'^\s*(.{2,60}?)\s*[—–]\s*\S', en)
            if t and '.' not in t.group(1): title = re.sub(r'^[-\s*]+|\*+', '', re.sub(r'\s*\(\*[^)]*\*\)', '', t.group(1))).strip()      # "- **uvāsoṣāḥ**" -> uvāsoṣāḥ
        if rk and m and s and 0 < ref_count(m, s) < rk:                           # verses the edition prints after a sūkta under a further number (Pariśiṣṭa): not a Ṛk of the Saṃhitā, so no Ṛk address
            g_ = dict(rk=None, rk_to=None, grp=f'{vol}:{m}.{s}.x{rk}', label=f'RV {m}.{s} · Pariśiṣṭa', gtitle=f'Maṇḍala {m} · Sūkta {s} · supplementary verses (Pariśiṣṭa), printed as Ṛk {rk}')
        elif kind == 'mandala': g_ = dict(grp=f'{vol}:{m}.intro', label=f'Maṇḍala {m} · Vol {vol}', gtitle=f'Maṇḍala {m} · introduction')
        else: g_ = None
        units.append(dict(id=uid, rk_to=to, vol=vol, mandala=m, sukta=s, rk=rk, kind=kind, seq=seq, page=start_page, title=title, en=en, sa=sa,
                          sa_iast=to_iast(sa) if sa else '', kn=kn, state=u.get('state') or '', open_notes=len(u.get('notes') or []),
                          grp=f'{vol}:{m}.{s}.{rk or 0}', label=(f'RV {m}.{s}' + (f'.{rks}' if rk else '')) if m else f'Vol {vol} front matter',
                          gtitle=(f'Maṇḍala {m} · Sūkta {s}' + (f' · Ṛk {rks}' if rk else ' · introduction')) if m else 'Front matter'))
        if g_: units[-1].update(g_)
        if kind == 'pratipada':
            n = 0; rk = units[-1]['rk']
            for line in flat(en_items, 'text'):
                w = WORD.match(NOTE.sub('', line).strip())
                if w: n += 1; words.append(dict(unit_id=uid, vol=vol, mandala=m, sukta=s, rk=rk, n=n, word=w.group(1), iast=w.group(2), meaning=w.group(3).strip()))
            if not n:
                for line in flat(en_items, 'text'):
                    for w in RUNIN.finditer(NOTE.sub('', line).strip()):
                        if w.group(3).strip(): n += 1; words.append(dict(unit_id=uid, vol=vol, mandala=m, sukta=s, rk=rk, n=n, word=w.group(1).strip(), iast=w.group(2), meaning=w.group(3).strip(' .।')))
            if not n:                                                            # headwords in bold Devanagari (Vols 2-8); the transliteration is made here where the file gives none
                for line in flat(en_items, 'text'):
                    for w in BOLDW.finditer(NOTE.sub('', line).strip()):
                        mg = w.group(3).strip(' |;"“”')
                        if mg: n += 1; words.append(dict(unit_id=uid, vol=vol, mandala=m, sukta=s, rk=rk, n=n, word=w.group(1).strip(' ()'), iast=(w.group(2) or to_iast(w.group(1).strip(' ()'))).strip(' ()'), meaning=mg))
            if not n:                                                            # headwords in Latin letters only (Vols 4, 5, 7-10): the column `word` stays empty, nothing is typed
                for line in flat(en_items, 'text'):
                    if DEVA.search(line) or len(LATW.findall(line)) < 3: continue
                    for w in LATW.finditer(PGMARK.sub('', NOTE.sub('', line).strip())):
                        mg = w.group(2).strip(' |;"“”')
                        if mg: n += 1; words.append(dict(unit_id=uid, vol=vol, mandala=m, sukta=s, rk=rk, n=n, word='', iast=w.group(1).strip(), meaning=mg))
    return units, words

ORDW = {w: i + 1 for i, w in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth Thirteenth Fourteenth Fifteenth Sixteenth Seventeenth Eighteenth Nineteenth Twentieth'.split())}
def prose_rows(vol, sticky=False):
    """A volume that is not cut into units (Vol 1: the Introduction and Sāyaṇa's Bhāṣya-bhūmikā are chapters of prose) is read from its cleaned
    English file publish/work/volN_clean.md, by its headings: one unit per paragraph, quotation or table, grouped by the smallest heading above it.
    The page of the Kannada edition comes from the page marks; a sūkta's Maṇḍala.Sūkta(.Ṛk) from the heading where it says so.
    -> (units, contents rows made from the headings)"""
    path = os.path.join(ROOT, 'publish', 'work', f'vol{vol}_clean.md')
    if not os.path.exists(path): path = vol_paths(vol)['en']                    # no cleaned file: the English file itself, by its own headings
    L = open(path, encoding='utf8').read().split('\n')
    rng = volume_range(vol); M1 = rng[0][0] if len({x[0] for x in rng}) == 1 else None      # sticky (an old volume read beside its units): a heading that names
    # the sūkta or the Ṛk ("Sūkta 21, Rik 2", "Rik 52.3", "The Third Mantra", "Ṛk 12") sets the address, and it holds until another is named
    units, contents = [], []; page = None; part = chapter = ''; stack = {}; m = s = rk = None; g = 0; n = 0; skip = False; gtitle = 'Front matter'
    def add(kind, en, sa=''):
        nonlocal n
        en = NOTE.sub('', en).strip(); sa = sa.strip()
        if not (en or sa): return
        n += 1
        units.append(dict(id=f'{vol}.g{g:04d}.{n:05d}', rk_to=None, vol=vol, mandala=m, sukta=s, rk=rk, kind=kind, seq=n, page=page, title='', en=en, sa=sa, sa_iast=to_iast(sa) if sa else '',
                          kn='', state='', open_notes=0, grp=f'{vol}:g{g}', gtitle=gtitle,
                          label=(f'RV {m}.{s}' + (f'.{rk}' if rk else '') + f' · Vol {vol}') if m else f'Vol {vol}' + (f' · {chapter.split(" — ")[0].split(". ")[0]}' if chapter else '')))
    i = 0
    while i < len(L):
        l = L[i]
        pm = re.match(r'<div class="pgmark">original p\. (\S+?)</div>', l.strip())
        if pm: page = int(pm.group(1)) if pm.group(1).isdigit() else pm.group(1); i += 1; continue
        if l.startswith('<div') or l.startswith('</div'): i += 1; continue
        h = re.match(r'^(#{1,6})\s+(.*?)\s*(?:\{[^}]*\})?\s*$', l)
        if h:
            lvl, t = len(h.group(1)), re.sub(r'[*_`]', '', h.group(2)).strip(); g += 1
            pg = re.match(r'(?:Printed p\.|Page)\s*(\d+)', t)
            if pg and page != int(pg.group(1)): page = int(pg.group(1))
            if sticky:
                if lvl == 1: part, chapter, stack = t, '', {}
                elif lvl == 2: chapter, stack = t, {}; skip = 'Table of Contents' in t
                else: stack = {k: v for k, v in stack.items() if k < lvl}; stack[lvl] = t
                a = re.search(r'S[ūŪ]KTA\s+(\d+)', t, re.I); r_ = re.search(r'\b(?:Rik|Ṛk)\s+(?:(\d+)\.)?(\d+)', t); o = re.search(r'\b(' + '|'.join(ORDW) + r')\s+Mantra\b', t)
                if r_ and r_.group(1): a = None; s_new = int(r_.group(1))
                else: s_new = int(a.group(1)) if a else None
                if s_new and M1 and s_new != s and any(m_ == M1 and lo <= s_new <= (hi or 10 ** 6) for m_, lo, hi in rng): m, s, rk = M1, s_new, None
                if s and (r_ or o): rk = int(r_.group(2)) if r_ else ORDW[o.group(1)]
            elif lvl == 1: part, chapter, stack = t, '', {}; m = s = rk = None
            elif lvl == 2:
                chapter, stack = t, {}; rk = None; skip = 'Table of Contents' in t
                a = re.search(r'\(Ṛgveda (\d+)\.(\d+)\)', t); m, s = (int(a.group(1)), int(a.group(2))) if a else (None, None)
            else:
                stack = {k: v for k, v in stack.items() if k < lvl}; stack[lvl] = t
                o = re.search(r'\b(' + '|'.join(ORDW) + r')\b.*\bMantra\b', t) if s else None
                if lvl == 3: rk = ORDW[o.group(1)] if o else None
            gtitle = ' › '.join([x for x in [chapter] + [stack[k] for k in sorted(stack)] if x]) or part or 'Front matter'
            if not skip and lvl <= 3: contents.append(dict(vol=vol, sukta=None, kind='heading' if lvl == 1 else ('sukta' if lvl == 2 else 'item'), title=t, page=page, grp=f'{vol}:g{g}'))
            i += 1; continue
        if not l.strip(): i += 1; continue
        j = i
        while j < len(L) and L[j].strip() and not L[j].startswith('#') and not L[j].startswith('<div'): j += 1
        blk = L[i:j]; i = j
        if skip: continue
        if all(x.startswith('>') for x in blk):                                  # a quotation: its Devanagari lines, then transliteration and English
            q = [re.sub(r'^>\s?', '', x) for x in blk]
            add('quote', '\n'.join(x for x in q if x.strip() and not DEVA.search(x)), '\n'.join(x for x in q if DEVA.search(x)))
            while i + 1 < len(L) and not L[i].strip() and L[i + 1].startswith('>'):      # the same quotation goes on after an empty quoted line
                i += 1; j = i
                while j < len(L) and L[j].startswith('>'): j += 1
                q = [re.sub(r'^>\s?', '', x) for x in L[i:j]]; i = j
                u = units[-1]; more_sa = '\n'.join(x for x in q if DEVA.search(x)); more_en = '\n'.join(x for x in q if x.strip() and not DEVA.search(x))
                if more_sa: u['sa'] = (u['sa'] + '\n' + more_sa).strip(); u['sa_iast'] = to_iast(u['sa'])
                if more_en: u['en'] = (u['en'] + '\n' + more_en).strip()
        elif all(x.lstrip().startswith('|') for x in blk): add('table', '\n'.join(blk))
        else: add('prose', ' '.join(x.strip() for x in blk))
    first = {}
    for k, u in enumerate(units): first.setdefault(u['grp'], k)
    gno = lambda grp: int(grp.split(':g')[1]); starts = sorted((gno(grp), k) for grp, k in first.items())
    for c in contents:                                                           # a heading with no text of its own opens at the first text after it
        k = first.get(c['grp']) if c['grp'] in first else next((kk for gg, kk in starts if gg >= gno(c['grp'])), None)
        c['unit'] = units[k]['id'] if k is not None else None
    return units, contents

def kannada_pages(vol):
    """the Kannada text of a volume by page of the edition (<!-- printed N --> marks), for volumes whose units do not carry it"""
    try: t = open(vol_paths(vol)['kn'], encoding='utf8').read()
    except OSError: return []
    parts = re.split(r'<!-- printed (\S+) -->', t)
    return [dict(vol=vol, page=parts[k], kn=parts[k + 1].strip()) for k in range(1, len(parts) - 1, 2) if parts[k + 1].strip()]

def contents_rows(vol):
    """the original's contents, as it stands in the English file (## Table of Contents): heading / sūkta / item rows with the printed page"""
    L = open(vol_paths(vol)['en'], encoding='utf8').read().split('\n')
    try: i = next(k for k, l in enumerate(L) if re.match(r'^##\s+Table of Contents\s*$', l))
    except StopIteration: return []
    conv = lambda t: re.sub(r'⟦([^⟧]*)⟧', lambda m: to_iast(kn2deva(m.group(1))), t)
    rows, sukta = [], None
    for l in L[i + 1:]:
        if re.match(r'^##\s', l) or re.match(r'^### (Printed p\.|Page) \d|^#### Ṛk ', l): break      # the next section (in an older file the text begins without a heading of the second level)
        l = l.strip()
        if not l: continue
        if l.startswith('#'): rows.append(dict(vol=vol, sukta=None, kind='heading', title=conv(l.lstrip('# ').strip()), page=None, unit=None)); sukta = None; continue
        p = re.search(r'\s[—–]\s*pp?\.\s*(\d+)\s*$', l); page = int(p.group(1)) if p else None
        t = l[:p.start()] if p else l
        sk = re.match(r'^\*\*(\d+)\s*[—–]\s*(.*?)\*\*$', t.strip())
        if sk: sukta = int(sk.group(1)); rows.append(dict(vol=vol, sukta=sukta, kind='sukta', title=conv(sk.group(2)), page=page, unit=None))
        else: rows.append(dict(vol=vol, sukta=sukta, kind='item', title=conv(NOTE.sub('', t).strip()), page=page, unit=None))
    return rows

def topic_rows(units):
    """tags of the special-topic notes and sūkta introductions, by the word list rv/topics.tsv (tag, category, pattern on the folded English).
    A first, mechanical tagging: it finds mentions, it does not judge what a note is about."""
    vocab = [(r['tag'], r['category'], re.compile(r['pattern'])) for r in csv.DictReader(open(os.path.join(os.path.dirname(__file__), 'topics.tsv'), encoding='utf8'), delimiter='\t')]
    out = []; sect = collections.OrderedDict()
    for u in units:
        if u['kind'] in ('prose', 'quote', 'table'): sect.setdefault(u['grp'], [u['id'], []])[1].append(u['en']); continue      # a prose section is tagged as a whole, on its first unit
        if u['kind'] not in ('vishesha', 'intro', 'preface', 'mandala'): continue
        sect[u['id']] = [u['id'], [u['en']]]
    for uid, texts in sect.values():
        f = fold(' '.join(texts))
        for tag, cat, rx in vocab:
            n = len(rx.findall(f))
            if n >= (2 if len(f) > 3000 else 1): out.append(dict(unit_id=uid, tag=tag, category=cat, hits=n))            # a long section must name the subject more than once
    return out

def build(vols):
    out = os.path.join(ROOT, 'dataset', 'out'); os.makedirs(out, exist_ok=True)
    units, words, contents, pages, gitems, grefs = [], [], [], [], [], []
    for v in vols:
        if os.path.exists(os.path.join(vol_paths(v)['data'], 'units.jsonl')) and prose_volume(v):
            # chapters of prose with a few sūktas (Vol 1): the prose reader as before, and beside it the Ṛks from the units (verse, Pada, bhāṣya and
            # the Kannada of every part); the English stays in the prose rows, under its headings, so that nothing stands twice
            u, w = volume_rows(v, english=False, rks_only=True); pu, c = prose_rows(v); pages += kannada_pages(v)
            for x in pu: x['seq'] += len(u)
            u += pu
        elif os.path.exists(os.path.join(vol_paths(v)['data'], 'units.jsonl')):
            u, w = volume_rows(v); c = contents_rows(v)
            should = [x for x in u if x['rk'] and x['kind'] in ('pratipada', 'bhavartha')]
            if should and sum(1 for x in should if x['en']) < 0.5 * len(should):      # an old volume: its English file goes by pages and is not laid into the units.
                u, w = volume_rows(v, english=False); pu, pc = prose_rows(v, sticky=True)      # The units give verse, Pada, bhāṣya and the Kannada by Ṛk; the English stands beside them by its own headings
                for x in pu: x['seq'] += len(u)
                u += pu; c = c or pc
        else: u, c = prose_rows(v); w = []; pages += kannada_pages(v)            # no units yet: the cleaned English file by its headings; the Kannada by page
        units += u; words += w; contents += c
        if os.path.exists(os.path.join(vol_paths(v)['data'], 'units.jsonl')):
            gi, gr = grammar.rows(v); gitems += gi; grefs += gr
    topics = topic_rows(units)
    db = os.path.join(out, 'rigveda.sqlite')
    if os.path.exists(db): os.remove(db)
    con = sqlite3.connect(db); c = con.cursor()
    c.executescript('''
      create table units(id text primary key, vol int, mandala int, sukta int, rk int, rk_to int, kind text, seq int, page text, title text, en text, sa text, sa_iast text, kn text, state text, open_notes int, grp text, label text, gtitle text);
      create table words(unit_id text, vol int, mandala int, sukta int, rk int, n int, word text, iast text, meaning text);
      create table contents(vol int, sukta int, kind text, title text, page text, unit text);
      create table pages(vol int, page text, kn text);
      create table grammar(unit_id text, vol int, mandala int, sukta int, rk int, n int, head text, word text, iast text, kn text, en text);
      create table grammar_refs(unit_id text, vol int, mandala int, sukta int, rk int, n int, work text, ref text);
      create index grammar_ref on grammar_refs(work, ref);
      create table topics(unit_id text, tag text, category text, hits int);
      create virtual table search using fts5(id unindexed, kind unindexed, en, sa, kn, key, tokenize='trigram');
      create index units_addr on units(mandala, sukta, rk); create index words_iast on words(iast); create index topics_tag on topics(tag);''')
    c.executemany('insert into units values(:id,:vol,:mandala,:sukta,:rk,:rk_to,:kind,:seq,:page,:title,:en,:sa,:sa_iast,:kn,:state,:open_notes,:grp,:label,:gtitle)', units)
    c.executemany('insert into words values(:unit_id,:vol,:mandala,:sukta,:rk,:n,:word,:iast,:meaning)', words)
    c.executemany('insert into contents values(:vol,:sukta,:kind,:title,:page,:unit)', contents)
    c.executemany('insert into pages values(:vol,:page,:kn)', pages)
    c.executemany('insert into grammar values(:unit_id,:vol,:mandala,:sukta,:rk,:n,:head,:word,:iast,:kn,:en)', gitems)
    c.executemany('insert into grammar_refs values(:unit_id,:vol,:mandala,:sukta,:rk,:n,:work,:ref)', grefs)
    c.executemany('insert into topics values(:unit_id,:tag,:category,:hits)', topics)
    c.executemany('insert into search values(?,?,?,?,?,?)', [(u['id'], u['kind'], u['en'], ACCENTS.sub('', u['sa']), u['kn'], fold(u['en'] + ' ' + u['sa_iast'])) for u in units])
    con.commit(); con.close()
    pages_made = site(out, units, words, contents, topics, vols, gitems, grefs)
    k = collections.Counter(u['kind'] for u in units)
    print(f"dataset: volumes {vols}; units {len(units)} ({', '.join(f'{a} {b}' for a, b in k.most_common())}); words {len(words)}; contents rows {len(contents)}; Kannada pages {len(pages)}; topic tags {len(topics)} on {len({t['unit_id'] for t in topics})} units")
    print(f'wrote dataset/out/rigveda.sqlite ({os.path.getsize(db) // 1024} KB), dataset/out/index.html ({os.path.getsize(os.path.join(out, "index.html")) // 1024} KB) and ' + ', '.join(f'vol{r[0]}.html ({r[6]} KB)' for r in pages_made))

def query(text, limit=10):
    """search from Python or the shell: any script, with or without diacritics.  -> rows (id, kind, snippet)"""
    q = text
    if re.search('[ಀ-೿]', q): q = kn2deva(q)
    if re.search('[ऀ-ॿ]', q): q = to_iast(q)
    key = ' '.join('"%s"' % w for w in re.findall(r'\w{3,}', fold(q)))        # parts of words match too (trigram index): 'savitur' finds tatsaviturvareṇyaṃ
    con = sqlite3.connect(os.path.join(ROOT, 'dataset', 'out', 'rigveda.sqlite'))
    return con.execute("select id, kind, snippet(search, 5, '[', ']', ' … ', 12) from search where key match ? order by rank limit ?", (key, limit)).fetchall()

def site(out, units, words, contents, topics, vols, gitems=(), grefs=()):
    """the pages: one self-contained page per volume (dataset/out/volN.html: its data as compact arrays, the reader and the search inside the
    volume; no server, no network) and index.html, a light list of the volumes with their counts"""
    tags = collections.defaultdict(list)
    for t in topics: tags[t['unit_id']].append(t['tag'])
    tpl = open(os.path.join(os.path.dirname(__file__), 'dataset_site.html'), encoding='utf8').read(); rows = []
    rbyk = collections.defaultdict(list)
    for r in grefs: rbyk[(r['unit_id'], r['n'])].append(r)
    for old in os.listdir(out):
        if re.fullmatch(r'vol\d+\.html', old): os.remove(os.path.join(out, old))
    for v in vols:
        U = [u for u in units if u['vol'] == v]; ids = {u['id'] for u in U}; W = [w for w in words if w['vol'] == v]; C = [r for r in contents if r['vol'] == v]
        data = dict(vols=[v], all=vols,
                    units=[[u['id'], u['mandala'], u['sukta'], u['rk'], u['kind'], u['page'], u['title'], u['en'], u['sa'], tags.get(u['id'], []), u['grp'], u['label'], u['gtitle']] for u in U],
                    words=[[w['unit_id'], w['word'], w['iast'], w['meaning']] for w in W],
                    grammar=[[g['unit_id'], g['n'], g['word'], g['iast'], g['kn'], g['en'], [r['work'] + ' ' + r['ref'] for r in rbyk.get((g['unit_id'], g['n']), [])]] for g in gitems if g['vol'] == v],
                    contents=[[r['vol'], r['sukta'], r['kind'], r['title'], r['page'], r.get('unit')] for r in C],
                    cats={t['tag']: t['category'] for t in topics if t['unit_id'] in ids})
        page = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
        open(os.path.join(out, f'vol{v}.html'), 'w', encoding='utf8').write(page)
        rks = set()
        for u in U:
            if u['rk']: rks.update((u['mandala'], u['sukta'], r) for r in range(u['rk'], (u.get('rk_to') or u['rk']) + 1))
        sk = sorted({(u['mandala'], u['sukta']) for u in U if u['sukta']})
        rng = ''
        if sk:
            by = collections.OrderedDict()
            for m_, s_ in sk: by.setdefault(m_, []).append(s_)
            rng = ' · '.join(f'Maṇḍala {m_}, Sūkta' + (f's {x[0]}–{x[-1]}' if len(x) > 1 else f' {x[0]}') for m_, x in by.items())
        rows.append((v, rng or 'Introduction and chapters of prose', len(sk), len(rks), len(U), len(W), os.path.getsize(os.path.join(out, f'vol{v}.html')) // 1024))
    tr = ''.join(f'<tr><td><a href="vol{v}.html">Volume {v}</a></td><td>{html.escape(r)}</td><td class="n">{a or ""}</td><td class="n">{b or ""}</td><td class="n">{c}</td><td class="n">{d or ""}</td></tr>' for v, r, a, b, c, d, kb in rows)
    tot = f'<tr class="tot"><td>All</td><td>{len(rows)} volumes</td><td class="n">{sum(r[2] for r in rows)}</td><td class="n">{sum(r[3] for r in rows)}</td><td class="n">{sum(r[4] for r in rows)}</td><td class="n">{sum(r[5] for r in rows)}</td></tr>'
    ix = open(os.path.join(os.path.dirname(__file__), 'dataset_index.html'), encoding='utf8').read().replace('<!--ROWS-->', tr + tot)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(ix)
    return rows

def volume_range(vol):
    """the sūktas a volume covers, from the range line of its pubcfg.json ("Maṇḍala 5 · Sūktas 9–62", "Maṇḍala 1 · Sūkta 184 – Maṇḍala 2 · Sūkta 23")
    -> [(maṇḍala, first, last)]; last None = to the end of the Maṇḍala"""
    try: line = json.load(open(os.path.join(vol_paths(vol)['dir'], 'pubcfg.json'), encoding='utf8')).get('range_line') or ''
    except OSError: return []
    out = []
    for m in re.finditer(r'Maṇḍala (\d+) · Sūktas? (\d+)(?:–(\d+))?(?=(\s*–\s*Maṇḍala)?)', line):
        a = int(m.group(2)); out.append([int(m.group(1)), a, int(m.group(3)) if m.group(3) else (None if m.group(4) else a)])
    if len(out) == 2 and out[0][2] is None: out[1] = [out[1][0], 1, out[1][1]]      # "… Sūkta 184 – Maṇḍala 2 · Sūkta 23": from the one to the other
    return [tuple(x) for x in out]

PARTS = ['samhita', 'pada', 'bhashya', 'pratipada', 'bhavartha']
def check(vols):
    """`rv dataset-check N …` (after `rv dataset`): each volume in the database against the reference text and its own units; prints the row of
    docs/DATASET_STATUS.md and the lists behind it"""
    con = sqlite3.connect(os.path.join(ROOT, 'dataset', 'out', 'rigveda.sqlite')); q = lambda sql, *a: con.execute(sql, a).fetchall()
    for v in vols:
        n_units = q('select count(*) from units where vol=?', v)[0][0]
        if not n_units: print(f'Vol {v}: not in the database'); continue
        rng = volume_range(v); ref = read_reference(sorted({m for m, a, b in rng})) if rng else {}
        exp = sorted(k for k in ref if any(k[0] == m and k[1] >= a and (b is None or k[1] <= b) for m, a, b in rng))
        have = collections.defaultdict(set)                                    # Ṛk -> kinds that have text
        prose = not q("select 1 from units where vol=? and kind in ('samhita','pratipada') limit 1", v); at_prose = set()
        for m, s, rk, to, kind, en, sa, kn in q('select mandala,sukta,rk,rk_to,kind,en,sa,kn from units where vol=? and rk is not null and rk>0 and mandala is not null and sukta is not null', v):
            if not prose and kind in ('prose', 'quote', 'table'): at_prose.add((m, s, rk)); continue      # English beside the units, by its own headings
            for r in range(rk, (to or rk) + 1): have[(m, s, r)].add(kind); have[(m, s, r)].update({kind + ':en'} if en else ())
        found = sorted(have); missing = [k for k in exp if k not in have]; extra = [k for k in found if k not in set(exp)]
        f = lambda ks: ', '.join(f'{m}.{s}.{r}' for m, s, r in ks[:60]) + (f' … ({len(ks)})' if len(ks) > 60 else '')
        print(f'\n== Vol {v}: {"prose reader (cleaned English file by headings)" if prose else "units"}; range {rng}')
        print(f'Ṛks: expected {len(exp)} (reference), found {len(found)}; missing {len(missing)}' + (': ' + f(missing) if missing else '') + f'; extra {len(extra)}' + (': ' + f(extra) if extra else ''))
        lack = {}
        if not prose:
            for kind in PARTS: lack[kind] = [k for k in found if kind not in have[k]]
            for kind in ('pratipada', 'bhavartha'): lack[kind + ' in English'] = [k for k in found if kind in have[k] and kind + ':en' not in have[k]]
            lack['summary of the bhāṣya'] = [k for k in found if 'summary' not in have[k]]
            for kind, ks in lack.items(): print(f'  Ṛks without {kind}: {len(ks)}' + (f' ({100 - 100 * len(ks) / max(1, len(found)):.1f}% have it)' if ks else '') + (': ' + f(ks) if ks else ''))
        should = q("select count(*), sum(en<>'') from units where vol=? and kind not in ('samhita','pada','bhashya','english','prose','quote','table') and (kn<>'' or en<>'')", v)[0] if not prose else q("select count(*), sum(en<>'') from units where vol=? and (kn<>'' or en<>'')", v)[0]
        hybrid = not prose and bool(q("select 1 from units where vol=? and kind='prose' and id like '%.g%' limit 1", v))
        if hybrid: print(f'English not laid into the units (the English file goes by pages): it is in beside them at prose level, {q("select count(*) from units where vol=? and kind in (chr(112)||chr(114)||chr(111)||chr(115)||chr(101),chr(113)||chr(117)||chr(111)||chr(116)||chr(101),chr(116)||chr(97)||chr(98)||chr(108)||chr(101))".replace("chr(112)||chr(114)||chr(111)||chr(115)||chr(101)", "\'prose\'").replace("chr(113)||chr(117)||chr(111)||chr(116)||chr(101)", "\'quote\'").replace("chr(116)||chr(97)||chr(98)||chr(108)||chr(101)", "\'table\'"), v)[0][0]} rows; a heading names the Ṛk for {len(at_prose & set(found))} of the {len(found)} Ṛks found')
        npl = q("select count(*), count(distinct grp) from units where vol=? and kind='prose' and id like '%.unplaced%'", v)[0]
        if npl[0]: print(f'English not placed at Ṛk level (prose level, units of kind unplaced): {npl[0]} paragraphs in {npl[1]} stretches')
        nw = q('select count(*) from words where vol=?', v)[0][0]; nc = q('select count(*) from contents where vol=?', v)[0][0]
        notes = q('select sum(open_notes) from units where vol=?', v)[0][0] or 0
        print(f'units {n_units}; units that should have English {should[0]}, with English {should[1] or 0}; words {nw}; contents rows {nc}; open notes {notes}')
        gu = q("select count(*) from units where vol=? and kind='grammar' and rk is not null and kn<>''", v)[0][0]
        gi = q('select count(*), sum(en<>\'\'), sum(head<>\'\') from grammar where vol=?', v)[0]; gru = q('select count(distinct unit_id) from grammar where vol=?', v)[0][0]; gr = q('select count(*) from grammar_refs where vol=?', v)[0][0]
        if gu or gi[0]: print(f'grammar: units with Kannada {gu}, units with items {gru}; items {gi[0]} (with a verse headword {gi[2] or 0}, with English {gi[1] or 0}); references to the grammarians {gr}')
        # the search: a word of the volume typed in Latin, Devanagari and Kannada must find a unit of the volume
        w = q("select iast, word from words where vol=? and length(iast)>=6 and word<>'' order by n desc, unit_id limit 1", v)
        if not w:
            sa = q("select sa from units where vol=? and sa<>'' limit 1", v); dv = max(re.findall('[ऀ-ॿ]{5,}', ACCENTS.sub('', sa[0][0])), key=len, default='') if sa else ''
            w = [(to_iast(dv), dv)] if dv else []
        ok = []
        if w:
            lat, dv = fold(w[0][0]), ACCENTS.sub('', w[0][1])
            for name, text in (('Latin', lat), ('Devanagari', dv), ('Kannada', deva2kn(dv))):
                hits = [r for r in query(text, 2000) if r[0].startswith(f'{v}.')]; ok.append(f'{name} "{text}" {len(hits)}')
        print('search: ' + ('; '.join(ok) if ok else 'no word to try'))
        pct = min([100 - 100 * len(lack[k]) / max(1, len(found)) for k in PARTS + ['pratipada in English', 'bhavartha in English'] if k in lack] or [0])
        state = 'prose only' if prose else ('finished' if not missing and not extra and pct >= 95 else 'partial')
        print(f'ROW | {v} | {"prose" if prose else "units + prose" if hybrid else "units"} | {len(exp)} / {len(found)} | {n_units} | {should[1] or 0} of {should[0]} | {nw} | {nc} | {notes} | {state} |')
