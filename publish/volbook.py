#!/usr/bin/env python3
"""Generic print build for the volumes translated from the supplied machine-read text (Vol 15 onwards).

  python3 publish/volbook.py N [eng|kan] [--html-only] [--wikisource] [--without printed_en,grammar | kan:printed_en | eng:gist]
  (content choice: elements are named in publish/tools/elements.py; pubcfg.json "without" sets the default for a volume; nothing in the .md files changes)

Reads volN/pubcfg.json and writes the review copies volN/review/<out>_Eng.pdf / <out>_Kan.pdf (publish/out/ is for releases only; the .html build step stays there, not kept).  Nothing in the volume's .md files is changed.

Per-volume inputs (see vol15/pubcfg.json):
  * front-matter page images from the user's scan PDF:  publish/tools/frontmatter/fm_extract.py UPLOAD.pdf --vol N --roles cover,title,...
    (roles are named in pubcfg 'front': cover, title, portrait, permission, board, preface[...])
  * the printed contents, parsed from the supplied md:  publish/tools/frontmatter/contents_parse.py  (+ optional fixes file)
  * the English translation md and the Kannada text md of the volume

Front matter (the Vol 1 pattern, aligned to the volume's own scans):
  English PDF: cover scan | typeset title page | credits | patron portrait scan | permission page scan | board of scholars scan |
               guru portrait | present-day placeholders | printed contents (typeset like the original) | sūkta index | body
  Kannada PDF: cover scan | title page scan | credits | portrait scan | permission scan | board scan | preface scans |
               guru portrait | present-day placeholders | printed contents | body (Kannada text)
Footer of both books (style_footer.css; REQUIREMENTS A4): page number, 'Kannada edition p. N', REVIEW COPY; the English book has no page marks in the body.
English PDF (volN/pubcfg.json: front_en, contents_en, contents_target_overrides): translated board/preface/abbreviations/contents (frontmatter_en.json, contents_en.json), remarks as footnotes, Introduction heading, Om on printed p. 1.
Body conversions done in memory only: missing '## Sūkta N' headings are supplied (pubcfg 'missing_headings'); every leftover
⟦Kannada-script Sanskrit⟧ quotation (also multi-line) is converted to Devanagari + (IAST); every Saṃhitā and Pada block
without an IAST run gets one (plain IAST, no accent signs; bhāṣya blocks stay Devanagari only: user decision, Nov 11 2026).
"""
import re, sys, html, json, pathlib, subprocess
PUB = pathlib.Path(__file__).resolve().parent
ROOT = PUB.parent
sys.path.insert(0, str(ROOT / 'publish' / 'tools' / 'translit'))
sys.path.insert(0, str(ROOT / 'publish' / 'tools' / 'frontmatter'))
from kannada_to_deva import kn2deva
from add_iast import deva_to_iast, process as add_iast_process
import contents_parse

KN = re.compile('[ಀ-೿]')

# ---------------------------------------------------------------- content choice (publish/tools/elements.py; in memory only)
def without(cfg, which):
    """elements left out of the PDF: pubcfg "without": ["printed_en"] or {"kan": [...], "eng": [...]}, plus --without a,b or --without kan:a,b / eng:a,b on the command line"""
    c = cfg.get('without', []); ex = set(c.get(which, []) + c.get('both', []) if isinstance(c, dict) else c)
    for i, a in enumerate(sys.argv):
        if a == '--without' and i + 1 < len(sys.argv):
            for x in sys.argv[i + 1].split(','):
                pre, _, el = x.rpartition(':')
                if not pre or pre == which: ex.add(el)
    return ex

def apply_without(md, cfg, which):
    ex = without(cfg, which)
    if not ex: return md
    sys.path.insert(0, str(ROOT / 'publish' / 'tools')); import elements
    md, rep = elements.drop(md, 'kn' if which == 'kan' else 'en', ex)
    for e, r in [(k, v) for k, v in rep.items() if k != '_long']: print(f'[{which}] left out {e}: {r["sections"]} sections, {r["lines"]} lines (longest section {r["longest"]} lines)')
    for e, st, n in rep.get('_long', [])[:8]: print(f'[{which}] LONG {e} section of {n} lines from md line {st}: check it before using this PDF')
    return md

# ---------------------------------------------------------------- text conversions (in memory)
def convert_inline(md):
    n = [0]
    def rep(m):
        s = m.group(1)
        if not KN.search(s): return m.group(0)
        n[0] += 1
        d = kn2deva(re.sub(r'\s*\n\s*', ' ', s).strip())
        return f'{d} (*{deva_to_iast(d)}*)'
    return re.sub(r'⟦([^⟧]*)⟧', rep, md), n[0]

def add_block_iast(md, labels=('संहितापाठः', 'पदपाठः')):
    """Saṃhitā and Pada blocks without an IAST run get one, in memory only (blocks that already have it are left alone)."""
    before = md.count('\n> *')
    out = '\n'.join(add_iast_process(md.split('\n'), tuple(labels)))
    return out, out.count('\n> *') - before

def add_missing_headings(md, specs):
    out, done = [], set()
    have = set(md.split('\n'))                       # a heading already in the file is never added twice
    for line in md.split('\n'):
        for k, sp in enumerate(specs):
            if k not in done and sp['heading'] not in have and re.match(sp['find'], line):
                done.add(k); out += [sp['heading'], '']
        out.append(line)
    return '\n'.join(out), len(done)

_C = '\u0915-\u0939\u0958-\u095F'
AKSHARA = re.compile('(?:[' + _C + ']\u093C?\u094D)*(?:[' + _C + ']\u093C?|[\u0904-\u0914\u0960\u0961\u093D\u0966-\u096F])[\u093E-\u094C\u0962\u0963]?[\u0900-\u0903]?[\u0951\u0952\u1CD0-\u1CFF\uA8E0-\uA8FF]*|\\S')

def mark_samhita(body):
    """The verse (Saṃhitā) in the traditional look: larger type and a little space after every syllable, so each accent mark sits clearly on its
    own letter (user decision, Nov 11 2026).  Only the HTML/PDF is changed: the first blockquote after a Saṃhitā label gets class "samhita", its
    lines are kept one under the other, and every akṣara is wrapped in <span class="ak"> (a conjunct stays whole).  Styling: style_volbook.css."""
    n = [0]
    def syl(text):
        return ' '.join(''.join(f'<span class="ak">{a}</span>' for a in AKSHARA.findall(w)) for w in text.split(' '))
    def rep(m):
        n[0] += 1
        inner = re.sub(r'(?<!>)\n(?!<)', '<br />\n', m.group(2).strip('\n'))                 # soft line breaks of the verse become real ones
        parts = re.split(r'(<[^>]+>)', inner)
        inner = ''.join(p if p.startswith('<') or not re.search('[\u0900-\u097F]', p) else '\n'.join(syl(x) for x in p.split('\n')) for p in parts)
        return f'{m.group(1)}<blockquote class="samhita">\n{inner}\n</blockquote>'
    body = re.sub(r'(संहितापाठः[^<]*(?:</strong></p>|</h[1-6]>)\s*)<blockquote>(.*?)</blockquote>', rep, body, flags=re.S)
    return body, n[0]

