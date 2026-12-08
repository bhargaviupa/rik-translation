"""Fixes applied to the finished HTML of every print build, just before the PDF is made (build.py and its build_vol*.py, volbook.py).

label_paragraphs: a paragraph that consists ONLY of one bold run (a label such as "**Third: the slaying of Vritrasura.**") is set as a centred
line; one that consists only of one italic run is a small grey line in volbook.  The stylesheets used to pick these with
`p > strong:only-child` / `p > em:only-child`, which also matches a paragraph of running text that merely contains one bold or italic run
(CSS does not count the text around it): "**(1)** At the beginning of the book …" came out as a centred "(1)" on a line of its own, while
"**(2)** *The Bhashya-bhumika* …" (two runs) did not (Vol 1, PDF p. 19; user, Nov 26 2026).  The paragraphs are now marked here by class
(`only-strong`, `only-em`) and the stylesheets select the class."""
import os, re, html
_ONLY = re.compile(r'<p>\s*<(strong|em)>((?:(?!</?\1>).)*)</\1>\s*</p>', re.S)
def label_paragraphs(doc):
    return _ONLY.sub(lambda m: f'<p class="only-{m.group(1)}"><{m.group(1)}>{m.group(2)}</{m.group(1)}></p>', doc)

_OLSTART = re.compile(r'<ol([^>]*?) start="(\d+)"([^>]*)>')
_SPLIT = re.compile(r'</ol>(\s*<(?:div|h3) class="(?:pgmark|pg)"[^>]*>[^<]*(?:<span>[^<]*</span>)?\s*</(?:div|h3)>\s*)<ol ')
def lists(doc):
    """A numbered list that goes on after a page mark: WeasyPrint ignores <ol start="7"> and began again at 1 (Vol 1 PDF p. 22, the
    bibliography); the start is set as a counter, and the two halves lose the gap between them."""
    doc = _SPLIT.sub(lambda m: '</ol>' + m.group(1) + '<ol class="cont" ', doc)
    return _OLSTART.sub(lambda m: f'<ol{m.group(1)} start="{m.group(2)}" style="counter-reset: list-item {int(m.group(2)) - 1}"{m.group(3)}>', doc)

# ---- contents pages: ONE format in every volume and builder (user, Nov 26 2026): a table  No. | Contents | Page
def contents_table(rows, note='', head=('No.', 'Contents', 'Page')):
    """rows: dicts {kind: 'row'|'head', no, html, href (link target, page of THIS book printed by CSS) or page (text printed as it is), pre (html put
    in front of the row's text, e.g. an invisible page mark)}.  Styling: style_footer.css, table.contents.
    Every entry is a link (REQUIREMENTS A4 rule 2): the number, the text and the page number are each an anchor that fills its cell, so the whole
    row is clickable.  The text is not wrapped when it already holds a link (a nested link is not valid)."""
    out = ['<table class="contents"><thead><tr><th class="no">%s</th><th>%s</th><th class="pg">%s</th></tr></thead><tbody>' % head]
    numbered = any(r.get('no') for r in rows if r.get('kind') != 'head')          # sub-items are indented only where the table has numbered entries
    for r in rows:
        if r.get('kind') == 'head':
            out.append(f'<tr class="hd"><td colspan="3">{r.get("pre", "")}{r["html"]}</td></tr>'); continue
        h = r.get('href')
        pg = f'<a class="pgref ce" href="{h}"></a>' if h else (r.get('page') or '')
        no, tx = r.get('no') or '', r['html']
        if h:
            if no: no = f'<a class="ce" href="{h}">{no}</a>'
            if '<a ' not in tx: tx = f'<a class="ce" href="{h}">{tx}</a>'
        out.append(f'<tr{" class=\"sb\"" if numbered and not r.get("no") else ""}><td class="no">{no}</td><td class="tx">{r.get("pre", "")}{tx}</td><td class="pg">{pg}</td></tr>')
    out.append('</tbody></table>' + (f'<p class="cnote">{note}</p>' if note else ''))
    return '\n'.join(out)

_SEC = re.compile(r'(<h[23][^>]*>(?:(?!</h[23]>).)*Table of Contents(?:(?!</h[23]>).)*</h[23]>)(.*?)(?=<h[12][ >])', re.S)
_ENTRY = re.compile(r'^(.*?)(?:\s*—\s*|\s+)pp?\.\s*([0-9ivxlc]+)(?:[–-][0-9ivxlc]+)?\.?\s*(\[[^\]]*\])?\s*$', re.S)
_LEAD = re.compile(r'^\s*<strong>\s*(?:Chapter\s+)?(\d+|[A-Z][a-z]+(?:-[a-z]+)?)\s*—\s*(.*?)</strong>\s*', re.S)
_SUKTA_LEAD = re.compile(r'((?:<strong>)?)\s*(?:The\s+)?[\w\-ā]+(?:-[\w]+)?\s+s[ūu]kta,?\s+beginning\s*', re.I)
def contents_sections(doc):
    """Old builders: a section of the body headed '… Table of Contents' (the original's contents pages, translated) is set as the table.
    An entry is a paragraph ending in '— p. N'; '**Chapter 4 — Title** text' gives the number.  The page printed is the page of THIS book
    (link to the mark of the original's page N), as REQUIREMENTS C9 asks; where that page has no mark, the cell is empty."""
    ids = set(re.findall(r'<div class="pgmark" id="(p[0-9ivxlc]+)"', doc)) | set(re.findall(r'<h3 class="pg" id="(p[0-9ivxlc]+)"', doc))      # volbook: the page heading h3.pg is the mark
    def sec(m):
        sect = m.group(2).replace('⟦', '').replace('⟧', '')          # the Sanskrit of an entry is already set in italics (⟦ ⟧ only marks it in the md)
        rows, pre, end, nlast = [], '', 0, 0        # the table ends with the last entry that has a page; what follows (a key to abbreviations …) stays as it is
        for part in re.finditer(r'<div class="pgmark"[^>]*></div>|<p[^>]*>(.*?)</p>|<(h3|h4)[^>]*>(.*?)</\2>|<(ul|ol|blockquote|table)\b.*?</\4>', sect, flags=re.S):
            t = part.group(0)
            if t.startswith('<div'): pre += t; continue
            if part.group(2): rows.append({'kind': 'head', 'html': '<strong>' + part.group(3) + '</strong>', 'pre': pre}); pre = ''; continue
            if part.group(4): rows.append({'kind': 'head', 'html': t, 'pre': pre}); pre = ''; continue
            inner = part.group(1); e = _ENTRY.match(inner); body = e.group(1) if e else inner; no = ''
            lead = _LEAD.match(body)
            if lead: no = lead.group(1); body = '<strong>' + lead.group(2) + '</strong> ' + body[lead.end():]
            elif re.match(r'^\s*\d+ — [^<]*sūkta', body):          # the bold of a sūkta entry already set plain by an earlier step (volbook)
                pl = re.match(r'^\s*(\d+) — (.*?)\s*$', body, re.S); no = pl.group(1); body = '<strong>' + pl.group(2) + '</strong>'
            elif e and not body.lstrip().startswith('<strong>'):
                # an entry that opens with the name of a section which is a heading later in the book ("The counter-view (uttara-paksha): …"):
                # the opening words up to the colon or dash are set in bold (user, Nov 26 2026)
                hd = re.match(r'^(\s*[^<:—]{3,70}?(?::|\s—))(\s)', body)
                if hd: body = '<strong>' + hd.group(1).rstrip(' —') + ('' if hd.group(1).rstrip().endswith(':') else ' —') + '</strong>' + hd.group(2) + body[hd.end():]
            body = _SUKTA_LEAD.sub(r'\1', body)                 # A4 rule 21: the No. column holds the number; the row does not repeat "The Nth sūkta, beginning"
            row = {'no': no, 'html': body + ((' ' + e.group(3)) if e and e.group(3) else ''), 'pre': pre}; pre = ''
            if e and ('p' + e.group(2)) in ids: row['href'] = '#p' + e.group(2)
            rows.append(row)
            if e: end, nlast = part.end(), len(rows)
        if sum(1 for r in rows if r.get('href')) < 3: return m.group(0)          # not a contents list after all
        return m.group(1) + contents_table(rows[:nlast]) + sect[end:]
    return _SEC.sub(sec, doc)
_ORIGNAMES = r'(?:P[ūu]rva-?)?P[īi][ṭt]hik[eāa]|Munnu[ḍd]i|Upodgh[āa]ta|Bh[āa][ṣs]ya-?bh[ūu]mik[āa]|Anukrama[ṇn]ik[āa]|Pari[śs]i[ṣs][ṭt]a'
_HEAD = re.compile(r'<(h1|h2) class="(part|book|chapter)([^"]*)"([^>]*)>(.*?)</\1>', re.S)
_ORIG = re.compile(r'^(.*\S)\s*\(([^()]*)\)\s*$', re.S)
def headings(doc):
    """Part and chapter headings (user, Nov 26 2026): (1) cut properly into two lines, the number or kind on the first ("PART I",
    "Chapter One", "Table of Contents"), the title under it, never broken by chance in the middle of the title; (2) a part heading, and the
    headings "Introduction (…)" / "Preface (…)", show the English name only: the original's name in the trailing parenthesis goes to the
    footer (data-orig -> style_footer.css)."""
    def rep(m):
        tag, cls, more, attrs, inner = m.groups(); orig = ''
        text = inner.strip()
        o = _ORIG.match(text)
        if o and '<' not in o.group(2) and (cls in ('part', 'book') or re.match(r'(Introduction|Preface)\b', text)):
            text, orig = o.group(1), o.group(2)
        o2 = re.match(r'^(' + _ORIGNAMES + r')\s*\(([^()<]+)\)\s*$', text) or re.match(r'^(' + _ORIGNAMES + r')\s+—\s+(?:the\s+)?([^<]+)$', text)
        if o2 and not orig: text, orig = o2.group(2)[:1].upper() + o2.group(2)[1:], o2.group(1)      # "Pīṭhike (Introduction)" -> "Introduction", name to the footer
        cut = re.match(r'((?:PART|Part|BOOK|Book) [^:<]{1,12}):\s*(.+)$', text, re.S) or re.match(r'(Chapter [\w-]+)\s*(?:—|\.)\s*(.+)$', text, re.S) \
              or re.match(r'([^<—]{3,40}?)\s+—\s+(.+)$', text, re.S)
        body = f'<span class="ht1">{cut.group(1)}</span><span class="ht2">{cut.group(2)}</span>' if cut else text
        d = f' data-orig="{orig}"' if orig else (' data-orig=""' if cls in ('part', 'book') else '')
        return f'<{tag} class="{cls}{more}"{attrs}{d}>{body}</{tag}>'
    return _HEAD.sub(rep, doc)
