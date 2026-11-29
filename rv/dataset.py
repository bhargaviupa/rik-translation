"""`rv dataset VOL [VOL …]`: the searchable dataset of the volumes (pilot, Nov 29 2026; docs/DATASET.md).

Made from each volume's units (volN/data/units.jsonl, DESIGN §3) and the "Table of Contents" section of its English file; nothing is typed and no
volume file is changed.  Writes (generated, not committed):
  dataset/out/rigveda.sqlite   tables units, words, contents, topics + full-text search (FTS5) that ignores script and diacritics
  dataset/out/index.html       one self-contained page: search, read a Ṛk with all its parts, browse topics and the original's contents
Every row carries the standard address Maṇḍala.Sūkta.Ṛk and the page of the Kannada edition, so that other people's data can be joined to it.
Layers stay apart (sa = Sanskrit, kn = the edition's Kannada, en = our English), because their sources and licences differ."""
import re, os, csv, json, sqlite3, unicodedata, collections, html
from .common import *

ACCENTS = re.compile('[॒॑᳐-᳿꣠-ꣿ]')          # Vedic accent marks: taken out before a search key is made
KIND_ORDER = ['preface', 'intro', 'samhita', 'pada', 'bhashya', 'summary', 'pratipada', 'bhavartha', 'english', 'vishesha', 'grammar', 'loose']
NOTE = re.compile(r'\s*(?:⟨NOTE(?::\d+)?⟩|\*\*NOTE\*\*(?:\{[^}]*\})?)')      # the mark of an open question: it never goes into the dataset's text
WORD = re.compile(r'^-\s*(.+?)\s*\(\*(.+?)\*\)\s*[—–-]+\s*(.+)$')        # a line of the word meanings: - देव (*deva*)—meaning

def fold(s):
    """the search key: Latin letters without diacritics, lower case (Savitṛ, savitr and सवितृ meet in 'savitr')"""
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if not unicodedata.combining(c)).lower()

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

def volume_rows(vol):
    """-> (units, words) as lists of dicts, in the order of the book"""
    path = os.path.join(vol_paths(vol)['data'], 'units.jsonl')
    U = [json.loads(l) for l in open(path, encoding='utf8')]
    units, words, page, seq = [], [], None, 0
    for u in U:
        start_page = page
        for it in u.get('kn') or []:
            if it[0] == 'page':
                if start_page is None or not any(x[0] in ('text', 'block') for x in (u.get('kn') or [])[:(u.get('kn') or []).index(it)]): start_page = it[1]
                page = it[1]
        kind = u['kind']; m, s, rk = u.get('m'), u.get('s'), u.get('rk')
        en_items = u.get('en') or []
        en = NOTE.sub('', '\n'.join(flat(en_items, 'text'))).strip()
        kn = '\n'.join(flat(u.get('kn'), 'text')).strip()
        if kind == 'samhita' and u.get('ref'): sa = list(u['ref'])
        else:
            blk = u.get('kn_corrected') or flat(u.get('kn'), 'block')
            sa = to_deva(blk) if blk else flat(en_items, 'block')            # an introduction keeps Sāyaṇa's lines among its English items, already in Devanagari
        sa = '\n'.join(sa).strip()
        if not (en or kn or sa): continue
        seq += 1
        title = ''
        if kind == 'vishesha' and en:                                            # a special-topic note opens with the word it discusses: "Indra—The commentator …"
            t = re.match(r'^\s*(.{2,60}?)\s*[—–]\s*\S', en)
            if t and '.' not in t.group(1): title = re.sub(r'\s*\(\*[^)]*\*\)', '', t.group(1)).strip()
        units.append(dict(id=u['id'], vol=vol, mandala=m, sukta=s, rk=rk, kind=kind, seq=seq, page=start_page, title=title, en=en, sa=sa,
                          sa_iast=to_iast(sa) if sa else '', kn=kn, state=u.get('state') or '', open_notes=len(u.get('notes') or []),
                          grp=f'{vol}:{m}.{s}.{rk or 0}', label=(f'RV {m}.{s}' + (f'.{rk}' if rk else '')) if m else f'Vol {vol} front matter',
                          gtitle=(f'Maṇḍala {m} · Sūkta {s}' + (f' · Ṛk {rk}' if rk else ' · introduction')) if m else 'Front matter'))
        if kind == 'pratipada':
            n = 0
            for line in flat(en_items, 'text'):
                w = WORD.match(NOTE.sub('', line).strip())
                if w: n += 1; words.append(dict(unit_id=u['id'], vol=vol, mandala=m, sukta=s, rk=rk, n=n, word=w.group(1), iast=w.group(2), meaning=w.group(3).strip()))
    return units, words