def pandoc_html(md):
    md = re.sub(r'(?<=[^\n])\n(?=#{1,6} )', '\n\n', md)
    md = re.sub(r'(?<=[^\n])\n(?=-{3,}[ \t]*\n)', '\n\n', md)     # '---' straight under a paragraph is a rule here, never a setext heading (Vol 9: a Ṛk's text was turned into an h2 and cut the sūkta)     # pandoc needs a blank line before a heading: a page mark glued to the line above was swallowed (Vol 17: pp. 7, 494, 531, 571, 811 lost from the Kannada PDF)
    r = subprocess.run(['pandoc', '-f', 'markdown-yaml_metadata_block-smart+pipe_tables', '-t', 'html5', '--wrap=none'],
                       input=md, capture_output=True, text=True, check=True)
    return r.stdout

# ---------------------------------------------------------------- front matter
def fm(cfg):
    if not cfg.get('assets') or not (ROOT / cfg['assets'] / 'frontmatter.json').exists(): return {}     # no front-matter scans yet (Vol 17): typeset pages only
    d = json.loads((ROOT / cfg['assets'] / 'frontmatter.json').read_text(encoding='utf8'))
    rel = pathlib.Path(cfg['assets']).relative_to('publish')
    return {p['role']: f'../{rel}/{p["file"]}' for p in d['pages']}

def scan(img, cls='scan', alt=''):
    return f'<section class="{cls}"><img src="{img}" alt="{alt}"></section>'

def contents_html(cfg, marks=None):
    """marks: the page marks of the book (set of ints); a printed contents number that has no mark links to the nearest mark before it (the number shown stays as printed)"""
    c = cfg['contents']
    lines = (ROOT / c.get('source', cfg['supplied_md'])).read_text(encoding='utf-8').split('\n')      # `contents.source`: the user's transcription of the printed contents (volN/contents_src/contents_kn.md), as for the English contents
    fxp = ROOT / c['fixes'] if c.get('fixes') else None
    f = json.loads(fxp.read_text(encoding='utf8')) if fxp and fxp.exists() else {}
    blocks = contents_parse.parse(lines, c.get('start', 'ವಿಷಯಾನುಕ್ರಮಣಿಕೆ'), c.get('end', 'ಸಂಕೇತಾಕ್ಷರಗಳ'), f)
    for b in blocks:
        if b['t'] == 'item' and isinstance(f.get(str(b['src'])), int): b['page'] = f[str(b['src'])]
    h = c['heading']
    import printfix
    rows = []
    for b in blocks:
        t = html.escape(b['text'])
        if b['t'] == 'sukta': rows.append({'no': b['no'], 'html': f'<strong>{t}</strong>'})
        elif b['t'] in ('mandala', 'center'): rows.append({'kind': 'head', 'html': f'<strong>{t}</strong>'})
        else:
            pg = b['page']
            tgt = {str(k): v for k, v in cfg.get('contents_target_overrides', {}).items()}.get(str(b['src']), pg)   # link target only; the printed number is shown
            if marks and tgt and isinstance(tgt, int):
                while tgt > 1 and tgt not in marks: tgt -= 1
                if tgt not in marks: tgt = min(marks)                    # no mark at or before it (a volume whose p. 1 is not in the supplied text): the first page of the book
            rows.append({'html': t, 'page': f'<a href="#p{tgt}">{pg}</a>' if pg else ''})
    out = [f'<section class="pcontents kn"><p class="ph1">{h[0]}</p><p class="ph2">{h[1]}</p><p class="ph3">{h[2]}</p>',
           printfix.contents_table(rows, note='', head=('ಸಂ.', 'ವಿಷಯ', 'ಪುಟ')), '</section>']
    return '\n'.join(out), blocks


# ---------------------------------------------------------------- English front matter (translated pages), footnotes
def fn_html(text):
    """escape text and turn {{fn: ...}} into footnote spans"""
    out, pos = [], 0
    for m in re.finditer(r'\{\{fn:(.*?)\}\}', text, flags=re.S):
        out.append(html.escape(text[pos:m.start()])); out.append(f'<span class="fn">{html.escape(m.group(1).strip())}</span>'); pos = m.end()
    out.append(html.escape(text[pos:]))
    return ''.join(out)

def release_html(cfg):
    """publisher / ISBN / rights lines of the credits page, from publish/release.json (user, Nov 11 2026: decided later, kept out of the volumes);
    an empty field keeps the 'to be supplied' placeholder."""
    try: r = json.loads((PUB / 'release.json').read_text(encoding='utf8'))
    except Exception: r = {}
    L = []
    for k, label in (('publisher', 'Publisher'), ('isbn', 'ISBN'), ('edition_and_printing', 'Edition and printing'), ('rights_statement', 'Rights')):
        if r.get(k): L.append(f'<p><b>{label}:</b> {html.escape(r[k])}</p>')
    todo = [x for x in ('publisher', 'isbn', 'edition_and_printing') if not r.get(x)]
    if todo: L.append(f'<p><i>[Publisher, ISBN, edition and printing details — to be supplied. Permissions status of the {cfg["year"]} original and of the portraits — to be confirmed before publication.]</i></p>' if len(todo) == 3 else f'<p><i>[To be supplied: {", ".join(todo)}.]</i></p>')
    for k, who in (('permissions_status_original', f'the {cfg["year"]} original'), ('permissions_status_portraits', 'the portraits')):
        if r.get(k): L.append(f'<p>Permissions, {who}: {html.escape(r[k])}</p>')
    return '\n'.join(L)
def load_front_en(cfg):
    p = cfg.get('front_en')
    return json.loads((ROOT / p).read_text(encoding='utf8')) if p else None

def board_en(fe):
    b = fe['board']
    t = ''.join(f'<p class="bt{i}">{html.escape(x)}</p>' for i, x in enumerate(b['title_lines']))
    mem = ''.join(f'<li>{fn_html(x)}</li>' for x in b['members'])
    return (f'<section class="board"><div class="btitle">{t}</div><div class="rule">❖</div>'
            f'<p class="ed"><span class="lab">{html.escape(b["editor_label"])}</span><br><b>{html.escape(b["editor"])}</b></p>'
            f'<h3>{html.escape(b["list_title"])}</h3><ol>{mem}</ol></section>')

def preface_en(fe):
    f = fe['preface']
    paras = ''.join(f'<p>{fn_html(x)}</p>' for x in f['paragraphs'])
    dl = '<br>'.join(html.escape(x) for x in f['dateline']); sg = '<br>'.join(html.escape(x) for x in f['signature'])
    return (f'<section class="preface"><h2>{html.escape(f["title"])}</h2>{paras}'
            f'<div class="sign"><div class="dl">{dl}</div><div class="sg">{sg}</div></div></section>')