_TURN = re.compile(r'<p>((?:(?!</p>).)*?)\s*</p>\s*<(?:div class="pgmark"|h3 class="pg")([^>]*)>(?:<span>[^<]*</span>)?</(?:div|h3)>\s*<p>((?:(?!</p>).)*?)</p>', re.S)
_TURN_H = re.compile(r'<p>((?:(?!</p>).)*?)\s*</p>\s*(<h[1-3]\b[^>]*>(?:(?!</h[1-3]>).)*</h[1-3]>)\s*((?:<(?:div class="pgmark"|h3 class="pg")[^>]*>(?:<span>[^<]*</span>)?</(?:div|h3)>\s*)?)<p>((?:(?!</p>).)*?)</p>', re.S)
def join_over_headings(doc):
    """A4 rule 24: a sentence cut by a page turn AND by a heading that the builder put between the halves (Vol 2: "…each Anuvaka..." / heading of
    Sūkta 3 / "...[Mandalas] are divided"): the halves become one paragraph, the heading follows it."""
    n = 0
    def rep(m):
        nonlocal n
        a, h, mk, b = m.groups()
        ta, tb = re.sub(r'<[^>]+>', '', a).rstrip(), re.sub(r'<[^>]+>', '', b).lstrip()
        if not (ta and tb and re.search(r'(\.\.\.|…)$', ta) and re.match(r'(\.\.\.|…)', tb)): return m.group(0)
        n += 1
        a2 = re.sub(r'\s*(\.\.\.|…)\s*((?:</[a-z]+>)*)\s*$', r'\2', a); b2 = re.sub(r'^((?:<[a-z]+[^>]*>)*)\s*(\.\.\.|…)\s*', r'\1', b)
        mark = mk.replace('<div', '<span').replace('</div>', '</span>') if mk.strip() else ''
        return f'<p>{a2} {mark}{b2}</p>\n{h}'
    return _TURN_H.sub(rep, doc), n

def join_page_turns(doc):
    """A sentence that runs over a page turn of the original was two paragraphs with the page heading between them ("…in this manner..." /
    "...the greatness of these texts").  With the page mark out of the body they are one paragraph again (user, Nov 26 2026): joined where the
    first ends in an ellipsis or without closing punctuation AND the second begins with an ellipsis or a small letter.  The page mark stays
    inside the paragraph as an invisible span, so the footer still changes at the right place."""
    n = 0
    def rep(m):
        nonlocal n
        a, attrs, b = m.group(1), m.group(2), m.group(3)
        ta, tb = re.sub(r'<[^>]+>', '', a).rstrip(), re.sub(r'<[^>]+>', '', b).lstrip()
        open_a = bool(re.search(r'(\.\.\.|…)$', ta)) or bool(re.search(r'[A-Za-zāīūṛṃḥśṣṇṭḍñ,;—\])-]$', ta))
        cont_b = bool(re.match(r'(\.\.\.|…)', tb)) or bool(re.match(r'[a-zāīūṛśṣ]', tb))
        if ta and tb and re.search('[\u0c80-\u0cff,;]$', ta) and re.match('[\u0c80-\u0cff]', tb):      # Kannada book: the page ends inside a sentence
            n += 1; return f'<p>{a} <span class="pgmark"{attrs}></span>{b}</p>'
        if not (open_a and cont_b) or not ta or not tb: return m.group(0)
        if not (re.search(r'(\.\.\.|…)$', ta) or re.match(r'(\.\.\.|…)', tb)) and not re.match(r'[a-z]', tb): return m.group(0)
        n += 1
        a2 = re.sub(r'\s*(\.\.\.|…)\s*((?:</[a-z]+>)*)\s*$', r'\2', a); b2 = re.sub(r'^((?:<[a-z]+[^>]*>)*)\s*(\.\.\.|…)\s*', r'\1', b)
        return f'<p>{a2} <span class="pgmark"{attrs}></span>{b2}</p>'
    prev = None
    while prev != doc: prev = doc; doc = _TURN.sub(rep, doc)          # a paragraph can run over more than one page turn
    return doc

_DV = re.compile('[ऀ-ॿ]')
_DVRUN = re.compile('[ऀ-ॿ᳐-᳿꣠-ꣿ][ऀ-ॿ᳐-᳿꣠-ꣿ‌‍\\s।॥|,;.:\'’\\-–—0-9()]*[ऀ-ॿ᳐-᳿꣠-ꣿ।॥]|[ऀ-ॿ]')
_IASTCH = re.compile('[āīūṛṝḷṃḥśṣṇṭḍñṅĀĪŪṚŚṢ]')
_BQ = re.compile(r'<blockquote(?![^>]*samhita)[^>]*>.*?</blockquote>', re.S)
def sanskrit(doc):
    """Sanskrit set smaller, transliteration on its own line (user, Nov 26 2026: fewer pages).  In every blockquote: a run of Devanagari is
    wrapped in <span class="dv">, an italic run that is transliteration gets class "iast" and begins a new line.  Sizes: style_footer.css.
    The spaced Saṃhitā verse of volbook (blockquote.samhita) is left as it is."""
    def bq(m):
        parts = re.split(r'(<[^>]+>)', m.group(0)); out = []; in_em = False
        for k, t in enumerate(parts):
            if t.startswith('<'):
                if t == '<em>':
                    nxt = parts[k + 1] if k + 1 < len(parts) else ''
                    if not _DV.search(nxt) and (_IASTCH.search(nxt) or re.search(r'\|\s*$|‖', nxt)):
                        prev = ''.join(out[-3:]).rstrip()
                        br = '' if re.search(r'(<p>|<br ?/?>|<blockquote[^>]*>)$', prev) else '<br>'
                        out.append(br + '<em class="iast">'); in_em = True; continue
                if t == '</em>' and in_em:
                    in_em = False; nxt = parts[k + 1] if k + 1 < len(parts) else ''
                    out.append('</em>' + ('<br>' if nxt.strip() else '')); continue                    # the English after it begins a new line too
                out.append(t)
            else:
                out.append(_DVRUN.sub(lambda r: f'<span class="dv">{r.group(0)}</span>', t))
        return ''.join(out)
    return _BQ.sub(bq, doc)

_STRONG = re.compile(r'<strong>((?:(?!</?strong>).)*)</strong>', re.S)

_RIKTITLES = [(re.compile(r'Sa[ṃm]hit[āa]-?\s?p[āa][ṭt]ha[ḥh]?'), 'Saṃhitā Pāṭha'), (re.compile(r'Pada-?\s?p[āa][ṭt]ha[ḥh]?'), 'Pada Pāṭha'),
              (re.compile(r'S[āa]ya[ṇn]a-?\s?bh[āa][ṣs]yam?(?:\s*[—(].*)?'), 'Sāyaṇa Bhāṣya'), (re.compile(r'Prati-?\s?pad[āa]rtha[ḥh]?'), 'Word Meaning'),
              (re.compile(r'Bh[āa]v[āa]rtha[ḥh]?'), 'Purport'), (re.compile(r'Vi[śs]e[ṣs]a-?vi[ṣs]ayagaḷu\s*\(Special Topics\)'), 'Special Topics')]
_LABELP = re.compile(r'<p>\s*<strong>\s*॥\s*([^<]{3,90}?)\s*॥\s*</strong>\s*</p>')
_LABELP2 = re.compile(r'<p(?: class="only-strong")?>\s*<strong>\s*(?:॥\s*)?(संहितापाठः|पदपाठः|सायणभाष्यम्|भावार्थ|विशेषविषयगळु)\s*(?:॥)?\s*(?:\([^<)]*\))?\s*</strong>((?:\s*<span class="fn">.*?</span>)*)\s*</p>')       # volbook volumes and Vols 12/14: Devanagari working labels
_LABELP3 = re.compile(r'<p>\s*<strong>\s*(?:॥\s*)?(संहितापाठः|पदपाठः|सायणभाष्यम्|भावार्थ|विशेषविषयगळु)\s*(?:॥)?\s*(?:\([^<)]*\))?\s*</strong>[ \t]*(?!<span class="fn">)((?:(?!</p>).)+?)</p>', re.S)      # label and text in one paragraph (Vol 12: the "> " of a block quotation did not start a line)
def _split_label(m):
    rest = m.group(2).strip()
    body = ('<blockquote><p>' + re.sub(r'\s*&gt;\s*', '<br>\n', rest[4:].strip()) + '</p></blockquote>') if rest.startswith('&gt;') else '<p>' + rest + '</p>'
    return f'<p class="rik-title"><strong>{_DEVTITLE[m.group(1)]}</strong></p>' + body
_LABELH = re.compile(r'(<h[4-6][^>]*>)\s*(?:॥\s*)?(संहितापाठः|पदपाठः|सायणभाष्यम्|भावार्थ|विशेषविषयगळु)\s*(?:॥)?\s*(?:\([^<)]*\))?\s*(</h[4-6]>)')
_DEVTITLE = {'संहितापाठः': 'Saṃhitā Pāṭha', 'पदपाठः': 'Pada Pāṭha', 'सायणभाष्यम्': 'Sāyaṇa Bhāṣya', 'भावार्थ': 'Purport', 'विशेषविषयगळु': 'Special Topics'}
_NEXTP = re.compile(r'(<p class="rik-title"><strong>Word Meaning</strong></p>\s*)<p>((?:<strong>|<em>).*?)</p>', re.S)
def rik_titles(doc):
    """A4 rules 26 and 27: the sections of a Ṛk carry one set of printed titles in every volume (Saṃhitā Pāṭha, Pada Pāṭha, Sāyaṇa Bhāṣya, Word Meaning,
    Gist, Special Topics), and a Word Meaning paragraph whose entries are separated by " | " is set one entry per line (the text is not changed;
    a block whose line count is not separators + 1 is left as it is)."""
    n = [0, 0]
    def lab(m):
        t = m.group(1).strip()
        for rx, new in _RIKTITLES:
            if rx.fullmatch(t): n[0] += 1; return f'<p class="rik-title"><strong>{new}</strong></p>'
        return m.group(0)
    doc = _LABELP.sub(lab, doc)
    doc, n3 = _LABELP3.subn(_split_label, doc); n[0] += n3
    def lab2(m): n[0] += 1; return f'<p class="rik-title"><strong>{_DEVTITLE[m.group(1)]}</strong>{m.group(2)}</p>'
    doc = _LABELP2.sub(lab2, doc)
    def labh(m): n[0] += 1; return m.group(1) + _DEVTITLE[m.group(2)] + m.group(3)
    doc = _LABELH.sub(labh, doc)
    def wm(m):
        body = m.group(2)
        if ' | ' not in body: return m.group(0)
        items = body.split(' | ')
        n[1] += 1
        return m.group(1) + '<ul class="wm">' + ''.join(f'<li>{x.strip()}</li>' for x in items) + '</ul>'
    return _NEXTP.sub(wm, doc), n[0], n[1]