ORDW = {w: i + 1 for i, w in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.split())}
def prose_rows(vol):
    """A volume that is not cut into units (Vol 1: the Introduction and Sāyaṇa's Bhāṣya-bhūmikā are chapters of prose) is read from its cleaned
    English file publish/work/volN_clean.md, by its headings: one unit per paragraph, quotation or table, grouped by the smallest heading above it.
    The page of the Kannada edition comes from the page marks; a sūkta's Maṇḍala.Sūkta(.Ṛk) from the heading where it says so.
    -> (units, contents rows made from the headings)"""
    L = open(os.path.join(ROOT, 'publish', 'work', f'vol{vol}_clean.md'), encoding='utf8').read().split('\n')
    units, contents = [], []; page = None; part = chapter = ''; stack = {}; m = s = rk = None; g = 0; n = 0; skip = False; gtitle = 'Front matter'
    def add(kind, en, sa=''):
        nonlocal n
        en = NOTE.sub('', en).strip(); sa = sa.strip()
        if not (en or sa): return
        n += 1
        units.append(dict(id=f'{vol}.g{g:04d}.{n:05d}', vol=vol, mandala=m, sukta=s, rk=rk, kind=kind, seq=n, page=page, title='', en=en, sa=sa, sa_iast=to_iast(sa) if sa else '',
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
            if lvl == 1: part, chapter, stack = t, '', {}; m = s = rk = None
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
        if re.match(r'^##\s', l): break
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
        if u['kind'] not in ('vishesha', 'intro', 'preface'): continue
        sect[u['id']] = [u['id'], [u['en']]]
    for uid, texts in sect.values():
        f = fold(' '.join(texts))
        for tag, cat, rx in vocab:
            n = len(rx.findall(f))
            if n >= (2 if len(f) > 3000 else 1): out.append(dict(unit_id=uid, tag=tag, category=cat, hits=n))            # a long section must name the subject more than once
    return out

def build(vols):
    out = os.path.join(ROOT, 'dataset', 'out'); os.makedirs(out, exist_ok=True)
    units, words, contents, pages = [], [], [], []
    for v in vols:
        if os.path.exists(os.path.join(vol_paths(v)['data'], 'units.jsonl')): u, w = volume_rows(v); c = contents_rows(v)
        else: u, c = prose_rows(v); w = []; pages += kannada_pages(v)            # no units yet: the cleaned English file by its headings; the Kannada by page
        units += u; words += w; contents += c
    topics = topic_rows(units)
    db = os.path.join(out, 'rigveda.sqlite')
    if os.path.exists(db): os.remove(db)
    con = sqlite3.connect(db); c = con.cursor()
    c.executescript('''
      create table units(id text primary key, vol int, mandala int, sukta int, rk int, kind text, seq int, page text, title text, en text, sa text, sa_iast text, kn text, state text, open_notes int, grp text, label text, gtitle text);
      create table words(unit_id text, vol int, mandala int, sukta int, rk int, n int, word text, iast text, meaning text);
      create table contents(vol int, sukta int, kind text, title text, page text, unit text);
      create table pages(vol int, page text, kn text);
      create table topics(unit_id text, tag text, category text, hits int);
      create virtual table search using fts5(id unindexed, kind unindexed, en, sa, kn, key, tokenize='trigram');
      create index units_addr on units(mandala, sukta, rk); create index words_iast on words(iast); create index topics_tag on topics(tag);''')
    c.executemany('insert into units values(:id,:vol,:mandala,:sukta,:rk,:kind,:seq,:page,:title,:en,:sa,:sa_iast,:kn,:state,:open_notes,:grp,:label,:gtitle)', units)
    c.executemany('insert into words values(:unit_id,:vol,:mandala,:sukta,:rk,:n,:word,:iast,:meaning)', words)
    c.executemany('insert into contents values(:vol,:sukta,:kind,:title,:page,:unit)', contents)
    c.executemany('insert into pages values(:vol,:page,:kn)', pages)
    c.executemany('insert into topics values(:unit_id,:tag,:category,:hits)', topics)
    c.executemany('insert into search values(?,?,?,?,?,?)', [(u['id'], u['kind'], u['en'], ACCENTS.sub('', u['sa']), u['kn'], fold(u['en'] + ' ' + u['sa_iast'])) for u in units])
    con.commit(); con.close()
    site(out, units, words, contents, topics, vols)
    k = collections.Counter(u['kind'] for u in units)
    print(f"dataset: volumes {vols}; units {len(units)} ({', '.join(f'{a} {b}' for a, b in k.most_common())}); words {len(words)}; contents rows {len(contents)}; Kannada pages {len(pages)}; topic tags {len(topics)} on {len({t['unit_id'] for t in topics})} units")
    print(f'wrote dataset/out/rigveda.sqlite ({os.path.getsize(db) // 1024} KB), dataset/out/index.html ({os.path.getsize(os.path.join(out, "index.html")) // 1024} KB)')

def query(text, limit=10):
    """search from Python or the shell: any script, with or without diacritics.  -> rows (id, kind, snippet)"""
    q = text
    if re.search('[ಀ-೿]', q): q = kn2deva(q)
    if re.search('[ऀ-ॿ]', q): q = to_iast(q)
    key = ' '.join('"%s"' % w for w in re.findall(r'\w{3,}', fold(q)))        # parts of words match too (trigram index): 'savitur' finds tatsaviturvareṇyaṃ
    con = sqlite3.connect(os.path.join(ROOT, 'dataset', 'out', 'rigveda.sqlite'))
    return con.execute("select id, kind, snippet(search, 5, '[', ']', ' … ', 12) from search where key match ? order by rank limit ?", (key, limit)).fetchall()

def site(out, units, words, contents, topics, vols):
    """the page: the data as compact arrays inside one HTML file (no server, no network)"""
    tags = collections.defaultdict(list)
    for t in topics: tags[t['unit_id']].append(t['tag'])
    data = dict(vols=vols,
                units=[[u['id'], u['mandala'], u['sukta'], u['rk'], u['kind'], u['page'], u['title'], u['en'], u['sa'], tags.get(u['id'], []), u['grp'], u['label'], u['gtitle']] for u in units],
                words=[[w['unit_id'], w['word'], w['iast'], w['meaning']] for w in words],
                contents=[[r['vol'], r['sukta'], r['kind'], r['title'], r['page'], r.get('unit')] for r in contents],
                cats={t['tag']: t['category'] for t in topics})
    tpl = open(os.path.join(os.path.dirname(__file__), 'dataset_site.html'), encoding='utf8').read()
    page = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)