def own_preface_html(cfg):
    """The editor's own Preface to the English Edition (REQUIREMENTS A2, F15): volN/own_preface.json, made by tools/rv/own_preface.py.
    A paragraph that still holds a {{slot}} is shown as a placeholder (review copy); no file at all gives one placeholder page."""
    try:
        if json.loads((PUB / 'frontmatter' / 'order.json').read_text(encoding='utf8')).get('embed'): return ''    # the embedder sets row our_preface (publish/frontmatter/embed.py)
    except (OSError, ValueError): pass
    f = ROOT / f'vol{cfg["vol"]}' / 'own_preface.json'
    if not f.exists():
        return '<section class="preface"><h2>Preface to the English Edition</h2><div class="placeholder">[Preface to the English edition — to be supplied]</div></section>'
    d = json.loads(f.read_text(encoding='utf-8'))
    ph = lambda x: '{{' in x
    paras = ''.join(f'<p class="placeholder">{html.escape(x)}</p>' if ph(x) else f'<p>{html.escape(x)}</p>' for x in d['paragraphs'])
    lines = lambda k: '<br>'.join(html.escape(x) for x in d.get(k, []) if not ph(x))
    sign = f'<div class="sign"><div class="dl">{lines("dateline")}</div><div class="sg">{lines("signature")}</div></div>' if lines('dateline') or lines('signature') else ''
    return f'<section class="preface own"><h2>{html.escape(d.get("title", "Preface to the English Edition"))}</h2>{paras}{sign}</section>'

def abbreviations_en(fe):
    a = fe['abbreviations']
    rows = ''.join(f'<tr><td class="kn">{html.escape(x[0])}</td><td>{html.escape(x[1])}</td><td>{html.escape(x[2])}</td></tr>' for x in a['rows'])
    note = f'<p class="abnote">{html.escape(a["note"])}</p>' if a.get('note') else ''
    return (f'<section class="abbr"><h2>{html.escape(a["title"])}</h2><p class="abintro">{html.escape(a["intro"])}</p>'
            f'<table><tr><th>As printed</th><th>Here</th><th>Work</th></tr>{rows}</table>{note}</section>')

def contents_en_html(cfg, fe, suk_ids, anchors=None, marks=None):
    """Contents translated into English; every entry links to the printed-page mark of the body, so the page shown is the page of THIS book.
    suk_ids: heading ids of the sūktas in order (the n-th sūkta line of the contents links to the n-th sūkta heading).
    anchors: the ids of the printed-page marks the book really has (a set, may be empty); None = every page has one.  For a book of the older builders (Vols 4-10: organised by sūkta and Ṛk,
    no mark per printed page) a sūkta line links to its heading and an entry shows the printed page of the edition as plain text, without a link."""
    en = {e['src']: e for e in json.loads((ROOT / cfg['contents_en']).read_text(encoding='utf8'))}
    c = cfg['contents']
    lines = (ROOT / c.get('source', cfg['supplied_md'])).read_text(encoding='utf-8').split('\n')
    fxp = ROOT / c['fixes'] if c.get('fixes') else None
    f = json.loads(fxp.read_text(encoding='utf8')) if fxp and fxp.exists() else {}
    blocks = contents_parse.parse(lines, c.get('start', 'ವಿಷಯಾನುಕ್ರಮಣಿಕೆ'), c.get('end', 'ಸಂಕೇತಾಕ್ಷರಗಳ'), f)
    ov = {str(k): v for k, v in cfg.get('contents_target_overrides', {}).items()}
    h = fe['contents']['heading']
    def near(pg):                                   # marks: the printed pages the book has a mark for; a number without one links to the nearest mark before it (shown number stays as printed)
        if not marks or not pg: return pg
        while pg > 1 and pg not in marks: pg -= 1
        return pg if pg in marks else min(marks)
    def conv(t):
        return re.sub(r'⟦([^⟧]*)⟧', lambda m: '\0' + deva_to_iast(kn2deva(m.group(1))).replace('è', 'e').replace('ò', 'o') + '\1', t)
    def esc(t):
        t = html.escape(conv(t)); return t.replace('\0', '<i>').replace('\1', '</i>')
    import printfix
    rows, si = [], 0
    first_pg, cur = {}, None                       # printed page of the first item of each sūkta (the sūkta line shows where its text begins)
    for b in blocks:
        if b['t'] == 'sukta': cur = b['src']
        elif b['t'] == 'item' and cur is not None and cur not in first_pg: first_pg[cur] = ov.get(str(b['src']), b.get('page'))
    for b in blocks:
        e = en.get(b['src'], {}); t = esc(e.get('en', '')); fn = f'<span class="fn">{html.escape(e["note"])}</span>' if e.get('note') else ''
        if b['t'] == 'sukta':
            si += 1; pg = first_pg.get(b['src'])
            mp = re.search(r'\s(\d{1,4})\s*$', b['text'])                   # the printed page at the end of the sūkta line itself (Vol 29): the sūkta begins there
            if mp: pg = ov.get(str(b['src']), int(mp.group(1)))
            pg = near(pg)
            tgt = f'#p{pg}' if (pg and (anchors is None or f'p{pg}' in anchors)) else (f'#{suk_ids[si-1]}' if si <= len(suk_ids) else '')
            mno = re.match(r'\s*(\d+)\.\s+(.*)', t, flags=re.S)                       # '29. The twenty-ninth sūkta, …' -> number column
            if anchors is not None and pg and f'p{pg}' not in anchors:               # an older-builder book: the edition's printed page, like the entries below it (no link)
                rows.append({'no': mno.group(1) if mno else '', 'html': f'<strong>{mno.group(2) if mno else t}</strong>{fn}', 'page': str(pg)})
            else: rows.append({'no': mno.group(1) if mno else '', 'html': f'<strong>{mno.group(2) if mno else t}</strong>{fn}', 'href': tgt})
        elif b['t'] in ('mandala', 'center'):
            rows.append({'kind': 'head', 'html': f'<strong>{t}</strong>{fn}'})
        else:
            pg = near(ov.get(str(b['src']), b.get('page')))
            if pg and anchors is not None and f'p{pg}' not in anchors: rows.append({'html': t + fn, 'page': str(pg)})      # no mark for that page in this book: its printed number, no link
            else: rows.append({'html': t + fn, 'href': f'#p{pg}' if pg else ''})
    out = [f'<section class="econtents"><p class="ph1">{html.escape(h[0])}</p><p class="ph2">{html.escape(h[1])}</p>',
           printfix.contents_table(rows, note='Page numbers are the pages of the printed Kannada edition.' if anchors is not None else ''), '</section>']
    return '\n'.join(out)