_PRINTED_EN = re.compile(r'(?:<p(?: class="[^"]*")?>\s*<strong>\s*(?:॥\s*)?English [Tt]ranslation\s*(?:॥\s*)?</strong>(?:\s*<em>\s*(?:\(as printed[^<]*\)|<span class="fn">(?:(?!</span>).){0,800}</span>)\s*</em>)?(?:\s*<span class="fn">(?:(?!</span>).){0,800}</span>)*\s*:?\s*</p>|<h[3-6][^>]*>\s*(?:॥\s*)?English [Tt]ranslation\s*(?:॥\s*)?</h[3-6]>)\s*(?:<blockquote\b.*?</blockquote>\s*)+', re.S)
_PRINTED_EN2 = re.compile(r'<p>\s*<strong>\s*English [Tt]ranslation\s*</strong>\s*<em>\s*\(printed in English[^<]*</em>\s*</p>\s*(?:<p>(?!\s*<strong>)(?:(?!</p>).)*</p>\s*)+', re.S)
_PE_LABEL = re.compile(r'(?:<p(?: class="[^"]*")?>\s*<strong>\s*(?:Printed )?English [Tt]ranslation(?:\s*\((?:as printed|H\. ?H\. Wilson)\))?\.?(?:\s*<span class="fn">(?:(?!</span>).){0,800}</span>)*\s*</strong>(?:\s*<em>\s*(?:\(as printed[^<]*\)|<span class="fn">(?:(?!</span>).){0,800}</span>)\s*</em>)?(?:\s*<span class="fn">(?:(?!</span>).){0,800}</span>)*\s*</p>'
                       r'|<p(?: class="[^"]*")?>\s*(?:<em>)?\s*(?:Printed )?English [Tt]ranslation\.?(?:</em>)?(?:\s*<span class="fn">(?:(?!</span>).){0,800}</span>)*\s*</p>'
                       r'|<h[3-6][^>]*>\s*(?:॥\s*)?(?:Printed )?English [Tt]ranslation(?:\s*\((?:as printed|H\. ?H\. Wilson)\))?\.?\s*(?:॥\s*)?</h[3-6]>)', re.S)
_PE_BLOCK = re.compile(r'\s*(?:<h3 class="pg"[^>]*>.*?</h3>|<div class="pgmark"[^>]*></div>|<p>(?!\s*<strong>)(?!\s*<em>\s*Gist)(?:(?!</p>).)*</p>)', re.S)
def printed_english_label_form(doc):
    """Widened Dec 2 2026 (Vols 12-14 and the volbook volumes): the label is a bold paragraph ("Printed English translation", "English Translation (as printed)"),
    a plain/italic paragraph or a heading of level 3-6 ("English translation (H. H. Wilson)"), and the edition's English follows as ordinary paragraphs
    (page marks inside them stay) up to the next label, heading, quotation, list or table; at most 8 paragraphs.  Returns (doc, number of blocks not printed)."""
    out, pos, n = [], 0, 0
    for m in _PE_LABEL.finditer(doc):
        if m.start() < pos: continue
        j = m.end(); marks = []; paras = 0
        while paras < 8:
            b = _PE_BLOCK.match(doc, j)
            if not b: break
            t = b.group(0)
            if t.lstrip().startswith('<p>'):
                if re.search(r'[ऀ-ॿ]', t) or 'class="rik-title"' in t: break
                paras += 1
            else: marks.append(t)
            j = b.end()
        if paras == 0: continue
        out.append(doc[pos:m.start()]); out.extend(marks); pos = j; n += 1
    out.append(doc[pos:])
    return ''.join(out), n
_PRINTED_EN_RUNIN = re.compile(r'<p(?: class="[^"]*")?>\s*<strong>\s*(?:Printed )?English [Tt]ranslation(?:\s+of\s+R[iṛ]k[^<(]*?)?(?:\s*\((?:(?!</strong>).)*?\))?[^<]*</strong>(?:\s*<em>(?:(?!</em>).)*</em>)?(?:\s*<span class="fn">(?:(?!</span>).){0,800}</span>)*\s*(?:[—–:-]+\s*)?(?:<em>\s*)?["“«][^\n]*?</p>', re.S)
_PE_CONT = re.compile(r'^\(?(?:Printed English \(heading "English Translation"[^)]*\):?|(?:Printed )?English [Tt]ranslation(?: of R[iṛ]k[\s\d.]+)?[^"“]{0,70}(?:concluded|continued|heading "English Translation")[^"“]{0,40})["“:]?', re.I)
def printed_english_continued(doc):
    """the printed English that runs on over a page turn ("English Translation of Rik 92.4, concluded" + its paragraph; "(English Translation of Rik 89.5, concluded: "…")"): not printed either"""
    n = 0
    def para(m):
        nonlocal n
        t = re.sub(r'<[^>]+>', '', m.group(0)).strip()
        if len(t) <= 90 and _PE_CONT.match(t) and not re.search(r'["“]', t):   # a label alone: its next paragraph goes too
            return m.group(0)
        return m.group(0)
    # label paragraph (+ the paragraph after it) and the one-paragraph forms
    out, pos = [], 0
    for m in re.finditer(r'<p(?: class="[^"]*")?>(?:(?!</p>).)*</p>', doc, re.S):
        if m.start() < pos: continue
        t = re.sub(r'<[^>]+>', '', m.group(0)).strip()
        if not _PE_CONT.match(t): continue
        if re.search(r'[ऀ-ॿ]', t): continue
        end = m.end()
        if len(t) <= 90 and not re.search(r'["“]', t):
            nx = re.compile(r'\s*(?:<h3 class="pg"[^>]*>.*?</h3>\s*|<div class="pgmark"[^>]*></div>\s*)*(<p(?: class="[^"]*")?>(?:(?!</p>).)*</p>)', re.S).match(doc, end)
            if nx and not re.search(r'[ऀ-ॿ]|^<p[^>]*>\s*<strong>', nx.group(1)): marks = re.findall(r'<h3 class="pg".*?</h3>|<div class="pgmark"[^>]*></div>', doc[end:nx.end()], re.S); end = nx.end()
            else: marks = []
        else: marks = []
        out.append(doc[pos:m.start()]); out.extend(marks); pos = end; n += 1
    out.append(doc[pos:])
    return ''.join(out), n
def printed_english(doc):
    """A4 rule 28 (user, Dec 1 2026): the edition's own printed English under a Ṛk (heading "English Translation" and the quoted block that follows)
    is not printed in any book; the working file keeps it."""
    doc, n0 = _PRINTED_EN_RUNIN.subn('', doc)       # the label and the quoted English in one paragraph (Vols 5-9)
    doc, n1 = _PRINTED_EN.subn('', doc)
    doc, n2 = _PRINTED_EN2.subn('', doc)
    doc, n3 = printed_english_label_form(doc)
    doc, n4 = printed_english_continued(doc)
    return doc, n0 + n1 + n2 + n3 + n4

_LAYERS = ('sanskrit', 'iast', 'gist', 'grammar')      # grammar added Dec 7 2026 (user): the Grammar (Vyākaraṇa-prakriyā) section of every Ṛk
def _layers_wanted(doc):
    """Which of the three layers (A6 / A4 rule 31) the PDF prints: the command line `--layers sanskrit,iast,gist`, else `"layers"` in volN/pubcfg.json
    (volume read from the <title>), else all three.  Nothing is left out unless it is named; at least one must stay."""
    import sys, json, pathlib
    want = None
    for i, a in enumerate(sys.argv):
        if a == '--layers' and i + 1 < len(sys.argv): want = [x.strip() for x in sys.argv[i + 1].split(',') if x.strip()]
    if want is None:
        t = re.search(r'<title>([^<]*)</title>', doc); v = re.search(r'Volume (\d+)', t.group(1)) if t else None
        f = pathlib.Path(__file__).resolve().parent.parent / f'vol{v.group(1)}' / 'pubcfg.json' if v else None
        if f and f.exists(): want = json.loads(f.read_text(encoding='utf8')).get('layers')
    if not want: return set(_LAYERS)
    bad = [x for x in want if x not in _LAYERS]
    if bad or not want: raise SystemExit(f'layers: unknown {bad}; the layers are {list(_LAYERS)}')
    return set(want)

def _keep_marks(removed):
    """page marks inside a removed passage stay (they feed the footer), as empty invisible divs"""
    return ''.join(re.sub(r'<(?:span|div)( class="pgmark"[^>]*)>.*?</(?:span|div)>', r'<div\1></div>', m, flags=re.S)
                   for m in re.findall(r'<(?:span|div) class="pgmark"[^>]*>.*?</(?:span|div)>', removed, flags=re.S))

_GISTSEC = re.compile(r'<p class="rk-sub">[^<]*</p>\s*(?:<p class="pr">(?:(?!</p>).)*</p>\s*|<div class="pgmark"[^>]*></div>\s*|<h3 class="pg".*?</h3>\s*)*', re.S)      # the two English texts under the Sāyaṇa block (A4 rule 34); the Purport is not one of them
_DIVTR = re.compile(r'<div class="tr">.*?</div>', re.S)
_DIVDEV = re.compile(r'<div class="dev [a-z]+">.*?</div>', re.S)
_TRANSP = re.compile(r'<p>\s*<strong>\s*(?:Translation|Gist)\s*:?\s*</strong>(?:(?!</p>).)*</p>\s*', re.S)
_EMIAST = re.compile(r'(?:\s*<br ?/?>)?\s*<em class="iast">.*?</em>', re.S)
_DVSPAN = re.compile(r'<span class="dv">.*?</span>', re.S)
_WMSTRONG = re.compile(r'(<ul class="wm">.*?</ul>)', re.S)
def _drop_grammar(doc):
    """remove every `<div class="rk-sec s-gr">…</div>` (balanced on div); page marks inside it stay"""
    out, pos, k = [], 0, 0
    for m in re.finditer(r'<div class="rk-sec s-gr">', doc):
        if m.start() < pos: continue
        depth, i = 0, None
        for t in re.finditer(r'<div\b|</div>', doc[m.start():]):
            depth += 1 if t.group(0) == '<div' else -1
            if depth == 0: i = m.start() + t.end(); break
        if i is None or re.search(r'rk-sec s-(?!gr)|<div class="rk"|class="sukta', doc[m.start() + 20:i]): continue      # a section that swallows others is mis-nested: never cut
        out.append(doc[pos:m.start()]); out.append(_keep_marks(doc[m.start():i])); pos = i; k += 1
    out.append(doc[pos:])
    return ''.join(out), k

