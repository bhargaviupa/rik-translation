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
                          sa_iast=to_iast(sa) if sa else '', kn=kn, state=u.get('state') or '', open_notes=len(u.get('notes') or [])))
        if kind == 'pratipada':
            n = 0
            for line in flat(en_items, 'text'):
                w = WORD.match(NOTE.sub('', line).strip())
                if w: n += 1; words.append(dict(unit_id=u['id'], vol=vol, mandala=m, sukta=s, rk=rk, n=n, word=w.group(1), iast=w.group(2), meaning=w.group(3).strip()))
    return units, words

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
        if l.startswith('#'): rows.append(dict(vol=vol, sukta=None, kind='heading', title=conv(l.lstrip('# ').strip()), page=None)); sukta = None; continue
        p = re.search(r'\s[—–]\s*pp?\.\s*(\d+)\s*$', l); page = int(p.group(1)) if p else None
        t = l[:p.start()] if p else l
        sk = re.match(r'^\*\*(\d+)\s*[—–]\s*(.*?)\*\*$', t.strip())
        if sk: sukta = int(sk.group(1)); rows.append(dict(vol=vol, sukta=sukta, kind='sukta', title=conv(sk.group(2)), page=page))
        else: rows.append(dict(vol=vol, sukta=sukta, kind='item', title=conv(NOTE.sub('', t).strip()), page=page))
    return rows

def topic_rows(units):
    """tags of the special-topic notes and sūkta introductions, by the word list rv/topics.tsv (tag, category, pattern on the folded English).
    A first, mechanical tagging: it finds mentions, it does not judge what a note is about."""
    vocab = [(r['tag'], r['category'], re.compile(r['pattern'])) for r in csv.DictReader(open(os.path.join(os.path.dirname(__file__), 'topics.tsv'), encoding='utf8'), delimiter='\t')]
    out = []
    for u in units:
        if u['kind'] not in ('vishesha', 'intro', 'preface'): continue
        f = fold(u['en'])
        for tag, cat, rx in vocab:
            n = len(rx.findall(f))
            if n: out.append(dict(unit_id=u['id'], tag=tag, category=cat, hits=n))
    return out

def build(vols):
    out = os.path.join(ROOT, 'dataset', 'out'); os.makedirs(out, exist_ok=True)
    units, words, contents = [], [], []
    for v in vols:
        u, w = volume_rows(v); units += u; words += w; contents += contents_rows(v)
    topics = topic_rows(units)
    db = os.path.join(out, 'rigveda.sqlite')
    if os.path.exists(db): os.remove(db)
    con = sqlite3.connect(db); c = con.cursor()
    c.executescript('''
      create table units(id text primary key, vol int, mandala int, sukta int, rk int, kind text, seq int, page text, title text, en text, sa text, sa_iast text, kn text, state text, open_notes int);
      create table words(unit_id text, vol int, mandala int, sukta int, rk int, n int, word text, iast text, meaning text);
      create table contents(vol int, sukta int, kind text, title text, page int);
      create table topics(unit_id text, tag text, category text, hits int);
      create virtual table search using fts5(id unindexed, kind unindexed, en, sa, kn, key, tokenize='trigram');
      create index units_addr on units(mandala, sukta, rk); create index words_iast on words(iast); create index topics_tag on topics(tag);''')
    c.executemany('insert into units values(:id,:vol,:mandala,:sukta,:rk,:kind,:seq,:page,:title,:en,:sa,:sa_iast,:kn,:state,:open_notes)', units)
    c.executemany('insert into words values(:unit_id,:vol,:mandala,:sukta,:rk,:n,:word,:iast,:meaning)', words)
    c.executemany('insert into contents values(:vol,:sukta,:kind,:title,:page)', contents)
    c.executemany('insert into topics values(:unit_id,:tag,:category,:hits)', topics)
    c.executemany('insert into search values(?,?,?,?,?,?)', [(u['id'], u['kind'], u['en'], ACCENTS.sub('', u['sa']), u['kn'], fold(u['en'] + ' ' + u['sa_iast'])) for u in units])
    con.commit(); con.close()
    site(out, units, words, contents, topics, vols)
    k = collections.Counter(u['kind'] for u in units)
    print(f"dataset: volumes {vols}; units {len(units)} ({', '.join(f'{a} {b}' for a, b in k.most_common())}); words {len(words)}; contents rows {len(contents)}; topic tags {len(topics)} on {len({t['unit_id'] for t in topics})} units")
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
                units=[[u['id'], u['mandala'], u['sukta'], u['rk'], u['kind'], u['page'], u['title'], u['en'], u['sa'], tags.get(u['id'], [])] for u in units],
                words=[[w['unit_id'], w['word'], w['iast'], w['meaning']] for w in words],
                contents=[[r['vol'], r['sukta'], r['kind'], r['title'], r['page']] for r in contents],
                cats={t['tag']: t['category'] for t in topics})
    tpl = open(os.path.join(os.path.dirname(__file__), 'dataset_site.html'), encoding='utf8').read()
    page = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)