NOTE_RX = re.compile(r'^(\[|Running head|\(The supplied|\(In the supplied|\(A small stray|\(Note|Note|Stray line|\(Readings|Title page of the volume)')
INLINE_GROUP = re.compile(r'\((?:[^()]|\([^()]*\)){0,500}\)|\[(?:[^\[\]]|\[[^\[\]]*\]){0,500}\]')
INLINE_REMARK = re.compile(r'as supplied|supplied text|as printed|so in the supplied|Doubt:|the print (?:has|reads)|kept as supplied|printed ', re.I)
def notes_to_footnotes(body):
    """The translator's notes (italic bracketed paragraphs such as running heads, stray lines, doubtful readings, and short inline
    parentheses 'as supplied …') become numbered footnotes (numbering restarts at every sūkta, see CSS). The .md is not changed."""
    import lxml.html
    from lxml import etree
    root = lxml.html.fragment_fromstring(body, create_parent='div')
    kids = list(root)
    def is_note(el):
        if el.tag != 'p' or len(el) != 1 or el[0].tag != 'em' or (el.text or '').strip(): return False
        tail = (el[0].tail or '').strip()
        if tail and not (tail.startswith('(') and tail.endswith(')') and len(tail) < 220): return False   # e.g. '*Running head: …* (Pīṭhike, continued …)'
        return bool(NOTE_RX.match(el[0].text_content().strip()))
    def is_carrier(el): return el.tag in ('p', 'blockquote') and not is_note(el)
    pending, nnote = [], 0
    def make_span(el):
        sp = etree.Element('span'); sp.set('class', 'fn')
        em = el[0]; txt = em.text_content().strip()
        if txt.startswith('[') and txt.endswith(']'):
            # strip the brackets inside the first/last text nodes
            sp.text = (em.text or '').lstrip()[1:] if (em.text or '').lstrip().startswith('[') else em.text
            for ch in em: sp.append(ch)
            last = sp[-1] if len(sp) else None
            if last is not None and (last.tail or '').rstrip().endswith(']'): last.tail = last.tail.rstrip()[:-1]
            elif last is None and sp.text and sp.text.rstrip().endswith(']'): sp.text = sp.text.rstrip()[:-1]
        else:
            sp.text = em.text
            for ch in em: sp.append(ch)
        tail = (em.tail or '').strip()
        if tail:                                           # trailing parenthetical of the same paragraph
            if len(sp): sp[-1].tail = (sp[-1].tail or '') + ' ' + tail
            else: sp.text = (sp.text or '') + ' ' + tail
        return sp
    def attach(carrier, span):
        tgt = carrier
        if carrier.tag == 'blockquote':
            ps = carrier.findall('p'); tgt = ps[-1] if ps else carrier
        tgt.append(span)
    for i, el in enumerate(kids):
        if not is_note(el): continue
        j = i - 1
        while j >= 0 and (is_note(kids[j]) or kids[j].getparent() is None): j -= 1       # skip neighbouring notes (already moved)
        carrier = kids[j] if j >= 0 and is_carrier(kids[j]) else None                     # a note right after a heading belongs to the text that follows
        if carrier is None:
            k = i + 1
            while k < len(kids) and not is_carrier(kids[k]): k += 1
            carrier = kids[k] if k < len(kids) else None
        if carrier is None: continue
        attach(carrier, make_span(el)); nnote += 1
        el.getparent().remove(el)
    # inline remarks: a parenthesis or bracket (one nesting level) that says 'as supplied', 'supplied text', 'as printed', 'Doubt:' … -> footnote
    ninl = 0
    def rep(m):
        nonlocal ninl
        g = m.group(0); inner = g[1:-1]
        if not INLINE_REMARK.search(re.sub(r'<[^>]+>', '', inner)) or re.fullmatch(r'\s*(?:\?|sic)\s*', inner): return g
        ninl += 1
        return '<span class="fn">' + inner[:1].upper() + inner[1:] + '</span>'
    for p in list(root.iter('p')):
        h = etree.tostring(p, encoding='unicode')
        segs = re.split(r'(<span class="fn">.*?</span>)', h, flags=re.S)
        new = ''.join(sg if k % 2 else INLINE_GROUP.sub(rep, sg) for k, sg in enumerate(segs))
        if new != h:
            np_ = lxml.html.fragment_fromstring(new)
            p.getparent().replace(p, np_)
    out = ''.join(etree.tostring(c, encoding='unicode', method='html') for c in root)
    print(f'[eng] notes moved to footnotes: {nnote} paragraphs, {ninl} inline')
    return out

def intro_headings(body):
    """'Pīṭhike (Introduction)' paragraphs become 'Introduction' headings; the first one (the volume's opening chapter) starts a new page"""
    first = [True]
    def rep(m):
        rest = m.group(1) or ''
        cls = 'intro first' if first[0] else 'intro'; first[0] = False
        return f'<h3 class="{cls}">Introduction{rest}</h3>'
    return re.sub(r'<p><strong>Pīṭhike \(Introduction\)([^<]*)</strong></p>', rep, body)

def printed_at(cfg):
    """' at PRINTER, YEAR': the printer of the original is NOT named (user, Dec 1 2026: old press details are not printed); the name comes from
    publish/release.json "printer" when the user fills it, else the placeholder.  The year of the original's printing, where pubcfg has it, stays."""
    try: pr = json.loads((PUB / 'release.json').read_text(encoding='utf8')).get('printer', '').strip()
    except Exception: pr = ''
    parts = [pr or '[printer to be supplied]'] + ([cfg['year'].strip()] if cfg.get('year', '').strip() else [])
    return ' at ' + ', '.join(parts)