def layers(doc):
    """A4 rule 31 (user, Dec 3 2026): the volume chooses which of the three layers of the Sanskrit passages are printed: Sanskrit (Devanagari), IAST,
    Gist (the English that stands with them: the Gist of a Ṛk and the English after a Sāyaṇa block).  The .md files are not changed.  Returns (doc, report)."""
    want = _layers_wanted(doc)
    if want == set(_LAYERS): return doc, 'all four'
    n = {}
    if 'grammar' not in want:
        doc, k = _drop_grammar(doc)
        if k: n['grammar'] = k
    if 'gist' not in want:
        def g(m): n['gist'] = n.get('gist', 0) + 1; return _keep_marks(m.group(0))
        doc = _GISTSEC.sub(g, doc); doc = _TRANSP.sub(g, doc)      # _TRANSP: a 'Translation:' paragraph the Ṛk structure did not take (a Sāyaṇa block outside a Ṛk)
    if 'iast' not in want:
        def i(m): n['iast'] = n.get('iast', 0) + 1; return _keep_marks(m.group(0))
        doc = _EMIAST.sub(i, doc); doc = _DIVTR.sub(i, doc)
    if 'sanskrit' not in want:
        def d(m): n['sanskrit'] = n.get('sanskrit', 0) + 1; return _keep_marks(m.group(0))
        doc = _DVSPAN.sub(d, doc); doc = _DIVDEV.sub(d, doc)
    def wm(m):                                            # word meanings: "देवनागरी (iast) — meaning"; entries come bold or plain
        def one(li):
            t = li.group(1)
            k = t.find(' — ')
            if k < 0: return '<li>' + t + '</li>'
            head, rest = t[:k], t[k:]; bold = '<strong>' in head
            plain = re.sub(r'</?strong>', '', head).strip()
            mm = re.match(r'^(.*?)\s*\(((?:[^()]|\([^()]*\))*)\)\s*$', plain, re.S)
            if not mm or not re.search('[ऀ-ॿ]', mm.group(1)) or re.search('[ऀ-ॿ]', mm.group(2)): return '<li>' + t + '</li>'
            dev, ia = mm.group(1).strip(), mm.group(2).strip()
            lead = re.match(r'^(\((?:[^()ऀ-ॿ]*)\)\s*)(.*)$', dev, re.S)
            if 'sanskrit' in want and 'iast' in want: return '<li>' + t + '</li>'
            if 'sanskrit' in want: new = dev
            else: new = (lead.group(1) if lead else '') + ia
            return '<li>' + (f'<strong>{new}</strong>' if bold else new) + rest + '</li>'
        return re.sub(r'<li>(.*?)</li>', one, m.group(1), flags=re.S)
    doc = _WMSTRONG.sub(wm, doc)
    doc = re.sub(r'<p>\s*(?:<br ?/?>\s*)?</p>\s*', '', doc)
    doc = re.sub(r'<blockquote>\s*</blockquote>\s*', '', doc)
    return doc, ', '.join(f'{k}: {v} removed' for k, v in sorted(n.items())) + f'; printed: {",".join(sorted(want))}'

_SUKTA_H = re.compile(r'<h2 class="([^"]*\bsukta\b[^"]*)"([^>]*)>(.*?)</h2>', re.S)
_ABAN = re.compile(r'([\wāīūṛṝḷṃḥśṣṇṭḍñṅ\'’\- ]+)')
def sukta_titles(doc):
    """A4 rule 22: one form, "Sūkta N: Incipit". The Kannada ordinal line (॥ ಮೂರನೆಯ ಸೂಕ್ತವು ॥), the English ordinal ("The Third Sūkta") and remarks
    in parentheses are not printed; the incipit is the quoted words of the heading. A heading without number or incipit is left as it is."""
    n = 0
    def rep(m):
        nonlocal n
        cls, attrs, inner = m.groups()
        t = re.sub(r'<[^>]+>', '', inner); t = re.sub(r'॥[^॥]*॥\s*[—-]?', '', t).strip()
        mm = re.match(r'(?:.*?—\s*)?S[ūu]kta\s+(\d+)\s*(?:[—:-]\s*)?[“"‘]([^”"’]+)[”"’]', t)
        if not mm: return m.group(0)
        inc = mm.group(2).strip().rstrip('.,;'); inc = inc[:1].upper() + inc[1:]
        n += 1
        return f'<h2 class="{cls}"{attrs}>Sūkta {mm.group(1)}: {inc}</h2>'
    return _SUKTA_H.sub(rep, doc), n

def plain_sentences(doc):
    """Bold is for headings and labels only (user, Nov 26 2026).  The scan-period sessions also set whole sentences, and single words and
    names inside sentences, in bold as emphasis of their own; in print these are plain text.  Kept: a short bold run (fewer than 8 words,
    not a sentence) that OPENS its paragraph, list item or table cell: a label or run-in head."""
    def sentence(t):
        w = len(t.split()); return w >= 8 or (w >= 5 and bool(re.search(r'[.?!]["”’)]*$', t)))
    def block(m):
        open_, inner, close = m.group(1), m.group(2), m.group(3); first = [True]
        def rep(x):
            lead = first[0] and not re.sub(r'<[^>]+>|[\s"“(\[—-]', '', inner[:x.start()]); first[0] = False
            t = re.sub(r'<[^>]+>', '', x.group(1)).strip()
            return x.group(0) if lead and not sentence(t) else x.group(1)
        return open_ + _STRONG.sub(rep, inner) + close
    return re.sub(r'(<(p|li|td)\b[^>]*>)(.*?)(</\2>)', lambda m: block(re.match(r'(.*?>)(.*)(</\w+>)$', m.group(0), re.S)), doc, flags=re.S)


def stamp(doc):
    """Every PDF carries a build number and date in the footer of every page: "REVIEW COPY / build 03 · 26 Nov 2026" (REQUIREMENTS H2.7;
    user, Nov 26 2026: "I prefer you give version number … like build01").  The number counts the builds of that book (volume and
    language, read from the <title>) and is kept in publish/build_numbers.json; two copies can be told apart at a glance and a comment
    quotes "build NN, p. X"."""
    import datetime, json, pathlib
    t = re.search(r'<title>([^<]*)</title>', doc); t = t.group(1) if t else ''
    v = re.search(r'Volume (\d+)', t); key = f'vol{v.group(1) if v else "?"}_{"kan" if "Kannada" in t else "eng"}'
    f = pathlib.Path(__file__).resolve().parent / 'build_numbers.json'
    nums = json.loads(f.read_text(encoding='utf8')) if f.exists() else {}
    import sys
    if '--html-only' in sys.argv: return doc                 # a trial run without a PDF is not a build
    nums[key] = nums.get(key, 0) + 1; f.write_text(json.dumps(nums, indent=1, sort_keys=True) + '\n', encoding='utf8')
    when = datetime.datetime.now(datetime.timezone.utc).strftime('%-d %b %Y')
    css = (f'<style>@page {{ @bottom-left {{ content: "REVIEW COPY\\A build {nums[key]:02d}  ·  {when}"; white-space: pre; }} }} @page front {{ @bottom-left {{ content: none; }} }} '
           '@page :first { @bottom-left { content: none; } } @page :blank { @bottom-left { content: none; } }</style>')
    print(f'[build] {key} build {nums[key]:02d}')
    return doc.replace('</head>', css + '</head>', 1)


# ---- process remarks in brackets and parentheses (user, Dec 3 2026: "remove what is in brackets or parenthesis")
_PR1 = (r'as (?:printed|read|supplied|given|seen)(?: twice)?(?: in (?:the )?(?:source|print|text|scan))?(?: "[^"<]{0,60}")?|(?:read from|from) the image(?:[^;,)\]]*)?|small type'
        r'|mine(?: and tentative)?|my own(?: short)?(?: summary| reading| rendering)?|tentative|best[- ]effort')
_PRP = re.compile(r'\s*[(\[]\s*(?:' + _PR1 + r')(?:\s*[;,]\s*(?:' + _PR1 + r'))*\s*\.?\s*[)\]]', re.I)
_PRMARK = re.compile(r'[ \t]*(?:\[\?\]|\[sic\])')
_PRTAIL = re.compile(r'\s*,\s*(?:' + _PR1 + r')(?=\s*[)\]])', re.I)
_PRLEAD = re.compile(r'(?<=[(\[])\s*(?:' + _PR1 + r')\s*[;,]\s*', re.I)
_PRTAIL2 = re.compile(r'\s+(?:' + _PR1 + r')(?=\s*[)\]])', re.I)
_PRTAG = re.compile(r'<(em|i)>\s*[(\[]\s*(?:' + _PR1 + r')\s*[)\]]\s*</\1>', re.I)
def process_remarks(doc):
    """Every bracket or parenthesis that only says how the text was read ("as printed", "as read", "as supplied", "mine", "my own short summary",
    "read from the image; small type") goes, with its brackets; a parenthesis that also carries content ("Jai. Sū. 2-1-8, as printed") loses only the clause."""
    n = 0
    def tagfree(m):
        nonlocal n; n += 1; return ''
    doc = _PRTAG.sub(tagfree, doc)
    # editor markers: out of the print (HTML/PDF only; the md and the tsv lists keep them)
    doc = re.sub(r'\s*<strong>\s*(?:GLOSS|NOTE)\s*</strong>(?:\s*\{[^}<]*\})?', tagfree, doc)
    doc = re.sub(r'\s*\*\*(?:GLOSS|NOTE)\*\*', tagfree, doc)
    parts = re.split(r'(<[^>]*>)', doc)
    for i in range(0, len(parts), 2):
        t = parts[i]
        if '(' not in t and '[' not in t: continue
        t2, k = _PRP.subn('', t); t2, k2 = _PRTAIL.subn('', t2); t2, k3 = _PRMARK.subn('', t2); t2, k4 = _PRLEAD.subn('', t2); t2, k5 = _PRTAIL2.subn('', t2)
        n += k + k2 + k3 + k4 + k5; parts[i] = t2
    return ''.join(parts), n