def front(cfg, lang, fmi, toc_blocks):
    eng = lang == 'eng'
    v = cfg['vol']
    cap = f'Ṛgveda-saṃhitā &nbsp;·&nbsp; Volume {v} &nbsp;·&nbsp; ' + ('English Translation' if eng else 'Kannada Text')
    who = ('English Translation by<br><span style="font-size:14pt;letter-spacing:.06em">Bhargavi Upadhya</span><br>'
           '<i style="font-size:9.5pt">prepared with the assistance of Claude, an AI model by Anthropic</i>' if eng else
           'Kannada text of the printed edition, transcribed from the supplied machine-read text<br>'
           '<i style="font-size:9.5pt">prepared with the assistance of Claude, an AI model by Anthropic</i>')
    credit = ('<p><b>© 2026 Bhargavi Upadhya.</b> The English translation, together with its notes, footnotes and apparatus, is the copyright of Bhargavi Upadhya. All rights reserved.</p>' if eng else
              f'<p><b>© 2026 Bhargavi Upadhya.</b> This Kannada text is a transcription of the {cfg["year"]} edition made from the supplied machine-read text; its apparatus is the copyright of Bhargavi Upadhya. All rights reserved.</p>')
    r = cfg.get('front', {}); has = lambda role: r.get(role) in fmi
    notes = cfg.get('note_style') == 'NOTE'
    parts = [f'<section class="cover"><img src="{fmi[r["cover"]]}" alt="Cover, Volume {v}"><div class="cap">{cap}</div></section>'] if has('cover') else []
    if eng or not has('title'):
        parts.append(f'''<section class="titlepage">
  <div class="inv dev">॥ श्री महागणाधिपतये नमः ॥</div>
  <h1>Ṛgveda-saṃhitā</h1>
  <div class="sub">with the Bhāṣya of Sāyaṇācārya<br>and the Kannada Commentary of H. P. Venkata Rao</div>
  <div class="orn">❖</div>
  <div style="font-size:15pt;letter-spacing:.1em">VOLUME {v}</div>
  <div class="sub" style="margin-top:.2in">{cfg["range_line"]}<br>{cfg["adhyaya_line"]}</div>
  <div class="orn">❖</div>
  <div class="who">{who}<br>
  <span style="font-size:8.5pt;line-height:1.4;display:block;margin-top:.12in">Based on the Kannada edition of Asthāna Mahāvidvān H. P. Venkata Rao, Editor<br>{cfg["imprint"]}</span></div>
</section>''')
    else:
        parts.append(scan(fmi[r['title']], 'scan', 'Title page'))
    parts.append(f'''<section class="copyright">{credit}
<p>This text is based on the Kannada edition of the <i>Ṛgveda-saṃhitā with the Sāyaṇa-bhāṣya</i>, edited and translated by Asthāna Mahāvidvān H. P. Venkata Rao and printed{printed_at(cfg)}, published by the gracious permission of His Highness Śrī Jayacāmarājendra Wadiyar Bahadur, G.C.B., G.C.S.I., Maharaja of Mysore. The cover, portrait and permission page are reproduced from the scanned front matter of that edition; the board of scholars, the preface, the contents and the list of abbreviations are translated.</p>
<p>{"Numbers and readings are given as supplied. A place that still needs the editor's decision or a second look is marked <b>NOTE</b> in the text; the questions are listed separately. This is a review copy: the translation has not yet been read against the Kannada by a second reader." if notes else "Remarks on the state of the supplied text (garbled words, printed variants, stray lines) are given as numbered footnotes at the foot of the page. Numbers and readings are given as supplied; doubtful places are marked [?]."}</p>
{release_html(cfg)}</section>''')
    if has('portrait'):
        parts.append(f'<section class="scan"><h2 class="stitle">Patron of the First Edition</h2><img src="{fmi[r["portrait"]]}" alt="Maharaja of Mysore">'
                     '<p class="cap2">His Highness Śrī Jayacāmarājendra Wadiyar Bahadur, G.C.B., G.C.S.I., Maharaja of Mysore</p></section>')
    if has('permission'): parts.append(scan(fmi[r['permission']], 'scan small', 'Permission page'))
    fe = load_front_en(cfg) if eng else None
    if fe:                                              # English PDF: the board page and the preface are translated, typeset pages
        if fe.get('board'): parts.append(board_en(fe))     # Vol 30: the frontmatter json holds only the contents heading
        if fe.get('preface'): parts.append(preface_en(fe))        # a volume whose preface stands in the English file (Vols 17+) has none here
    elif has('board'):
        parts.append(f'<section class="scan"><img src="{fmi[r["board"]]}" alt="Board of scholars"><p class="cap2">{cfg["board_caption"]}</p></section>')
        for i, role in enumerate(r.get('preface', [])):
            if not eng and role in fmi: parts.append(scan(fmi[role], 'scan', f'Preface page {i + 1}'))
    parts.append('''<section class="portrait"><h2>Guru &amp; President of the Board of Scholars</h2>
 <img class="pic" src="../assets/guruji.jpg" alt="Guruji">
 <p class="cap2">Śrī Jagadguru Nāgaliṅga-parivrājakācārya-pīṭhādhyakṣa<br>Śilpasiddhānti Śivayogi Śrī Siddhaliṅga Svāmigaḷavaru,<br>President of the Veda-vimarśana Vidvan-maṇḍali</p></section>
<section class="portrait pair"><h2>The Present Day</h2>
 <div class="placeholder half">[Portrait of the present Maharaja — to be supplied]<br><br>[Name, title and caption]</div>
 <div class="placeholder half">[Portrait of the present Guruji — to be supplied]<br><br>[Name, title and caption]</div></section>''')
    return '\n'.join(parts)

# ---------------------------------------------------------------- documents
def wrap(front_html, rest, kan, vol):
    css = '<link rel="stylesheet" href="../style_volbook.css">' + ('<link rel="stylesheet" href="../style_volbook_kan.css">' if kan else '')
    t = f'Ṛgveda-saṃhitā, Volume {vol} ' + ('(Kannada text)' if kan else '(English translation)')
    return (f'<!doctype html><html lang="{"kn" if kan else "en"}"><head><meta charset="utf-8"><title>{t}</title>'
            f'<link rel="stylesheet" href="../style.css"><link rel="stylesheet" href="../style_vol1.css">{css}<link rel="stylesheet" href="../style_footer.css"></head><body>\n{front_html}\n{rest}\n</body></html>')

def write(doc, name, html_only, vol):
    import printfix; doc = printfix.fix(doc)
    out = PUB / 'out'; out.mkdir(exist_ok=True)
    (out / f'{name}.html').write_text(doc, encoding='utf-8')
    print(f'wrote out/{name}.html', len(doc) // 1024, 'KB')
    if not html_only:
        from weasyprint import HTML
        rev = ROOT / f'vol{vol}' / 'review'; rev.mkdir(exist_ok=True)          # review copies live with the volume (REQUIREMENTS A1, F16)
        HTML(string=doc, base_url=str(out)).write_pdf(rev / f'{name}.pdf')
        print(f'wrote vol{vol}/review/{name}.pdf')

def abbreviations(cfg):
    role = cfg.get('front', {}).get('abbreviations')
    return scan(fm(cfg)[role], 'scan', 'List of abbreviations') + '\n' if role and role in fm(cfg) else ''

def references_list_html(cfg, kan=False):
    """List of the works cited in THIS volume, from the one reviewed list (rv/references.tsv), placed right after the contents (user, Nov 26 2026).
    Only forms that stand before a reference number in the volume's English text are listed; the order is the list's order."""
    rows = [l.split('\t') for l in (ROOT / 'rv' / 'references.tsv').read_text(encoding='utf8').split('\n')[1:] if l.count('\t') >= 3]
    kn_only = kan and not cfg.get('english_md')          # a Kannada-only book (no English file of the volume): the works are found by their Kannada forms in the Kannada text
    txt = (ROOT / cfg['kannada_md' if kn_only else 'english_md']).read_text(encoding='utf-8')
    used = []
    for r in rows:
        if r[3] not in ('legend', 'extra'): continue
        forms = [x.strip() for x in (r[1].split(' ಅಥವಾ ') if kn_only else r[0].split(' or ')) if x.strip()]
        n = sum(len(re.findall(r'(?<![\w.])' + re.escape(x) + r'(?=\s?\d)', txt)) for x in forms)
        if n: used.append((r[0], r[1], r[2], n))
    if not used: return ''
    head = '<tr><th>Form used here</th>' + ('<th>As printed (Kannada)</th>' if kan else '') + '<th>Work</th></tr>'
    body = ''.join(f'<tr><td>{html.escape(e)}</td>' + (f'<td class="kn">{html.escape(k)}</td>' if kan else '') + f'<td>{html.escape(w)}</td></tr>' for e, k, w, n in used)
    return ('<section class="abbr refl"><h2>List of references</h2><p class="abintro">The works cited in this volume and the form of each name used in the notes '
            f'(one list for all volumes)</p><table>{head}{body}</table></section>')

def cut_contents_section(md):
    """('## Table of Contents' section of the English md, up to the next '## ' heading or '---') -> (md without it, the section or '')"""
    lines = md.split('\n'); i = next((k for k, l in enumerate(lines) if l.strip() == '## Table of Contents'), None)
    if i is None: return md, ''
    j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith('## ') or lines[k].strip() == '---'), len(lines))
    return '\n'.join(lines[:i] + lines[j:]), '\n'.join(lines[i:j])