_PRNOTE = re.compile(r'abbreviations key of Volume|^\s*the sentence (?:runs on|continues)|^\s*Printed: |^\s*Anuvādaka\s*$|Resuming mid-sentence|^\s*Colophon|as (?:printed|read|supplied)|garbled|unreadable|not readable|stray line|software-generated|running head|printer.s ornament|window ends|continues (?:on|in) the next|this page continues|better scan|\bdpi\b|the source.s (?:own )?(?:printed|remark)|my own|\bmine\b|tentative', re.I)
# ---- working remarks of the making inside a paragraph (Vol 3: "(grammar pages 25–30, noted briefly)", "(p. 604, top; re-read from the print)",
# "numerals checked against the print, w3.", "Line 2 flagged [accent ?]: …", "… cut off in the better scan, PDF 568"): a parenthesis or a sentence that carries
# such a mark is taken out whole; "(Grammar pages 436–438, noted briefly: the words treated are …)" keeps what follows the colon.  The .md keeps every word.
_RKEY = re.compile(r'noted briefly|\bw[234][a-z]?\b|\bv3[a-z]?\b|checked against|re-?read\b|\bas read\b|as printed|from strips|strips at|\bdpi\b|\bPDF\s*\d|\b(?:old|better|first|second|the) scans?\b|\bscans? ?\b|next batch|was missing|from the print|read (?:at|from)|zoom|page width|line width|glyph|illegible|unverified|corrected from|flat-footed|curled|(?:damaged|faint|unclear|illegible|garbled|cut off|crowded) in the print|the print is crowded|this file|flagged|\[accent ?\?\]|recorded as printed|not transcribed|mechanical from|printed = PDF|redone|working file|Kannada print|source file|given in the source|formerly given here|cut off in the scans?|not settled|Glosses of these|number is read|last number is read|my note|\\bmine\\b|tentative|characteri[sz]ed|not yet written|next session|to be viewed|to be written|I could not|my own provisional|provisional rendering|summarized in the source|faint print|numerals are faint|as the convention directs|number is not printed|the source.s own|untranslated in the source', re.I)
_RLEAD = re.compile(r'\(\s*[Gg]rammar\b[^:()<>]*(?:\([^()<>]*\))?[^:()<>]*:\s*')
_BR = re.compile(r'[ \t]*\[(?:[^\]\[<>]{0,40})\?\]')
def _tagsof(x): return ''.join(re.findall(r'<[^>]+>', x))
def _txt(x): return re.sub(r'<[^>]+>', '', x)
def _dev(x): return bool(re.search(r'[\u0900-\u097f]', x))
def _cfg_flag(doc, key, default):
    import json, pathlib
    t = re.search(r'<title>([^<]*)</title>', doc); v = re.search(r'Volume (\d+)', t.group(1)) if t else None
    f = pathlib.Path(__file__).resolve().parent.parent / f'vol{v.group(1)}' / 'pubcfg.json' if v else None
    if not (f and f.exists()): return default
    return json.loads(f.read_text(encoding='utf8')).get(key, default)
def remark_parens(doc):
    """opt-in per volume: pubcfg "strip_remarks": true (Vol 3, Dec 7 2026; to be switched on for the other volumes after the user has looked at the list of what goes)"""
    n = 0
    if not (os.environ.get('RK_STRIP') or _cfg_flag(doc, 'strip_remarks', False)): return doc, 0
    def fix_p(m):
        nonlocal n
        s0 = s = m.group(2)
        if not _RKEY.search(_txt(s)): return m.group(0)
        s = _BR.sub('', s)                                   # [accent ?] and its like
        # 1. a grammar label up to its colon: "(Grammar pages 449–450, noted briefly (corrected …): " goes, the entries stay
        s, k = _RLEAD.subn('', s); n += k
        if k:
            t = _txt(s)
            if t.count(')') > t.count('('):
                j = s.rfind(')'); s = s[:j] + s[j + 1:]
        # 2. a balanced parenthesis that carries a mark goes whole (its tags stay, so that the markup remains balanced)
        spans = []; stack = []; intag = False
        for kk, ch in enumerate(s):
            if ch == '<': intag = True
            elif ch == '>': intag = False
            elif not intag:
                if ch == '(': stack.append(kk)
                elif ch == ')' and stack:
                    j = stack.pop()
                    if not stack: spans.append((j, kk + 1))
        o = []; pos = 0
        for a, b in spans:
            seg = s[a:b]
            if _RKEY.search(_txt(seg)) and len(_txt(seg)) < 900:
                o.append(s[pos:a].rstrip(' \u00a0')); o.append(_tagsof(seg)); pos = b; n += 1
                if os.environ.get('RK_LOG'): open(os.environ['RK_LOG'], 'a', encoding='utf8').write('P\t' + _txt(seg) + '\n')
        o.append(s[pos:]); s = ''.join(o)
        # 3. a sentence that carries a mark goes whole
        parts = re.split(r'(?<=[.;!?])(?:\*|</em>|</strong>|")*\s+(?=[A-Z(\u0900-\u097f"“])', s)
        if len(parts) > 0:
            keep = []
            for q in parts:
                tq = _txt(q)
                if _RKEY.search(tq) and len(tq) < 230:
                    n += 1; keep.append(_tagsof(q))
                    if os.environ.get('RK_LOG'): open(os.environ['RK_LOG'], 'a', encoding='utf8').write('S\t' + tq + '\n')
                    continue
                if _RKEY.search(tq) and ';' in tq:                  # a long sentence: only the clauses between semicolons that carry a mark go
                    cl = re.split(r'(?<=;)\s+', q); kept = []
                    for x in cl:
                        if _RKEY.search(_txt(x)) and len(_txt(x)) < 260:
                            n += 1; kept.append(_tagsof(x))
                            if os.environ.get('RK_LOG'): open(os.environ['RK_LOG'], 'a', encoding='utf8').write('C\t' + _txt(x) + '\n')
                        else: kept.append(x)
                    q = ' '.join(y for y in kept if y.strip()); q = re.sub(r';\s*$', '.', q)
                    keep.append(q); continue
                keep.append(q)
            s = ' '.join(x for x in keep if x.strip())
        s = re.sub(r'<(em|strong|i|b)>\s*</\1>', '', s)
        s = re.sub(r'\s+([.,;:])', r'\1', s)
        return m.group(1) + s + m.group(3)
    doc = re.sub(r'(<(?:p|li)\b[^>]*>)(.*?)(</(?:p|li)>)', fix_p, doc, flags=re.S)
    return doc, n

def footnotes_off(doc):
    """pubcfg "footnotes": false -> no footnote prints (CLAUDE.md print rules: no translator comments or footnotes).  Vol 3 (Dec 7 2026): its notes are all readings and remarks of the making."""
    import json, pathlib
    t = re.search(r'<title>([^<]*)</title>', doc); v = re.search(r'Volume (\d+)', t.group(1)) if t else None
    f = pathlib.Path(__file__).resolve().parent.parent / f'vol{v.group(1)}' / 'pubcfg.json' if v else None
    if not (f and f.exists()) or json.loads(f.read_text(encoding='utf8')).get('footnotes', True): return doc, 0
    n = len(re.findall(r'<span class="fn">', doc))
    return re.sub(r'\s*<span class="fn">.*?</span>', '', doc, flags=re.S), n

def process_notes(doc):
    """Footnotes and whole note paragraphs (A1-A5, A7) that only speak of the reading or making of the text go (print/HTML only)."""
    n = 0
    def fn(m):
        nonlocal n
        if _PRNOTE.search(re.sub(r'<[^>]+>', '', m.group(0))): n += 1; return ''
        return m.group(0)
    doc = re.sub(r'\s*<span class="fn">.*?</span>', fn, doc, flags=re.S)
    def para(m):
        nonlocal n
        t = re.sub(r'<[^>]+>', '', m.group(0))
        if re.search(r'[ऀ-ॿ]', t) or not _PRNOTE.search(t): return m.group(0)
        n += 1; return ''
    doc = re.sub(r'<p>\s*<em>\s*[(\[](?:(?!</p>).)*?[)\]]\s*</em>\s*</p>\s*', para, doc, flags=re.S)
    return doc, n

_WORKNOTE = re.compile(r'<p>\s*(?:Colophon at the foot[^<]*|<strong>\s*(?:Source|Relation to earlier volumes|Page numbering|Table of contents \((?:as read|Viṣayānukramaṇike)|Closing line of the print|Progress note|Open flags|Summary of S[ūu]kta \d+ \(my note\)|End of S[ūu]kta \d+ \(my note\)|Summary of the s[ūu]kta \(from|Last leaf of the volume|Sūkta \d+ and the colophon|Volume \d+ ends here|Continuity note|Editorial note)\b.*?)</p>\s*', re.S)
def work_notes(doc):
    """The translator's working notes that stand after the preface of the old volumes (Source / Relation to earlier volumes / Page numbering / "Table of contents (as read …)" with
    its table and the italic notes after it) and the closing "Progress note" never print (user, Dec 5 2026: "vol7 preface end has too much own remarks"; md files keep them)."""
    n = 0
    def rm(m):
        nonlocal n; n += 1
        t = m.group(0); rest = ''
        return ''
    out = []; pos = 0
    for m in _WORKNOTE.finditer(doc):
        out.append(doc[pos:m.start()]); pos = m.end(); n += 1
        if re.match(r'<p>\s*<strong>\s*Progress note', m.group(0)):          # the plain paragraph that explains the progress note goes with it
            e = re.compile(r'\s*<p>(?!\s*<strong>)(?:(?!</p>).)*</p>\s*', re.S).match(doc, pos)
            if e: pos = e.end()
        if re.match(r'<p>\s*<strong>\s*Table of contents \((?:as read|Viṣayānukramaṇike)', m.group(0)):          # its table and the italic notes after it go too
            t = re.compile(r'\s*<table\b.*?</table>\s*', re.S).match(doc, pos)
            if t: pos = t.end()
            while True:
                i = re.compile(r'\s*<p>\s*<em>\s*\(.*?\)\s*</em>\s*</p>\s*', re.S).match(doc, pos)
                if not i: break
                pos = i.end()
    out.append(doc[pos:])
    return ''.join(out), n

def notes_appendix_out(doc):
    """The "Collected Notes" appendix of the old builders ("Every translator's note and editorial remark of this volume") is a list of the translator's own remarks: it does not print
    (user, Dec 5 2026), nor its entry in the contents."""
    n = 0
    h = re.search(r'<h1 class="appendix" id="notes">', doc)
    if h:
        d0 = doc.find('<div class="notes-app">', h.start())
        if d0 > 0 and d0 - h.start() < 1200:
            depth, end = 0, None
            for m in re.finditer(r'<(/?)div\b[^>]*>', doc[d0:]):
                depth += -1 if m.group(1) else 1
                if depth == 0: end = d0 + m.end(); break
            if end and '</body>' in doc[end:]: doc = doc[:h.start()] + doc[end:]; n = 1
    doc, k = re.subn(r'<li class="su"><a href="#notes">Collected Notes</a></li>', '', doc)
    doc, k2 = re.subn(r'<a href="#notes"><strong>Collected Notes</strong></a>', '', doc)
    return doc, n + k + k2