def build_eng(cfg, html_only):
    md = (ROOT / cfg['english_md']).read_text(encoding='utf-8')
    md = re.sub(r'\n---\n+\*\*Progress note:\*\*[^\n]*\n*\Z', '\n', md)      # only the closing note line; a stray note inside a file used to delete everything after it (Vol 13 Kannada PDF: 5 pages)
    if cfg.get('wikisource') or '--wikisource' in sys.argv:
        # Saṃhitā, Pada and Sāyaṇa-bhāṣya from the one Wikisource reference (refs/wikisource/index; publish/tools/ws_layers.py), in memory only
        sys.path.insert(0, str(ROOT / 'publish' / 'tools'))
        import ws_layers
        vc = json.loads((ROOT / f'vol{cfg["vol"]}' / 'volcfg.json').read_text(encoding='utf-8'))
        md, wr = ws_layers.apply(md, (vc.get('mandalas') or [None])[0])
        print(f'[eng] from Wikisource: Saṃhitā {wr["samhita"]}, Pada {wr["pada"]}, bhāṣya {wr["bhashya"]} Ṛks, introductions {wr["intro"]}; blocks left as in the volume: {len(wr["kept"])}')
    md, added = add_missing_headings(md, cfg.get('missing_headings', []))
    md, nconv = convert_inline(md)
    md, niast = add_block_iast(md, cfg.get('iast_block_labels', ('संहितापाठः', 'पदपाठः')))
    print(f'[eng] headings added: {added}; Kannada-script quotations converted: {nconv}; IAST lines added to Saṃhitā/Pada blocks: {niast}; ⟦ left: {md.count("⟦")}')
    md = apply_without(md, cfg, 'eng')
    md, csec = cut_contents_section(md)       # the English contents written into the md (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md): taken out of the body, set as the contents page
    body = pandoc_html(md)
    body, nv = mark_samhita(body); print(f'[eng] verses set in the spaced Saṃhitā style: {nv}')
    toc, st = [], {'n': 0}
    def head(m):
        tag, inner = m.group(1), m.group(2)
        text = re.sub(r'<[^>]+>', '', inner).strip()
        st['n'] += 1; hid = f'h{st["n"]}'
        if tag == 'h1': return f'<h1 class="book" id="{hid}">{inner}</h1>' if st['n'] > 1 else ''
        if tag == 'h2':
            mm = re.match(r'S[ūu]kta\s+(\d+)\s+\(Maṇḍala\s+(\d+)\)', text)
            lab = f'Maṇḍala {mm.group(2)} · Sūkta {mm.group(1)}' if mm else text
            cls = 'sukta' if mm else 'part'
            toc.append((hid, lab, cls))
            return f'<h2 class="{cls}" id="{hid}" data-short="{html.escape(lab)}">{inner}</h2>'
        if tag == 'h3':
            mm = re.match(r'Printed p\.\s*(\d+)', text)
            if mm: return f'<h3 class="pg" id="p{mm.group(1)}" data-p="Kannada edition p. {mm.group(1)}"><span>p. {mm.group(1)}</span></h3>'
        return f'<{tag} id="{hid}">{inner}</{tag}>'
    body = re.sub(r'<(h1|h2|h3|h4)[^>]*>(.*?)</\1>', head, body, flags=re.S)
    fe = load_front_en(cfg)
    if not fe and cfg.get('contents_en'):                 # a volume with a translated contents only (Vol 29): no board/preface/abbreviation pages of its own
        fe = {'contents': {'heading': ['॥ Śrīḥ ॥', 'Contents of the Volume of the Ṛgveda-saṃhitā'], 'page_note': 'Page numbers are the pages of this book.'}}
    body = notes_to_footnotes(body)
    body = intro_headings(body)
    body = body.replace('<span>p. 1</span></h3>', '<span>p. 1</span></h3><div class="om">ॐ</div>', 1)
    suk_ids = [h for h, l, c in toc if c == 'sukta']
    if fe and cfg.get('contents_en'):
        pids = {int(x) for x in re.findall(r'id="p(\d+)"', body)}                  # the printed-page marks this book really has
        ch = contents_en_html(cfg, fe, suk_ids, anchors=(set() if not pids else None), marks=pids or None); blocks = []
        ab = abbreviations_en(fe) if fe.get('abbreviations') else ''      # Vol 21 has no list of abbreviations
        idx = ''
    else:
        idx = '' if cfg.get('no_index') else '<section class="toc gen"><h2>Index of Sūktas</h2><ul>' + ''.join(f'<li class="{"su" if c == "part" else "ch sk"}"><a href="#{h}">{html.escape(l)}</a></li>' for h, l, c in toc) + '</ul></section>'   # pubcfg "no_index": no contents page until the user decides (Vol 30)
        ch, blocks = contents_html(cfg) if cfg.get('contents') else ('', []); ab = abbreviations(cfg)
    if csec: ch = '<section class="econtents">' + pandoc_html(csec) + '</section>'          # the md's own section replaces contents_en.json
    refl = references_list_html(cfg)
    write(wrap(front(cfg, 'eng', fm(cfg), blocks), ch + '\n' + own_preface_html(cfg) + '\n' + refl + '\n' + ab + '\n' + idx + '\n' + body, False, cfg['vol']), cfg['out'] + '_Eng', html_only, cfg['vol'])

def kannada_front_matter_fallback(cfg):
    """Only used when the volume has no preface scans: the supplied text up to the Pīṭhike (the Om line that opens printed p. 1)."""
    return ''