_PGHEAD = re.compile(r'<(h[2-4])([^>]*)>\s*\[?(?:Printed )?[Pp]ages? ([0-9ivxlc]+)((?:[–-][0-9ivxlc]+)?)(?:\s*\(PDF [^)<]*\))?\]?\s*(?:(\s*\((?:upper|lower)(?: half)?\))?\s*(?:—|:)\s*(.*?)|<em>\([^<]*\)</em>|\([^<)]*\))?\s*</\1>', re.S)
def page_headings(doc):
    """Safety net for every builder: a heading of the working file that is only a page of the original ("Page 221 (continued)",
    "Pages 46–47 — The Bashkala Samhita…") never prints.  It becomes the invisible page mark that feeds the footer; a title after the dash
    stays as a heading unless it only says that the text continues."""
    have = set(re.findall(r'<(?:div class="pgmark"|h3 class="pg") id="(p[0-9ivxlc]+)"', doc)); n = 0
    def rep(m):
        nonlocal n
        tag, attrs, pg, rng, half, title = m.groups()
        if half and title and re.match(r'(Sūkta \d+|Rik \d+)\b', re.sub(r'<[^>]+>', '', title)): title = ''     # 'Page 412 (lower) — Sūkta 10, Rik 7': a locator of the working file, not a title
        if 'class="pg"' in attrs: return m.group(0)                      # volbook's own page mark
        n += 1; pid = 'p' + pg; idattr = '' if pid in have else f' id="{pid}"'; have.add(pid)
        out = f'<div class="pgmark"{idattr} data-p="Kannada edition p{"p" if rng else ""}. {pg}{rng}"></div>'
        if title and not re.search(r'(^|[\s(—,])continued\)?\s*$', re.sub(r'<[^>]+>', '', title), flags=re.I): out += f'<{tag}{attrs}>{title}</{tag}>'
        return out
    doc = _PGHEAD.sub(rep, doc)
    return doc, n

_TOC = re.compile(r'(<section class="toc">\s*<h2>[^<]*</h2>)(?:\s*<p class="tocsub">[^<]*</p>)?\s*<ul[^>]*>(.*?)</ul>', re.S)
def toc_tables(doc):
    """The book's own contents page or index of sūktas, as every builder writes it (a list of links), set as the one contents table."""
    def rep(m):
        rows = []
        for li in re.finditer(r'<li class="([^"]*)">\s*<a href="(#[^"]+)">(.*?)</a>\s*</li>', m.group(2), flags=re.S):
            cls, href, label = li.groups()
            if 'su' in cls.split(): rows.append({'kind': 'head', 'html': f'<a href="{href}"><strong>{label}</strong></a>'}); continue
            nm = re.match(r'(?:.*?·\s*)?(?:Sūkta|Chapter|ಸೂಕ್ತ)\s+([\w೦-೯-]+)\s*(?:[—:.]\s*(.*))?$', re.sub(r'<[^>]+>', '', label), flags=re.S)
            rows.append({'no': nm.group(1) if nm else '', 'html': f'<a href="{href}">{label}</a>', 'href': href + ('" data-rm="1' if 'rm' in cls.split() else '')})
        return m.group(1) + contents_table(rows) if rows else m.group(0)
    return _TOC.sub(rep, doc)

_LAT = re.compile(r'[A-Za-z]{3,}')
def quotations(doc):
    """A quotation from another work, printed with a bar, holds the Sanskrit and its transliteration only (user, Nov 26 2026: "references
    from other books … should not contain the English"; "we don't need English translation in there or other such places").  The English
    rendering of the quotation that stood inside the bar is not printed; it stays in the working file.  A short reference in parentheses
    after the Sanskrit stays.  A bar without Sanskrit (a passage quoted in English) is left as it is."""
    n = 0
    def bq(m):
        nonlocal n
        inner = m.group(2)
        if not _DV.search(inner): return m.group(0)
        keep, out_en = [], []
        for part in re.split(r'(<p\b[^>]*>.*?</p>)', inner, flags=re.S):
            pm = re.match(r'(<p\b[^>]*>)(.*)(</p>)$', part, flags=re.S)
            if not pm: keep.append(part); continue
            body = pm.group(2)
            ends = [x.end() for x in re.finditer(r'</em>|</span>', body) if (x.group(0) == '</span>' or '<em class="iast">' in body[:x.start()])]
            cut = max(ends) if ends else 0
            head, tail = body[:cut], body[cut:]
            ref = re.match(r'(?:\s|<br ?/?>)*(\((?:[^()<]|<[^>]+>){0,70}\))', tail)                       # "(Taittiriya Brahmana 2-1-2-12)" stays with the Sanskrit
            if ref and cut: head += ' ' + ref.group(1); tail = tail[ref.end():]
            t = re.sub(r'^(?:\s|<br ?/?>)+|(?:\s|<br ?/?>)+$', '', tail)
            if cut == 0 and not _DV.search(body) and 'class="iast"' not in body:
                if _LAT.search(re.sub(r'<[^>]+>', '', body)): out_en.append(body); continue             # a paragraph of English only
                keep.append(part); continue
            if t and len(_LAT.findall(re.sub(r'<[^>]+>', '', t))) >= 2 and not _DV.search(t):
                out_en.append(t); head = re.sub(r'(?:\s|<br ?/?>)+$', '', head)
                if head.strip(): keep.append(pm.group(1) + head + pm.group(3))
            else: keep.append(part)
        if not out_en: return m.group(0)
        n += len(out_en)
        return m.group(1) + ''.join(keep) + '</blockquote>'            # the English of the quotation is not printed (it stays in the working file)
    doc = re.sub(r'(<blockquote(?![^>]*samhita)[^>]*>)(.*?)</blockquote>', bq, doc, flags=re.S)
    return doc, n

_KN = re.compile('[ಀ-೿]')
_KNRUN = re.compile('[ಀ-೿][ಀ-೿‌‍\\s।॥.,:;\\-–]*[ಀ-೿।॥.]|[ಀ-೿]')
def no_kannada(doc):
    """No Kannada script in the body of the English book (REQUIREMENTS B2.3; user, Nov 26 2026: "no kannada in main body at all").
    "ಆರನೆಯ ಪ್ರಕರಣ — The Sixth Chapter" keeps the English; "(ಮುನ್ನುಡಿ)" after an English word goes; any other Kannada is given in
    transliteration, italic, so that nothing is lost.  Only for a document whose language is English."""
    if not re.search(r'<html lang="en"', doc[:300]) or not _KN.search(doc): return doc, 0
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'tools' / 'translit'))
    from kannada_to_deva import kn2deva
    from add_iast import deva_to_iast
    n = 0; digits = str.maketrans('೦೧೨೩೪೫೬೭೮೯', '0123456789')
    def text(t):
        nonlocal n
        if not _KN.search(t): return t
        n += 1
        t = re.sub('[ಀ-೿][ಀ-೿\\s‌‍]*\\s+[—–-]\\s+(?=[A-Z])', '', t)             # Kannada name — English name
        t = re.sub('\\s*\\(\\s*[ಀ-೿][ಀ-೿\\s‌‍.]*\\)', '', t)                        # English (Kannada)
        t = t.translate(digits)
        return _KNRUN.sub(lambda r: '<i>' + deva_to_iast(kn2deva(r.group(0))).strip() + '</i>', t)
    parts = re.split(r'(<[^>]+>)', doc); body = False
    for k, t in enumerate(parts):
        if t.startswith('<'):
            if t.startswith('<body'): body = True
        elif body: parts[k] = text(t)
    return ''.join(parts), n

def wide_tables(doc):
    """A table must fit the page: one with many columns ran off the right edge and was cut (Vol 1; user, Nov 26 2026).  Every table of the
    text gets its number of columns as a class (cols5, cols6 …); style_footer.css sets tables of 5 columns or more in smaller type with
    fixed column widths and lets long words break."""
    n = 0
    def rep(m):
        nonlocal n
        if 'class="contents"' in m.group(1): return m.group(0)
        rows = re.findall(r'<tr\b.*?</tr>', m.group(0), flags=re.S); cols = max((len(re.findall(r'<t[dh]\b', r)) for r in rows), default=0)
        if cols >= 5: n += 1
        tag = m.group(1)
        tag = re.sub(r'class="', f'class="cols{cols} ' + ('wide ' if cols >= 5 else ''), tag, count=1) if 'class="' in tag else tag[:-1] + f' class="cols{cols}{" wide" if cols >= 5 else ""}">'
        return tag + m.group(0)[len(m.group(1)):]
    return re.sub(r'(<table\b[^>]*>).*?</table>', rep, doc, flags=re.S), n

def _match_end(doc, start, tag='section'):
    """index just after the </tag> that closes the <tag …> opening at `start` (nesting counted)"""
    depth, i = 0, start
    for m in re.finditer(r'<(/?)' + tag + r'\b[^>]*>', doc[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return start + m.end()
    return None

_SLOTHEAD = re.compile(r'<(h[1-6]|p)\b([^>]*)>')
def _tag_heads(chunk):
    """the heading elements of a slot body get the class slot-head: the embedder drops them (the frame brings its own heading); while the
    embedder is off they stay and print as before"""
    def rep(m):
        tag, at = m.group(1), m.group(2)
        if tag == 'p' and not re.search(r'class="[^"]*\bph[123]\b', at): return m.group(0)
        if 'class="' in at: at = re.sub(r'class="', 'class="slot-head ', at, count=1)
        else: at += ' class="slot-head"'
        return f'<{tag}{at}>'
    return _SLOTHEAD.sub(rep, chunk)

def mark_slots(doc):
    """Mark the four bodies that the front pages take from the volume (publish/frontmatter/order.json, kind "slot"; REQUIREMENTS A2a): each is
    a <section class="slot" data-slot="NAME"> whose headings carry the class slot-head.  NAME: contents, abbreviations, original_preface;
    `introduction` is not marked (the Introduction of Vols 1 and 5 is a long part of the text, not a front page: see the hand-over of the
    embedder).  Nothing changes in the printed book (.slot is display: contents) while the embedder is off.  Returns (doc, {name: found})."""
    found = {}
    def tag_section(doc, name, classes):
        for cls in classes:
            m = re.search(r'<section class="(' + cls + r')"([^>]*)>', doc)
            if not m: continue
            e = _match_end(doc, m.start())
            if e is None: continue
            new = f'<section class="slot {m.group(1)}" data-slot="{name}"{m.group(2)}>' + _tag_heads(doc[m.end():e])
            found[name] = True
            return doc[:m.start()] + new + doc[e:]
        return doc
    doc = tag_section(doc, 'contents', ('econtents', 'pcontents', 'toc'))
    doc = tag_section(doc, 'abbreviations', ('abbr refl', 'abbr'))
    doc = tag_section(doc, 'original_preface', ('preface',))                    # volbook: the translated preface of frontmatter_en.json
    if 'original_preface' not in found:                                         # a heading "Preface …"/"Pīṭhike" of the text, up to the next heading of the text
        m = re.search(r'<(h1|h2)\b[^>]*class="(?:part|book|chapter)[^"]*"[^>]*(?:data-orig="P[īi][ṭt]hike"[^>]*>|>\s*(?:<[^>]+>\s*)*(?:Translator\W{1,6}s\s+)?Preface\b[^<]*)', doc)
        if m:
            hend = doc.index('>', m.start()) + 1
            ends = [x.start() for x in (re.compile(r'<h1\b[^>]*class="(?:part|book)[^"]*"').search(doc, hend), re.compile(r'<h2\b[^>]*class="(?:sukta|chapter|part)[^"]*"').search(doc, hend),
                                          re.compile(r'<(?:h3|div)\b[^>]*class="(?:pg|pgmark)"[^>]*\bid="p\d+"').search(doc, hend), re.compile(r'<section\b[^>]*class="slot ').search(doc, hend)) if x]       # a slot already marked (the contents) ends the preface
            if ends:
                e = min(ends); chunk = doc[m.start():e]
                doc = doc[:m.start()] + '<section class="slot" data-slot="original_preface">' + _tag_heads(chunk) + '</section>' + doc[e:]
                found['original_preface'] = True
    if 'contents' not in found:                                                 # old builders: the translated contents is a heading "Table of Contents" of the text with the table under it
        m = re.search(r'<h2\b[^>]*class="chapter[^"]*"[^>]*>\s*(?:<[^>]+>\s*)*Table of Contents\b[^<]*(?:<[^>]+>[^<]*)*?</h2>', doc)
        if m and re.search(r'<table\b[^>]*class="contents"', doc[m.end():m.end() + 400000].split('<h2', 1)[0]):
            nxt = re.compile(r'<h[12]\b').search(doc, m.end()); e = nxt.start() if nxt else None
            if e: doc = doc[:m.start()] + '<section class="slot" data-slot="contents">' + _tag_heads(doc[m.start():e]) + '</section>' + doc[e:]; found['contents'] = True
    return doc, found

_BL_HEAD = re.compile(r'(<h[12] class="(?:[^"]*\s)?(?:sukta|part|book|chapter)(?:\s[^"]*)?")([^>]*>)(.*?)(</h[12]>)', re.S)
def backlinks(doc):
    """A small link "↑ Contents" in the corner of every Maṇḍala/adhyāya/sūkta heading, back to the start of the contents (user, Nov 28 2026,
    REQUIREMENTS A4 rule 2).  The link sits inside the heading (position: relative in style_footer.css), so the bookmark label is kept apart
    in data-bm (the plain text of the heading) and the heading's own text is untouched.  Nothing is done in a book without a contents table."""
    t = doc.find('<table class="contents"')
    if t < 0: return doc, 0
    # the target is the table itself: the front-page embedder takes the contents out of its <section> and puts it into its own frame, and an id on
    # that section would be lost; the table survives in both cases
    doc = doc.replace('<table class="contents"', '<table id="contents-top" class="contents"', 1); target = 'contents-top'
    n = [0]
    def rep(m):
        if 'toplink' in m.group(3) or 'data-bm' in m.group(2): return m.group(0)
        n[0] += 1
        plain = html.escape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(3))).strip(), quote=True)
        return f'{m.group(1)[:-1]} hl"{m.group(2)[:-1]} data-bm="{plain}">{m.group(3)}<a class="toplink" href="#{target}">↑ Contents</a>{m.group(4)}'
    return _BL_HEAD.sub(rep, doc), n[0]

def generated_to_end(doc):
    """A list that a builder generates from its own headings (index of sūktas/Ṛks, "Contents" made by us) never stands in the front matter (user,
    Nov 28 2026, REQUIREMENTS A4 rule 19): the builders mark it <section class="toc gen">; it is moved to the end of the book as
    <section class="toc endtoc"> headed "Contents of this book".  The original's own contents (translated, with the pages of this book) is the one
    printed in front; it is another section and is not touched.  Returns (doc, number moved)."""
    moved = []
    def take(m):
        moved.append(re.sub(r'<h2>[^<]*</h2>', '<h2>Contents of this book</h2>', m.group(0), count=1).replace('class="toc gen"', 'class="toc endtoc"', 1)); return ''
    doc = re.sub(r'<section class="toc gen">.*?</section>', take, doc, flags=re.S)
    if moved:
        i = doc.rindex('</body>') if '</body>' in doc else len(doc)
        doc = doc[:i] + '\n'.join(moved) + '\n' + doc[i:]
    return doc, len(moved)

_WM_LABEL = re.compile(r'<p[^>]*>\s*(?:<strong>)?\s*॥\s*(?:Prati-?padārthaḥ|प्रतिपदार्थः)[^॥<]*॥[^<]*(?:</strong>)?(.*?)</p>', re.S)      # "॥ Prati-padārthaḥ ॥", "॥ Prati-padārthaḥ (Rik 2-6) ॥", "॥ प्रतिपदार्थः ॥ — Pratipadārtha of Rik 81.1"
_WM_INLINE = re.compile(r'<p(?: [^>]*)?>\s*(?:<strong>)?Pratipadārtha([^<:—]{0,80}?)[:.]?(?:</strong>)?((?:\s*<span class="fn">.*?</span>|\s*<em>[^<]*</em>)*)\s*(\([^()<]{0,100}\))?\s*[—:\-.]?\s*(?:…\s*)?(.*?)</p>', re.S)   # label and words in one paragraph (Vols 3–7, 23, 28, 30)
_WM_LABEL2 = re.compile(r'<p[^>]*>\s*<strong>\s*प्रतिपदार्थ\s*\(Prati-?padārtha\)\s*</strong>((?:\s*<span class="fn">.*?</span>)*)\s*</p>')      # Vols 12, 14: bold label paragraph, the entries in the next paragraph
_WM_INLINE2 = re.compile(r'<p>\s*<strong>\s*प्रतिपदार्थ\s*\(Prati-?padārtha\)\s*</strong>[ \t]*(?!<span class="fn">)(?=[^<\s(]|\()((?:(?!</p>).)+?)</p>', re.S)
_WM_HEAD = re.compile(r'(<h[1-6][^>]*>)\s*प्रतिपदार्थ\s*\(Prati-?padārtha\)\s*(</h[1-6]>)')
_TAILFN = re.compile(r'((?:\s*<span class="fn">.*?</span>)+)\s*$', re.S)
_ENTRY_SPLIT = re.compile(r';\s+(?=(?:\([^()]{1,40}\)\s*)?(?:<[^>]+>)*[^;—<>]{1,70}?(?:</[^>]+>)*\s+—\s)')              # a "; " that opens the next "word — meaning"
_DASH_SPLIT = re.compile(r'\s+-\s+(?=[(ऀ-ॿ<])')                                                          # " - " before the next Devanagari word (list items run together on a continued page)
_DOT_SPLIT = re.compile(r'(?<=[.!?)])\s+(?=(?:<[^>]+>)*[ऀ-ॿ][^<—]{0,60}?(?:\(<em>[^<]*</em>\)\s*)?[—-])')                # Vols 12, 14: ". " before the next 'Devanagari (iast) — meaning'
_COLON_SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-ZĀĪŪṚṜḶŚṢṆṬḌÑ][^.:<;]{0,40}:\s)')                                 # Vol 14 (later part): "Word: meaning. Word: meaning."
_DEVA_SPLIT = re.compile(r';\s+(?=[(ऀ-ॿ])')                                                              # "; " before the next Devanagari word (Vol 3: "word meaning; word meaning")
_WM_LABEL_TEXT = '<p class="rik-title"><strong>Word Meaning</strong>%s</p>'
def _wm_items(html):
    """the entries of a word-meaning paragraph, in order, text unchanged: separated by ' | ' (Vols 1–3), by ' - ' before a Devanagari word (continued pages),
    by '; ' before the next 'word — meaning', or by '; ' before the next Devanagari word."""
    html = html.strip()
    if html.startswith('"') or html.startswith('“'): html = html[1:]
    if html.endswith('"') or html.endswith('”'): html = html[:-1]
    for sp in (None, _DASH_SPLIT, _ENTRY_SPLIT, _DEVA_SPLIT, _DOT_SPLIT, _COLON_SPLIT):
        parts = html.split(' | ') if sp is None else sp.split(html)
        if len(parts) >= 2: break
    return [x.strip().rstrip(';').strip() for x in parts if x.strip()]
def word_meanings(doc):
    """The word-to-word meanings (REQUIREMENTS N3 part 5, N4 rule 4, A4 rule 20): the printed label is "Word Meaning" (user, Dec 1 2026, rule 26; it was "Word-to-word meaning" on Nov 30), not the working label
    (प्रतिपदार्थ (Pratipadārtha), "॥ Prati-padārthaḥ ॥", "Pratipadārtha"), and the words stand one per line, as a list, in the order of the original,
    the text unchanged.  A heading of the new layout is only relabelled (a list follows it); a list that follows an old-layout label is only relabelled;
    a paragraph of entries (separated by " | " or "; ") becomes the list; notes at its end stay after the list.  Returns (doc, number of lists made)."""
    n = [0]
    doc = _WM_INLINE2.sub(lambda m: '<p class="only-strong"><strong>प्रतिपदार्थ (Pratipadārtha)</strong></p><p>' + m.group(1).lstrip() + '</p>', doc)      # Vol 12: label and entries in one paragraph
    doc = _WM_HEAD.sub(lambda m: m.group(1) + 'Word Meaning' + m.group(2), doc)
    def listing(entries_html):
        t = _TAILFN.search(entries_html); tail = t.group(1).strip() if t else ''
        if t: entries_html = entries_html[:t.start()]
        items = _wm_items(entries_html)
        if len(items) < 2: return None
        n[0] += 1
        return '<ul class="wm">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>' + (f'<p>{tail}</p>' if tail else '')
    out, pos = [], 0
    for m in sorted(list(_WM_LABEL.finditer(doc)) + list(_WM_LABEL2.finditer(doc)) + list(_WM_INLINE.finditer(doc)), key=lambda m: m.start()):
        if m.start() < pos: continue
        if m.re is _WM_INLINE:
            lst = listing(m.group(4))
            if not lst: continue
            suffix = ' ' + m.group(1).strip() if m.group(1).strip().startswith('(') else (' ' + m.group(3) if m.group(3) else '')
            out.append(doc[pos:m.start()]); out.append(_WM_LABEL_TEXT % (suffix + (m.group(2) or '')) + lst); pos = m.end(); continue
        rest = m.group(1); label = _WM_LABEL_TEXT % (rest if rest.strip() else '')
        nx = re.compile(r'(?:\s*<div class="pgmark"[^>]*></div>)*\s*(<ul\b|<p(?: [^>]*)?>(.*?)</p>)', re.S).match(doc, m.end())
        if m.re is not _WM_LABEL2 and (' | ' in rest or ('—' in rest and len(rest) > 200)):                                            # entries inside the label paragraph itself
            lst = listing(rest); out.append(doc[pos:m.start()]); out.append(_WM_LABEL_TEXT % '' + (lst or rest)); pos = m.end(); continue
        if nx and nx.group(1).startswith('<ul'): out.append(doc[pos:m.start()]); out.append(label); pos = m.end(); continue
        lst = listing(nx.group(2)) if nx and nx.group(2) else None
        if lst: out.append(doc[pos:m.start()]); out.append(label + lst); pos = nx.end()
    out.append(doc[pos:])
    return _WM_LABEL2.sub(lambda m: _WM_LABEL_TEXT % m.group(1), ''.join(out)), n[0]       # a Vol 12/14 label whose entries could not be set as a list is still printed as "Word Meaning"