def kan_contents(md):
    """The original's own contents pages, kept as the contents of the Kannada book and set as the one contents table, with the page numbers
    of THIS book (user, Nov 26 2026: "we retain the content page similar to original with page numbers updated").  Works on the supplied
    text as it is: an entry is one or more lines ending in a page number, or a row '<tr><td>text</td><td>N</td></tr>'; a chapter line
    ('ಒಂದನೆಯ ಪ್ರಕರಣ—…') opens an entry and is set in bold; where the supplied text has lost an entry's page number, a chapter entry is
    linked to the page on which that chapter begins in the body.  A short line without a number between entries is a centred head."""
    import printfix
    L = md.split('\n')
    try: a = next(i for i, l in enumerate(L) if l.strip() == 'ವಿಷಯಾನುಕ್ರಮಣಿಕೆ' and any(x.startswith('## ') for x in L[max(0, i - 6):i]))
    except StopIteration: return md, 0
    lim = next((i for i, l in enumerate(L) if l.startswith('<!-- printed 2 -->')), len(L))
    num = re.compile(r'^(.*?)[\s.]+([\d೦-೯]{1,4})\s*$'); row = re.compile(r'<td>(.*?)</td>\s*<td>\s*([\d೦-೯]{1,4})\s*</td>', re.S)
    last = max([i for i in range(a, lim) if num.match(L[i]) and re.search('[ಀ-೿]', L[i]) or '</table>' in L[i] or '</tr>' in L[i]], default=None)
    if last is None: return md, 0
    # page on which each chapter begins in the body
    chpages, pg = [], None
    for l in L[lim:]:
        m = re.match(r'<!-- printed (\d+) -->', l)
        if m: pg = m.group(1)
        elif re.match(r'^[^\s#>*|<\[][^\n]{0,24}ನೆಯ ಪ್ರಕರಣ(?:ವು)?[ \t.]*$', l): chpages.append(pg)
    dig = str.maketrans('೦೧೨೩೪೫೬೭೮೯', '0123456789')
    marks = {int(x) for x in re.findall(r'<!-- printed (\d+) -->', md)}
    rows, buf, nch = [], [], 0
    def flush(page=None):
        nonlocal buf, nch
        if not buf: return
        text = ' '.join(x.strip() for x in buf); buf = []
        ch = re.match(r'^(\S+ನೆಯ ಪ್ರಕರಣ)\s*[—-]+\s*([^\n]*?)(?=\s{2,}|$)', text)
        r = {'html': html.escape(text)}
        if ch:
            nch += 1; first = buf_first_line[0]; rest = text[len(first):].strip()
            r = {'no': str(nch), 'html': f'<strong>{html.escape(first)}</strong>' + (' ' + html.escape(rest) if rest else '')}
            if not page and nch <= len(chpages): page = chpages[nch - 1]
        if page:
            n = int(str(page).translate(dig))
            while n > 1 and n not in marks: n -= 1                                               # a page without a mark in the supplied text: the page before it
            r['href'] = f'#p{n}'
        elif not ch and len(text) <= 60: r = {'kind': 'head', 'html': f'<strong>{html.escape(text)}</strong>'}
        rows.append(r)
    buf_first_line = ['']
    block = '\n'.join(L[a + 1:last + 1])
    for piece in re.split(r'(<table\b.*?</table>)', block, flags=re.S):
        if piece.startswith('<table'):
            flush()
            for t, n in row.findall(piece): rows.append({'html': html.escape(re.sub(r'<[^>]+>', '', t).strip()), 'href': f'#p{n.translate(dig)}'})
            continue
        for l in piece.split('\n'):
            t = l.strip()
            if not t or t.startswith(('<', '#', '*[')): flush(); continue
            if re.fullmatch(r'[\d೦-೯ivxlc\s.]+', t): continue                                   # a page signature of the contents pages themselves
            if not buf and len(t) <= 34 and '—' not in t and not num.match(t) and not re.match(r'^\S+ನೆಯ ಪ್ರಕರಣ', t):
                rows.append({'kind': 'head', 'html': f'<strong>{html.escape(t)}</strong>'}); continue   # a centred line between the lists
            if re.match(r'^\S+ನೆಯ ಪ್ರಕರಣ\s*[—-]', t): flush(); buf_first_line[0] = t if not num.match(t) else num.match(t).group(1)
            m = num.match(t)
            if not buf: buf_first_line[0] = buf_first_line[0] if re.match(r'^\S+ನೆಯ ಪ್ರಕರಣ\s*[—-]', t) else ''
            if m and re.search('[ಀ-೿]', t): buf.append(m.group(1)); flush(m.group(2))
            else: buf.append(t)
        flush()
    table = printfix.contents_table(rows, note='', head=('ಸಂ.', 'ವಿಷಯ', 'ಪುಟ'))
    return '\n'.join(L[:a + 1]) + '\n\n' + table + '\n\n' + '\n'.join(L[last + 1:]), len(rows)

_KN_TITLE = re.compile(r'^(?:>\s*)?["“”\'॥।\s]*(?:ಮಂಡಲಿ?|ಸುಂಡಲ)\s*[-—–]+')
_KN_TITLE2 = re.compile(r'^(?:>\s*)?ಸೂಕ್ತ\s*[-—–]+\s*[೦-೯]+\s*$')
_KN_DETAIL = re.compile(r'ಅಷ್ಟಕ|ಅಧ್ಯಾಯ|ಋಕ್ಸಂಖ್ಯೆ|ಋಷಿ|ದೇವತಾ|ಛಂದ|ಅನುವಾಕ|ವರ್ಗ|^[_\s:೦.]+$')
def kan_sukta_details(md):
    """The details of a sūkta as the original prints them (Om line, 'ಸೂಕ್ತ—N', 'ಮಂಡಲ—M ॥ ಅನುವಾಕ—A ॥ ಸೂಕ್ತ—N ॥', Aṣṭaka/Adhyāya/Varga, number of Ṛks, Ṛṣi, Devatā,
    Chandas) are set as one centred block, a line to a row (user, Dec 9 2026: 'the sūkta details need proper central alignment'); the same lines, nothing added or left out
    except a line printed twice in a row (the supplied text repeats it).  Works on the md before pandoc; the block is raw HTML."""
    L = md.split('\n'); out = []; i = 0; n = 0
    norm = lambda x: re.sub(r'[\s\-—–]+', '', x)
    ti = [k for k, l in enumerate(L) if _KN_TITLE.match(l.strip()) and k + 1 < len(L)]
    starts = {}
    for k in ti:
        a = k
        j = k - 1
        while j >= 0 and k - j <= 4 and (not L[j].strip() or _KN_TITLE2.match(L[j].strip()) or L[j].strip() in ('॥ ಓಂ ॥', 'ಓಂ', '॥ ಓಂ', 'ಓಂ ॥')):
            if L[j].strip(): a = j
            j -= 1
        e = k + 1
        while e < len(L) and e - k <= 9 and L[e].strip() and _KN_DETAIL.search(L[e].strip()): e += 1
        starts[a] = (k, e)
    while i < len(L):
        if i in starts:
            k, e = starts[i]
            rows = []
            for l in L[i:e]:
                t = l.strip().lstrip('>').strip()
                if not t: continue
                if rows and norm(rows[-1]) == norm(t): continue
                rows.append(t)
            if sum(1 for r in rows if _KN_TITLE.match(r)) >= 1:
                om = [r for r in rows if r in ('॥ ಓಂ ॥', 'ಓಂ', '॥ ಓಂ', 'ಓಂ ॥')]
                rest = [r for r in rows if r not in om]
                out.append(''); out.append('<div class="kn-sk">' + ''.join('<div class="om">ॐ</div>' for _ in om[:1]) + ''.join(f'<div class="kn-l">{html.escape(r)}</div>' for r in rest) + '</div>'); out.append('')
                n += 1; i = e; continue
        out.append(L[i]); i += 1
    return '\n'.join(out), n