_GR_LABEL = re.compile(r'<p(?: class="[^"]*")?>\s*(?:<strong>|<em>)?\s*(?:॥\s*)?(?:व्याकरणप्रक्रिया|Vyākaraṇa-prakriyā|Grammar\b)[^<]{0,80}(?:</strong>|</em>)?[^<]{0,80}(?:<span class="fn">.*?</span>)?[^<]{0,40}</p>'
                       r'|<h[3-6][^>]*>\s*(?:॥\s*)?(?:व्याकरणप्रक्रिया|Vyākaraṇa-prakriyā|Grammar\b)[^<]{0,80}</h[3-6]>|<p class="rik-title"><strong>Grammar[^<]*</strong></p>', re.S)
_GR_END = re.compile(r'<p class="rik-title">|<h[1-6](?![^>]*class="pg")|<blockquote|<section|<p class="only-strong">', re.S)
_GR_HEAD = (r'(?:<strong>)?\s*(?:[ऀ-ॿ][ऀ-ॿ\s]*?(?:\s*\((?:<em>)?[^<()]{1,40}(?:</em>)?\))?|<em>[^<]{2,40}</em>(?:\s*\([^<()]{1,40}\))?)\s*(?:</strong>)?\s*[—–]\s')
_GR_RUNIN = re.compile(r'(?<=\)),\s+(?=[ऀ-ॿ][ऀ-ॿ\s]*\s*\(<em>)|(?<=</span>),\s+(?=[ऀ-ॿ][ऀ-ॿ\s]*\s*\(<em>)')
_GR_LATIN = re.compile(r'(?:(?<=^)|(?<=[.;] ))<em>[^<]{2,30}</em>\s*\((?:root|the root|a |an |from|vocative|[a-z])')
_GR_FIRST = re.compile(r'(?<=: )[ऀ-ॿ][ऀ-ॿ\s]*\s*\(<em>')
_GR_START = re.compile(r'^' + _GR_HEAD); _GR_INNER = re.compile(r'(?<=[.;?!)”"] )' + _GR_HEAD)
def grammar_lists(doc):
    """A4 rule 32 (user, Dec 3 2026): the grammatical tail of a Ṛk is printed like the word meanings, one word per line.  The label is one title,
    "Grammar (Vyākaraṇa-prakriyā)" (REQUIREMENTS N3); the paragraphs and bullets after it that open with a headword and a dash (Devanagari, with or without its
    transliteration, or an italic Latin word) become the items of a list `ul.gr`, an entry run into the paragraph before it is split off, the text is not changed
    (the headword is only set plain).  A paragraph that opens with no headword (a summary "Words treated: …", a note) stays where it is, after the list.
    A section with no such entry is only relabelled.  Returns (doc, number of lists made)."""
    out, pos, n = [], 0, [0]
    for m in _GR_LABEL.finditer(doc):
        if m.start() < pos: continue
        e = _GR_END.search(doc, m.end()); end = e.start() if e else len(doc)
        body = doc[m.end():end]; items, rest, pre = [], [], []; last_end = 0
        for b in re.finditer(r'<ul\b[^>]*>(.*?)</ul>|<p(?: [^>]*)?>(.*?)</p>|<div class="pgmark"[^>]*></div>|<h3 class="pg".*?</h3>', body, re.S):
            t = b.group(0); last_end = b.end()
            if b.group(1) is not None:
                items += [re.sub(r'^(<strong>)?(.*?)(</strong>)?(\s*[—–])', r'\2\4', x.strip(), count=1, flags=re.S) for x in re.findall(r'<li>(.*?)</li>', b.group(1), re.S)]
            elif b.group(2) is not None:
                txt = b.group(2).strip(); cuts = [0] if _GR_START.match(txt) else []
                cuts += [x.start() for x in _GR_INNER.finditer(txt)]
                run = [x.end() for x in _GR_RUNIN.finditer(txt)]               # "word (iast) (analysis), word (iast) (analysis), …": the entries of a summary paragraph
                if not cuts and len(run) >= 2: cuts = [_GR_FIRST.search(txt).start()] + run if _GR_FIRST.search(txt) else run
                lat = [x.start() for x in _GR_LATIN.finditer(txt)]                 # "<em>Ihi</em> (root …). <em>Somakāmam</em> (…); …": italic Latin heads, "word (analysis)"
                if not cuts and len(lat) >= 2: cuts = lat
                if not cuts: rest.append(t); continue
                if cuts[0] != 0: pre.append('<p>' + txt[:cuts[0]].strip() + '</p>')
                cuts.append(len(txt))
                for a, z in zip(cuts, cuts[1:]):
                    items.append(re.sub(r'^<strong>(.*?)</strong>', r'\1', re.sub(r',\s*$', '', txt[a:z].strip()), count=1, flags=re.S))
            else: rest.append(t)
        if not e: end = m.end() + last_end          # the last section of the book: what stands after its last element (closing tags) stays
        title = '<p class="rik-title"><strong>Grammar (Vyākaraṇa-prakriyā)</strong></p>'
        if not items: out.append(doc[pos:m.start()]); out.append(title); pos = m.end(); continue
        n[0] += 1
        out.append(doc[pos:m.start()]); out.append(title + ''.join(pre) + '<ul class="gr">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>' + ''.join(rest)); pos = end
    out.append(doc[pos:])
    return ''.join(out), n[0]

def iast_nasals(doc):
    """A4 rule 36 (user, Dec 6 2026): in every IAST the anusvāra before a stop is the nasal of its class (iṃdra -> indra; saṃhitā, saṃskṛta, yaṃ natvā stay).
    The same function that makes the IAST (tools/translit/add_iast.py nasal_class) is applied to the text nodes of the finished HTML, so the transliterations that
    stand in the English files (italic IAST, word meanings, quotations, words taken from ⟦⟧) are changed too; tags, attributes, style and script are not touched.
    Returns (doc, number of words changed)."""
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'tools' / 'translit'))
    from add_iast import nasal_class
    n = 0; skip = False; parts = re.split(r'(<[^>]*>)', doc)
    for k, t in enumerate(parts):
        if k % 2:
            m = re.match(r'<(/?)(style|script)\b', t, re.I)
            if m: skip = not m.group(1)
            continue
        if skip or 'ṃ' not in t: continue
        t2 = nasal_class(t)
        if t2 != t: n += len(re.findall('ṃ(?=[kgcjṭḍtdpb])', t)); parts[k] = t2
    return ''.join(parts), n

def rik_design(doc):
    """A4 rules 34-35 (docs/design/RIK_DESIGN.md): the uniform Ṛk (header Ṛk M.S.R, titled sections, Sanskrit blocks in the template of Vol 2, the two English texts under
    the Sāyaṇa block, no working label) and the details block of every sūkta; publish/rikprint.py.  Returns (doc, a one-line report)."""
    import importlib, sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    rp = importlib.import_module('rikprint')
    doc, st = rp.restructure(doc)
    return doc, ', '.join(f'{k} {v}' for k, v in st.items()) or 'nothing found'

def fix(doc, quiet=False, stamp_it=True):
    """Every print rule that holds for all volumes (docs/REQUIREMENTS.md, A4 "Print rules"), applied to the finished HTML of any builder.
    Prints one line of counts, so that each build shows what was done."""
    c = {}
    if stamp_it: doc = stamp(doc)
    doc, c['page headings out of the body'] = page_headings(doc)
    doc, c['printed English of the edition not printed'] = printed_english(doc)
    doc, c['working notes removed'] = work_notes(doc)
    doc, c['process remarks in brackets removed'] = process_remarks(doc)
    doc, c['working remarks in parentheses removed'] = remark_parens(doc)
    doc, c['footnotes not printed (pubcfg footnotes: false)'] = footnotes_off(doc)
    doc, c['making-notes removed'] = process_notes(doc)
    doc, c['collected-notes appendix removed'] = notes_appendix_out(doc)
    doc, c['Sūkta headings in one form'] = sukta_titles(doc)
    doc, c['Ṛk section titles'], c['word-meaning lists'] = rik_titles(doc)
    b0 = doc.count('<strong>'); doc = plain_sentences(doc); c['bold sentences and words set plain'] = b0 - doc.count('<strong>')
    doc = label_paragraphs(doc); c['label paragraphs'] = doc.count('<p class="only-strong">')
    doc, c['word-meaning lists made'] = word_meanings(doc)
    doc, c['grammar lists made'] = grammar_lists(doc)
    doc, jh = join_over_headings(doc)
    doc = join_page_turns(doc); c['paragraphs joined over a page turn'] = doc.count('<span class="pgmark"'); c['joined over a heading'] = jh
    doc, c['generated lists moved to the end'] = generated_to_end(doc)
    doc = toc_tables(contents_sections(doc)); c['contents tables'] = doc.count('<table class="contents">')
    doc = lists(doc); c['lists continued'] = doc.count('<ol class="cont"')
    doc = headings(doc); c['two-line headings'] = doc.count('class="ht1"')
    doc, c['back-links to the contents'] = backlinks(doc)
    doc = sanskrit(doc); c['transliterations on their own line'] = doc.count('<em class="iast">')
    doc, c['English of quotations not printed'] = quotations(doc)
    doc, c['rik design'] = rik_design(doc)
    doc, lr = layers(doc)
    if lr != 'all three': c['layers'] = lr
    doc, c['Kannada-script places'] = no_kannada(doc)
    doc, c['wide tables fitted'] = wide_tables(doc)
    doc, c['IAST nasals before a stop set to the class nasal (rule 36)'] = iast_nasals(doc)
    import rikprint as _rp
    c['working labels left in a label position (0 wanted)'] = _rp.leftover_labels(doc); c['Ṛk headers not of the form Ṛk M.S.R (0 wanted)'] = _rp.rik_headers_wrong(doc)
    c['IAST ṃ before a stop left in the text (0 wanted)'] = len(re.findall('ṃ(?=[kgcjṭḍtdpb])', ''.join(re.split(r'<[^>]*>', re.sub(r'<(style|script)\b.*?</\1>', '', doc, flags=re.S)))))
    doc, sl = mark_slots(doc); c['front-page slots marked'] = ','.join(sorted(sl)) or 'none'
    if not quiet: print('[printfix] ' + '; '.join(f'{k} {v}' for k, v in c.items()))
    return _embed(doc)

def _embed(doc):
    """The front pages of publish/frontmatter/order.json are put in place by publish/frontmatter/embed.py; it does nothing unless that file has
    "embed": true (the user's master switch), so no volume's PDF changes until he turns it on."""
    import importlib.util, pathlib
    f = pathlib.Path(__file__).resolve().parent / 'frontmatter' / 'embed.py'
    if not f.exists(): return doc
    spec = importlib.util.spec_from_file_location('fm_embed', f); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.embed(doc)