def build_kan(cfg, html_only):
    md = (ROOT / cfg['kannada_md']).read_text(encoding='utf-8')
    sys.path.insert(0, str(ROOT / 'tools' / 'rv')); import headings as _hd
    md, nlev = _hd.apply_kn(md, cfg['vol']); print(f'[kan] title lines set as headings by level (volN/data/headings_kn.tsv): {nlev}')
    md = re.sub(r'(?m)[ \t]*\{\.[\w-]+\}[ \t]*$', '', md)          # '{.headline}', '{.section-title}' left by the conversion of the supplied file
    md = re.sub(r'\A# [^\n]*\n(\*[^\n]*\*\n)?', '', md)
    md = re.sub(r'\n---\n+\*\*Progress note:\*\*[^\n]*\n*\Z', '\n', md)      # only the closing note line; a stray note inside a file used to delete everything after it (Vol 13 Kannada PDF: 5 pages)
    md = apply_without(md, cfg, 'kan')                      # content choice first: it needs the running-head lines after the page marks, which the cleaning below removes
    # What is not text of the book goes (REQUIREMENTS A5; user, Nov 26 2026: the rules of the English book hold here too): the running head of
    # each page ('*[ಪೂರ್ವಪೀಠಿಕೆ 3]*'), the '[figure]' places and the machine's remark on a picture, comments of the making.
    md, ncont = kan_contents(md); print(f'[kan] entries of the original contents set as a table: {ncont}')
    md, nrh = re.subn(r'(?m)^\*\[[^\n]*\]\*[ \t]*\n', '', md)
    # front matter: a line that is only a roman page number ('iii') is the page turn of the original; it becomes a page mark like the others, so
    # that the number leaves the text, the footer shows it and the sentence cut by it is joined again (user, Nov 26 2026, Vol 1 Kannada p. 18)
    k0 = md.find('<!-- printed ')
    if k0 > 0:
        fm_, nrom = re.subn(r'(?m)^([ivxlc]{1,7})[ \t]*$', lambda m: f'<!-- printed {m.group(1).lower()} -->', md[:k0])
        md = fm_ + md[k0:]
    else: nrom = 0
    md, nfig = re.subn(r'(?m)^\[figure[^\]\n]*\][ \t]*\n(?:\n?ಚಿತ್ರವು [^\n]*\n)?', '', md)
    md = re.sub(r'(?m)^<!-- (?!printed)[^\n]*-->[ \t]*\n', '', md)
    # chapter lines of a prose volume ('ಒಂದನೆಯ ಪ್ರಕರಣ.') become headings, so that the book has a contents page (after the first page mark only:
    # before it the same words are entries of the original's own contents)
    k = md.find('<!-- printed 2 -->')
    if k > 0:
        head, body = md[:k], md[k:]
        body, nch = (body, 0) if nlev else re.subn(r'(?m)^([^\s#>*|][^\n]{0,24}ನೆಯ ಪ್ರಕರಣ)(?:ವು)?[ \t.]*\n(?=[^\n]{1,80}\n)', lambda m: '\n## ' + m.group(1) + '\n\n', body)
        md = head + body
    else: nch = 0
    print(f'[kan] running heads removed: {nrh}; roman page numbers turned into page marks: {nrom}; figure places removed: {nfig}; chapter headings made: {nch}')
    md = re.sub(r'<!-- printed (\d+|[ivxlc]+) -->', r'### Printed p. \1', md)
    md = re.sub(r'\n---\n', '\n', md)
    md = re.sub(r'(### Printed p\. 1)\n+(## ಮಂಡಲ [^\n]*)\n', r'\2\n\n\1\n', md, count=1)          # the body begins with its Maṇḍala heading; the page mark of p. 1 follows it
    md, nsk = kan_sukta_details(md)
    print(f'[kan] sūkta detail blocks set centred: {nsk}')
    body = pandoc_html(md)
    toc, st = [], {'n': 0}
    def head(m):
        tag, inner = m.group(1), m.group(2)
        text = re.sub(r'<[^>]+>', '', inner).strip()
        st['n'] += 1; hid = f'k{st["n"]}'
        mm = re.match(r'Printed p\.\s*(\d+|[ivxlc]+)', text)
        if mm: return f'<h3 class="pg" id="p{mm.group(1)}" data-p="Kannada edition p. {mm.group(1)}"><span>p. {mm.group(1)}</span></h3>'
        if tag == 'h2':                                   # '## ಸೂಕ್ತ N (ಮಂಡಲ M)' or '## ಮಂಡಲ M' (added from the English structure by kn_headings.py)
            cls = 'sukta' if text.startswith('ಸೂಕ್ತ') else 'chapter' if 'ಪ್ರಕರಣ' in text else 'part'
            toc.append((hid, text, cls))
            return f'<h2 class="{cls}" id="{hid}" data-short="{html.escape(text)}">{inner}</h2>'
        return f'<{tag} id="{hid}">{inner}</{tag}>'
    body = re.sub(r'<(h1|h2|h3|h4)(?![^>]*class="lv)[^>]*>(.*?)</\1>', head, body, flags=re.S)        # headings with a level class keep it
    m0 = re.search(r'<h2 class="part"[^>]*>ಮಂಡಲ[^<]*</h2>', body); print('[kan] Om insertion point:', bool(m0), m0 and ('ಓಂ' in re.sub(r'<[^>]+>', ' ', body[m0.end():m0.end() + 600])), m0 and ('class="om"' in body[m0.end():m0.end() + 400]))
    if m0 and 'ಓಂ' not in re.sub(r'<[^>]+>', ' ', body[m0.end():m0.end() + 600]) and 'class="om"' not in body[m0.end():m0.end() + 400]:
        body = body[:m0.end()] + '<div class="om" data-body="1">ॐ</div>' + body[m0.end():]          # Om opens the body on its own page, as in the English book (printed p. 1)
    idx = ''
    if toc and not ncont:                 # the original's own contents are the contents of the book where the text has them
        idx = '<section class="toc gen"><h2>' + ('ವಿಷಯಸೂಚಿ' if any(c == 'chapter' for h, t, c in toc) else 'ಸೂಕ್ತಸೂಚಿ') + '</h2><ul>' + ''.join(f'<li class="{"su" if c == "part" else "ch sk"}"><a href="#{h}">{html.escape(t)}</a></li>' for h, t, c in toc) + '</ul></section>\n'
    labels = '|'.join(['ಸಂಹಿತಾಪಾಠಃ', 'ಪದಪಾಠಃ', 'ಸಾಯಣಭಾಷ್ಯಂ', 'ಪ್ರತಿಪದಾರ್ಥ', 'ಭಾವಾರ್ಥ', 'English Translation\\.', 'ವಿಶೇಷವಿಷಯಗಳು'])
    body = re.sub(rf'<p><em>({labels})</em></p>', r'<p class="lab">\1</p>', body)
    try: ch, blocks = contents_html(cfg, {int(x) for x in re.findall(r'(?m)^### Printed p\. (\d+)', md)}) if cfg.get('contents') else ('', [])
    except Exception as ex:           # the contents settings of a volume are fitted when its front matter is built; the Kannada book does not wait for them
        ch, blocks = '', []; print(f'[kan] WARNING: printed contents not set ({type(ex).__name__}: {ex}); the Kannada book is built WITHOUT its contents page; fit "contents" in volN/pubcfg.json')
    refl = references_list_html(cfg, kan=True)
    write(wrap(front(cfg, 'kan', fm(cfg), blocks), ch + '\n' + refl + '\n' + abbreviations(cfg) + idx + body, True, cfg['vol']), cfg['out'] + '_Kan', html_only, cfg['vol'])

def main():
    argv = sys.argv[1:]; skip = {i + 1 for i, x in enumerate(argv) if x == '--without'}          # the value of --without is not a build target
    args = [x for i, x in enumerate(argv) if not x.startswith('--') and i not in skip]
    vol = int(args[0]); which = args[1:] or ['eng', 'kan']
    cfg = json.loads((ROOT / f'vol{vol}' / 'pubcfg.json').read_text(encoding='utf8'))
    h = '--html-only' in sys.argv
    for w in which:
        (build_eng if w == 'eng' else build_kan)(cfg, h)

if __name__ == '__main__':
    main()
