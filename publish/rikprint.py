"""The uniform look of every Ṛk and of every sūkta opening (REQUIREMENTS A4 rules 34-36; specification docs/design/RIK_DESIGN.md, mock docs/design/rik/).

Applied by printfix.fix() to the finished HTML of any builder (volbook.py: h4 "Ṛk N", h5 titles, blockquote.samhita with span.ak;
old builders of Vols 1-10: bold labels "॥ … ॥", blockquotes, locator headings "Rik N", no Ṛk heading at all).  One step brings every form to one structure:

  <section class="rk">  <h4 class="rk-no">Ṛk M.S.R</h4>
      <div class="rk-sec"><p class="rk-title">Saṃhitā Pāṭha</p><div class="dev sam">…</div><div class="tr">…</div></div> …
  <section class="sk-open"> the details of the sūkta (staircase block) </section>   (between the sūkta's introduction and its Ṛk 1)

No word of the text is changed: blocks are re-wrapped, the old letter-spacing wrappers (span.ak), the em.iast wrappers and the working labels are taken off,
the particulars that the English file runs on at the end of the introduction (or leaves as plain lines) are removed because the block carries them.
The block is made from the volume's own Kannada text (volN/Rigveda_Samhita_VolN_Kannada_Text.md) through the project's transliteration; a missing particular
is left out and counted, nothing is invented."""
import re, sys, json, pathlib, html as _html
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / 'tools' / 'translit'))

# ---- the position of the sūkta's details block (user, Dec 6 2026): after the introduction and directly before Ṛk 1, as in the original.
OPENING_AFTER_INTRO = True          # False: directly after the sūkta heading, before the introduction

_DV = re.compile('[ऀ-ॿ]')
_LAT = re.compile('[A-Za-zāīūṛṝḷṃḥśṣṇṭḍñṅ]')
_FN = re.compile(r'\s*<span class="fn">.*?</span>', re.S)
def plain(s): return re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

# ---- the printed titles (A4 rules 26, 34, 35)
TITLES = {'sam': 'Saṃhitā Pāṭha', 'pad': 'Pada Pāṭha', 'bh': 'Sāyaṇa Bhāṣya', 'wm': 'Word Meaning', 'pr': 'Purport', 'sp': 'Special Topics', 'gr': 'Grammar (Vyākaraṇa-prakriyā)'}
_ALIAS = [('sam', r'संहिता(?:पाठः|खण्डः)|Sa[ṃm]hit[āa](?:-?\s?p[āa][ṭt]ha[ḥh]?| text)?'), ('pad', r'पदपाठः|Pada-?\s?p[āa][ṭt]ha[ḥh]?'),
          ('bh', r'सायणभाष्यम्|S[āa]ya[ṇn]a(?:-?\s?bh[āa][ṣs]yam?|.s bh[āa][ṣs]ya)'), ('wm', r'प्रतिपदार्थ[ः]?(?:\s*\(Prati-?padārtha\))?|Word Meaning|Prati-?\s?pad[āa]rtha[ḥh]?'),
          ('pr', r'भावार्थ[ः]?(?:\s*\(Bhāvārtha\))?|Bh[āa]v[āa]rtha[ḥh]?|Purport'), ('sp', r'विशेषविषयगळु(?:\s*\(Special Topics\))?|Vi[śs]e[ṣs]a-?vi[ṣs]ayagaḷu|Special Topics'),
          ('gr', r'व्याकरणप्रक्रिया|Grammar\b(?:\s*\(Vyākaraṇa-prakriyā\))?|Vyākaraṇa-prakriyā')]
_ALIAS = [(k, re.compile('(?:' + rx + ')', re.I)) for k, rx in _ALIAS]
_SUBL = [('gistbh', re.compile(r'Gist of the b[hḥ]āṣya', re.I)), ('kc', re.compile(r'(?:Anuv[āa]da(?:\s*\([^)]*\))?|Translation(?:\s*\(Anuv[āa]da\))?)\s*:?', re.I))]
def _label_key(text, allow_gist=False):
    t = re.sub(r'^\s*॥\s*|\s*॥\s*$', '', plain(_FN.sub('', text))).strip()
    t = re.sub(r'\s*॥\s*', ' ', t).strip()
    if not t or len(t) > 120: return None, None
    for k, rx in _ALIAS:
        m = rx.match(t)
        if m and (not t[m.end():].strip() or re.match(r'^\s*:?\s*$', t[m.end():]) or re.match(r'^\s*[—–(\-]', t[m.end():])):
            return k, (re.search(r'(?:R[iṛ]|Ṛ)k\s+(\d+)\.(\d+)', t) or None)
    if allow_gist and t == 'Gist': return 'pr', None
    return None, None
def _sub_key(text):
    t = plain(_FN.sub('', text)).strip()
    for k, rx in _SUBL:
        if rx.fullmatch(t): return k
    return None

# ---- tokens
_TOK = re.compile(r'(?P<mark><div class="pgmark"[^>]*></div>|<h3 class="pg"[^>]*>.*?</h3>)|<(?P<tag>h[1-6]|p|blockquote|ul|ol|table)\b(?P<at>[^>]*)>(?P<in>.*?)</(?P=tag)>|(?P<other><[^>]+>)', re.S)
class T:
    __slots__ = ('kind', 'tag', 'at', 'inner', 'raw')
    def __init__(s, kind, raw, tag='', at='', inner=''): s.kind, s.raw, s.tag, s.at, s.inner = kind, raw, tag, at, inner
def tokenize(doc):
    out, pos = [], 0
    for m in _TOK.finditer(doc):
        if m.start() > pos: out.append(T('text', doc[pos:m.start()]))
        if m.group('mark'): out.append(T('mark', m.group(0)))
        elif m.group('tag'): out.append(T('blk', m.group(0), m.group('tag'), m.group('at'), m.group('in')))
        else: out.append(T('other', m.group(0)))
        pos = m.end()
    if pos < len(doc): out.append(T('text', doc[pos:]))
    return out

_ORD = {w: i + 1 for i, w in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth Thirteenth Fourteenth Fifteenth Sixteenth Seventeenth Eighteenth Nineteenth Twentieth'.split())}
_H_SUKTA = re.compile(r'^(?:Page \d+[^—]*—\s*)?S[ūu]kta\s+(\d+)\b(?!\s*,\s*(?:R[iṛ]|Ṛ)k)(?:\s*,\s*(?:The\s+)?(\w+)\s+Mantra)?(?:\s*\((?:Maṇḍala|Mandala)\s+(\d+)\))?')
_H_SUKTA_RK = re.compile(r'^S[ūu]kta\s+(\d+)\s*,\s*(?:R[iṛ]|Ṛ)k\s+(\d+(?:\s*[–-]\s*\d+)?)\s*$')
_H_RK = re.compile(r'^(?:R[iṛ]|Ṛ)k\s+(\d+(?:\s*[–-]\s*\d+)?)\b\s*(\(?continued\)?)?(\s*:.*)?$', re.I)
def _heading(t):
    """('sukta', n, mandala) | ('rk', sukta|None, rk) | ('cont', None, rk) | None"""
    if t.tag not in ('h1', 'h2', 'h3', 'h4'): return None
    tx = plain(t.inner); tx = re.sub(r'↑ Contents$', '', tx).strip()
    m = _H_SUKTA_RK.match(tx)
    if m: return ('rk', int(m.group(1)), re.sub(r'\s', '', m.group(2)))
    m = _H_RK.match(tx)
    if m and t.tag in ('h3', 'h4'): return ('cont' if (m.group(2) or m.group(3)) else 'rk', None, re.sub(r'\s', '', m.group(1)).replace('–', '–'))
    m = _H_SUKTA.match(tx)
    if m and t.tag in ('h2', 'h3'):
        ordn = _ORD.get(m.group(2) or '', 0) if m.group(2) else 0
        mand = m.group(3) or (re.search(r'data-short="Maṇḍala (\d+)', t.at) or [None, None])[1]
        if m.group(2) and ordn > 1: return ('rk', int(m.group(1)), str(ordn))
        return ('sukta', int(m.group(1)), mand)
    return None

_LOC = re.compile(r'^(?:Page \d+[^—]*—\s*)?(?:R[iṛ]k\b|S[ūu]kta\s+\d+,|Vyākaraṇa-prakriyā for R[iṛ]k|Special topics on R[iṛ]k|Patron)')
_LOC_A = re.compile(r'S[ūu]kta\s+\d+,\s*(?:R[iṛ]k\s+(\d+)|(?:The\s+)?(\w+)\s+Mantra)|R[iṛ]k\s+(?:\d+\.)?(\d+)\b(?!\s*(?:grammar|:\s*grammar))')
def _loc_addr(tx):
    """a locator heading of the working file of Vols 1-10 ('Rik 3.8 grammar concluded; Sūkta 3, Third Mantra: Saṃhitā, Pada, Sāyaṇa-bhāṣya (opening)'): the Ṛk number it names last, or None"""
    r = None
    for m in _LOC_A.finditer(tx.split(':')[0] if re.match(r'^R[iṛ]k\s+\d+(?:\.\d+)?\s*:', tx) else tx):
        r = m.group(1) or m.group(3) or (str(_ORD[m.group(2)]) if m.group(2) in _ORD else None) or r
    return r

# ---- the particulars of a sūkta, from the volume's Kannada text
_KD = str.maketrans('೦೧೨೩೪೫೬೭೮೯', '0123456789')
_cache = {}
_KF = r'[^\s॥।—–_:\-೦-೯]+\s*[—–_:\-]*\s*'
_L1 = re.compile(r'^[॥।\s]*' + _KF + r'([೦-೯]+)\s*[॥।]\s*' + _KF + r'([೦-೯]+)\s*[॥।]\s*' + _KF + r'([೦-೯]+)')
_L2 = re.compile(r'^[॥।\s]*' + _KF + r'([೦-೯]+)\s*[॥।]\s*' + _KF + r'([೦-೯]+)\s*[॥।]\s*' + _KF + r'([೦-೯][೦-೯\s,\-–]*)')
def _val(s):
    s = s.strip()
    m = re.match(r'^[॥।\s]*([^\s—–_:\-೦-೯]{1,14})\s*[—–_:\-]+\s*', s)           # the key (also where the print misspells it) up to the dash
    if m: s = s[m.end():]
    return re.sub(r'\s*\n\s*', '\n', re.sub(r'[\s॥।]+$', '', s)).strip()
def particulars(vol):
    """{(mandala, sukta): dict(mandala, anuvaka, sukta, astaka, adhyaya, varga, nrk, rishi, devata, chandas)} read from volN/Rigveda_Samhita_VolN_Kannada_Text.md:
    the six lines that open a sūkta ('॥ ಮಂಡಲ—೩ ॥ ಅನುವಾಕ—೪ ॥ ಸೂಕ್ತ—೪೨ ॥', '॥ ಅಷ್ಟಕ—೩ ॥ ಅಧ್ಯಾಯ—೩ ॥ ವರ್ಗ—೫, ೬ ॥', the number of Ṛks, ಋಷಿಃ, ದೇವತಾ, ಛಂದಃ).  The lines are
    found by their shape (a key, a dash and a Kannada numeral, three times), not by the spelling of the keys, which the print misspells in places (ಸುಂಡಲ, ಅನುಪಾಕ, ನರ್ಗ,
    ಸೂಕದಲ್ಲಿರುವ); the values are what stands in the volume, nothing is corrected.  Values stay Kannada here."""
    if vol in _cache: return _cache[vol]
    res = {}; second = []; f = ROOT / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_Kannada_Text.md'
    if f.exists():
        raw = f.read_text(encoding='utf8').split('\n')
        L = []
        for x in raw:       # the six lines run on in one line in places (Vol 3, sūktas 21, 22): split before each new part
            x = re.sub(r'^[>\s]+', '', x).strip()
            L.extend(y.strip() for y in re.split(r'\s{2,}(?=॥|ಋಷಿ|ದೇವತಾ|ಛಂದ)', x)) if re.match(r'^॥\s*[^\s॥]{2,14}\s*[-–—_:]+\s*[೦-೯]+\s*॥', x) else L.append(x)
        for i, l in enumerate(L):
            m = _L1.match(l)
            if not m or i + 1 >= len(L): continue
            a = _L2.match(L[i + 1])
            if not a: continue
            tt = None
            for k2 in (i - 1, i - 2):
                if k2 >= 0:
                    tm = re.match(r'^(?:##\s*)?ಸೂಕ್ತ\s*[—–_-]?\s*([೦-೯]+)\.?(?:\s*\(ಮಂಡಲ\s*([೦-೯]+)\))?\s*$', L[k2])
                    if tm: tt = tm; break
            d = dict(mandala=m.group(1), anuvaka=m.group(2), sukta=(tt.group(1) if tt else m.group(3)), _key=(m.group(1).translate(_KD), (tt.group(1) if tt else m.group(3)).translate(_KD)),
                     astaka=a.group(1), adhyaya=a.group(2), varga=re.sub(r'[\s,\-–]+$', '', a.group(3)).strip())
            j = i + 2; blk = []
            while j < len(L) and L[j] and len(blk) < 9 and not re.search(r'ಸಂಹಿತಾಪಾಠ|ಸಂಹಿತಾಪ್ರಬಂಧ|^[#*\[<]', L[j]): blk.append(L[j]); j += 1
            if blk:
                n = re.search(r'([೦-೯][೦-೯\s,\-–]*)\s*[॥।]*\s*$', blk[0])
                if n: d['nrk'] = n.group(1).strip()
                rest = blk[1:]; txt = '\n'.join(rest)
                kd = re.search(r'ದೇವತಾ', txt); kc = re.search(r'ಛಂದ', txt)
                if kd and kc and kd.start() < kc.start():
                    d['rishi'] = _val(txt[:kd.start()]); d['devata'] = _val(txt[kd.start():kc.start()]); d['chandas'] = _val(txt[kc.start():])
                elif len(rest) == 3: d['rishi'], d['devata'], d['chandas'] = (_val(x) for x in rest)
                elif rest: d['rishi'] = _val(rest[0])
            res.setdefault(d['_key'], d)
            k2 = (m.group(1).translate(_KD), m.group(3).translate(_KD))
            if k2 != d['_key']: second.append((k2, d))          # the print's two numbers of one sūkta disagree: the sūkta number of the block line is a second key, used only where no sūkta has it as its own
        for k2, d in second: res.setdefault(k2, d)
    _cache[vol] = res; return res

def _neat(v, deva, iast):
    return iast(deva(v))
def opening_block(d, stats):
    """the staircase block of the details of a sūkta (Devanagari from the Kannada by the project's transliteration; the number of Ṛks in English)"""
    from kannada_to_deva import kn2deva
    from add_iast import deva_to_iast
    dv = lambda s: kn2deva(s).strip()
    def en(s):
        t = deva_to_iast(kn2deva(s)).replace('|', '|').strip()
        t = re.sub(r'\s*\n\s*', ' ', t)
        t = re.sub(r"(?<=\w)ḥ(?=\W|$)", '', t) if not re.search(r'\d', t) else re.sub(r"(?<=[a-zāīūṛṣṭṇ])ḥ(?=\s|$|,|\.)", '', t)
        return ' '.join(w[:1].upper() + w[1:] for w in t.split(' '))
    miss = [k for k in ('mandala', 'anuvaka', 'sukta', 'astaka', 'adhyaya', 'varga', 'nrk', 'rishi', 'devata', 'chandas') if not d.get(k)]
    for k in miss: stats['particular missing: ' + k] = stats.get('particular missing: ' + k, 0) + 1
    l1 = ' ॥ '.join(f'{lab}—{dv(d[k])}' for lab, k in (('मंडल', 'mandala'), ('अनुवाक', 'anuvaka'), ('सूक्त', 'sukta')) if d.get(k))
    l1b = ' ॥ '.join(f'{lab}—{dv(d[k])}' for lab, k in (('अष्टक', 'astaka'), ('अध्याय', 'adhyaya'), ('वर्ग', 'varga')) if d.get(k))
    rows = []
    if l1: rows.append(f'<div class="l1">{l1} ॥</div>')
    if l1b: rows.append(f'<div class="l1">{l1b} ॥</div>')
    if d.get('nrk'): rows.append(f'<div class="l2 en3">॥ Ṛks in the Sūkta—{dv(d["nrk"])} ॥</div>')
    for lab, k in (('ऋषिः', 'rishi'), ('देवता', 'devata'), ('छंदः', 'chandas')):
        if d.get(k): rows.append(f'<div class="l2">{lab}—{"<br>".join(dv(x) for x in d[k].split(chr(10)))} ॥</div>')
    asc = lambda s: re.sub(r'\s+', ' ', deva_to_iast(kn2deva(s))).strip()
    d = {k: (asc(v) if k in ('mandala', 'anuvaka', 'sukta', 'astaka', 'adhyaya', 'varga', 'nrk') and v else v) for k, v in d.items()}
    e1 = ' · '.join(x for x in (f'Maṇḍala {d["mandala"]}' if d.get('mandala') else '', f'Anuvāka {d["anuvaka"]}' if d.get('anuvaka') else '', f'Sūkta {d["sukta"]}' if d.get('sukta') else '',
                                f'Aṣṭaka {d["astaka"]}' if d.get('astaka') else '', f'Adhyāya {d["adhyaya"]}' if d.get('adhyaya') else '', f'Varga {d["varga"]}' if d.get('varga') else '',
                                f'Ṛks in the Sūkta: {d["nrk"]}' if d.get('nrk') else '') if x)
    e2 = ' · '.join(x for x in (f'Seer: {en(d["rishi"])}' if d.get('rishi') else '', f'Deity: {en(d["devata"])}' if d.get('devata') else '', f'Metre: {en(d["chandas"])}' if d.get('chandas') else '') if x)
    return '<section class="sk-open"><div class="sk-box">' + ''.join(rows) + '</div><div class="sk-part en">' + e1 + ('<br>' if e1 and e2 else '') + e2 + '</div></section>'

# ---- particulars as the English files carry them (removed: the block carries them)
_PK = re.compile(r'(?:म(?:ं|ण्)डल|Maṇḍala)\s*[—–-]?\s*[\d०-९]')
_PA = re.compile(r'(?:अष्टक|Aṣṭaka)\s*[—–-]?\s*[\d०-९]')
_PCONT = re.compile(r'^(?:॥\s*)?(?:Mantras?[- ]numbers?\b|Mantras? contained|Number of [Ṛṛ]ks|Ṛṣi\s*[—–:-]|Devatā\s*[—–:-]|Chandaḥ\s*[—–:-]|Chandas\s*[—–:-]|Deity\s*[—–:-]|Metre\s*[—–:-])')
_TAIL = re.compile(r'\s*S[ūu]kta\s*[—–-]\s*\d+\s+Maṇḍala\s*[—–-]\s*\d+.*?(?:Chandas|Metre)\s*[—–:-][^<]*$', re.S)
def is_particulars(t):
    if t.kind != 'blk' or t.tag not in ('p', 'blockquote'): return False
    tx = plain(_FN.sub('', t.inner))
    if len(tx) > 600: return False
    if re.fullmatch(r'(?:॥\s*)?S[ūu]kta\s*[—–-]\s*[\d०-९]+\s*(?:॥)?', tx): return True          # the title line 'Sūkta—159' above the particulars
    if _PK.search(tx) and _PA.search(tx):
        return not re.search(r'॥\s*[०-९0-9]+\s*॥\s*$', tx)          # a verse stuck to the particulars (Vol 19, 5.10) is not separable: kept
    return bool(_PCONT.match(tx))
def is_om(t):
    if t.kind != 'blk' or t.tag != 'p': return False
    tx = plain(_FN.sub('', t.inner))
    return tx in ('॥ Om ॥', 'Om', '॥ ॐ ॥', 'ॐ', '॥ ओं ॥') or bool(re.fullmatch(r'॥?\s*(?:ॐ|ओं|O[mṃ])\s*॥?\s*(?:[—–-]\s*O[mṃ]\.?)?', tx)) or bool(re.fullmatch(r'(?:सूक्त|S[ūu]kta)\s*[—–-]\s*[\d०-९]+\s*(?:\([^)]*\))?\s*', tx))

# ---- converting the parts
def _unwrap(s):
    s = re.sub(r'<span class="(?:ak|dv)">(.*?)</span>', r'\1', s, flags=re.S)
    return s
def _clean_tr(s):
    s = re.sub(r'<em class="iast">(.*?)</em>', r'\1', s, flags=re.S)
    s = re.sub(r'^\s*(?:<br ?/?>\s*)+', '', s)
    m = re.fullmatch(r'\s*<em>(.*)</em>\s*', s, re.S)
    if m and '<em>' not in m.group(1): s = m.group(1)
    return s.strip()
def _kind(inner):
    core = _FN.sub('', re.sub(r'<em class="iast">.*?</em>', '', inner, flags=re.S))
    tx = plain(core); dv = len(_DV.findall(tx)); lat = len(_LAT.findall(tx))
    if dv and dv >= 0.6 * (dv + lat): return 'dev'
    if not dv and ('<em class="iast">' in inner or (re.fullmatch(r'\s*<em>[^<]*</em>\s*', inner) and not re.fullmatch(r'\s*<em>[^<]{0,40}:\s*</em>\s*', inner))): return 'tr'
    return 'pr'
def convert_block(t, devcls, out):
    """one blockquote / p of a Saṃhitā, Pada or Sāyaṇa section -> dev / tr / prose divs appended to out; returns number of blocks made"""
    ps = re.findall(r'<p\b[^>]*>.*?</p>', t.inner, flags=re.S) if t.tag == 'blockquote' else [t.raw]
    if t.tag == 'blockquote' and not ps: ps = [f'<p>{t.inner}</p>']
    for p in ps:
        inner = re.match(r'<p\b[^>]*>(.*)</p>$', p, re.S).group(1)
        k = _kind(inner)
        if k == 'dev':
            i = inner.find('<em class="iast">')
            head, tail = (inner[:i], inner[i:]) if i >= 0 else (inner, '')
            head = re.sub(r'(?:\s|<br ?/?>)+$', '', _unwrap(head))
            out.append(f'<div class="dev {devcls}">{head}</div>')
            if tail.strip(): out.append(f'<div class="tr">{_clean_tr(tail)}</div>')
        elif k == 'tr': out.append(f'<div class="tr">{_clean_tr(inner)}</div>')
        else: out.append(f'<p class="pr">{inner}</p>' if not re.match(r'<p [^>]*class=', p) else p)
    return len(ps)

_SAMNO = re.compile(r'(?:॥|\|\||‖)\s*([०-९0-9]+(?:\s*[-–]\s*[०-९0-9]+)?)\s*(?:॥|\|\||‖)')
_DIG = str.maketrans('०१२३४५६७८९', '0123456789')
def _samhita_no(toks):
    for t in toks:
        if t.kind == 'blk' and t.tag in ('blockquote', 'p'):
            ms = _SAMNO.findall(plain(t.inner))
            if ms: return re.sub(r'\s', '', ms[-1]).translate(_DIG).replace('-', '–')
    return None

def _mandala_cfg(vol):
    f = ROOT / f'vol{vol}' / 'pubcfg.json'
    if f.exists():
        try:
            m = re.search(r'Maṇḍala\s+(\d+)', json.loads(f.read_text(encoding='utf8')).get('range_line', ''))
            if m: return m.group(1)
        except Exception: pass
    return None

def restructure(doc, vol=None):
    """Returns (doc, stats).  See the module docstring."""
    st = {}
    def inc(k, n=1): st[k] = st.get(k, 0) + n
    if vol is None:
        t = re.search(r'<title>[^<]*Volume (\d+)', doc); vol = int(t.group(1)) if t else None
    cfg_m = _mandala_cfg(vol) if vol else None
    parts = particulars(vol) if vol else {}
    # work only on the body text
    b0 = doc.find('<body'); b0 = doc.find('>', b0) + 1 if b0 >= 0 else 0
    head, body = doc[:b0], doc[b0:]
    toks = tokenize(body)
    out = []                      # finished html pieces
    S = dict(sukta=None, mand=None, rk=None, region=None)     # region: dict(kind 'intro'|'rk', toks[], rk)
    def new_region(kind, rk=None):
        S['region'] = dict(kind=kind, rk=rk, toks=[])
    def addr(rk):
        m = S['mand'] or cfg_m
        if not m: inc('Ṛk headers without Maṇḍala')
        return '.'.join(x for x in (m, str(S['sukta']) if S['sukta'] is not None else None, rk) if x)
    def build_sections(toks, region_kind):
        """toks of one region -> (leading html, [section htmls])"""
        lead, secs, cur = [], [], None
        # where the region has both a 'Translation:' of the Sanskrit and an 'Anuvāda' (the Kannada rendering), the first is the Gist of the Bhāṣya (Vol 3)
        has_anu = any(x.kind == 'blk' and x.tag == 'p' and re.match(r'\s*<strong>\s*Anuv[āa]da', x.inner) for x in toks)
        def close():
            nonlocal cur
            if cur is not None: secs.append(cur); cur = None
        _NOTE = r'(?:\s*(?:<em>\s*)?(?:\([^<]*\)|<span class="fn">.*?</span>)(?:\s*</em>)?)*'
        _RUNGR = re.compile(r'\s*(?:<strong>)?\s*(?:॥\s*)?(Vyākaraṇa-prakriyā|Bhāvārtha[ḥh]?|Prati-?padārtha[ḥh]?|Viśeṣa-viṣayagaḷu)\s*(?:॥)?\s*(?:</strong>)?' + _NOTE + r'\s*(?:[—–-]+\s*)?(?=\S)', re.S)
        for t in toks:
            if t.kind == 'blk' and t.tag == 'p' and (mg := _RUNGR.match(t.inner)) and t.inner[mg.end():].strip() and re.match(r'\s*(?:[—–:]|$)|\s*<', t.inner[mg.end(1):mg.end(1) + 40].replace('</strong>', '', 1)) is not None:
                kk, _ = _label_key(mg.group(1))
                if kk:                                              # a label run into its first entry (Vols 3, 4): the title is set, the label and its page note are taken off
                    close(); cur = dict(key=kk, items=[], sub=None, devcls=None); inc('section titles set'); inc('run-in labels split off')
                    t = T('blk', f'<p{t.at}>{t.inner[mg.end():]}</p>', 'p', t.at, t.inner[mg.end():])
            if t.kind == 'blk' and t.tag in ('p', 'h4', 'h5', 'h6'):
                key = None
                if t.tag == 'p':
                    if 'rik-title' in t.at or re.fullmatch(r'\s*<(?:strong|em)>.*</(?:strong|em)>(?:\s*<span class="fn">.*?</span>)*\s*', t.inner, re.S) or re.match(r'\s*(?:<strong>)?\s*॥', t.inner): key, _ = _label_key(t.inner, allow_gist='rik-title' in t.at)
                else: key, _ = _label_key(t.inner)
                if key:
                    close(); cur = dict(key=key, items=[], sub=None, devcls={'sam': 'sam', 'pad': 'pad', 'bh': 'bh'}.get(key)); inc('section titles set'); continue
                sk = _sub_key(t.inner) if ((t.tag != 'p' or 'only-' in t.at or re.fullmatch(r'\s*<(?:strong|em)>.*</(?:strong|em)>\s*', t.inner, re.S))) else None
                if sk and cur is None and region_kind == 'intro': cur = dict(key='bh', items=[], sub=None, devcls='bh', notitle=True)          # an introduction whose Sāyaṇa title the text does not carry
                if sk and cur is not None:
                    cur['sub'] = sk; cur['items'].append(f'<p class="rk-sub">{"Gist of the Bhāṣya" if sk == "gistbh" else "Kannada Commentary"}</p>'); inc('Sāyaṇa English labels set'); continue
            if cur is None: lead.append(t.raw); continue
            k = cur['key']
            if t.kind == 'blk' and k in ('sam', 'pad', 'bh') and t.tag in ('blockquote', 'p'):
                # a prose paragraph of the Sāyaṇa section: Gist of the Bhāṣya (or Kannada Commentary), with its working label taken off
                if t.tag == 'p' and _kind(t.inner) == 'pr' and k == 'bh':
                    inner = t.inner; label = None
                    m = re.match(r'\s*(?:<strong>\s*(?:॥\s*)?(Translation|Gist|Anuv[āa]da)(?:\s*\([^)<]*\))?\s*:?\s*(?:॥\s*)?</strong>(?:\s*<em>\s*\([^<]*\)\s*</em>)?|(Anuv[āa]da|Translation)(?:\s*\([^)<]*\))?\s*:)\s*:?\s*', inner)
                    m2 = re.match(r'\s*<em>\s*Sense\s*:?\s*</em>\s*', inner)
                    if m: label = 'gistbh' if ((m.group(1) or '') == 'Gist' or (has_anu and (m.group(1) or m.group(2) or '') == 'Translation')) else 'kc'; inner = inner[m.end():]; inc('working labels taken off (Translation:/Gist:)')
                    elif m2: label = 'gistbh'; inner = inner[m2.end():]; inc('working labels taken off (Sense:)')
                    if label and cur['sub'] != label:
                        cur['sub'] = label; cur['items'].append(f'<p class="rk-sub">{"Gist of the Bhāṣya" if label == "gistbh" else "Kannada Commentary"}</p>'); inc('Sāyaṇa English labels set')
                    elif cur['sub'] is None:
                        cur['sub'] = 'gistbh'; cur['items'].append('<p class="rk-sub">Gist of the Bhāṣya</p>'); inc('Sāyaṇa English unlabelled in the text, set under Gist of the Bhāṣya')
                    cur['items'].append(f'<p class="pr">{inner}</p>'); continue
                if t.tag == 'p' and 'rik-title' in t.at: cur['items'].append(t.raw); continue
                convert_block(t, cur['devcls'] or 'bh', cur['items']); continue
            if t.kind == 'blk' and t.tag == 'p' and k in ('pr', 'sp', 'gr', 'wm') and not re.search(r'class="', t.at):
                cur['items'].append(f'<p class="pr">{t.inner}</p>'); continue
            cur['items'].append(t.raw)
        close()
        return ''.join(lead), secs
    def sec_html(s):
        return f'<div class="rk-sec s-{s["key"]}">' + ('' if s.get('notitle') else f'<p class="rk-title">{TITLES[s["key"]]}</p>') + ''.join(s['items']) + '</div>'
    pend = dict(block=None)
    def flush():
        r = S['region']
        if not r: return
        lead, secs = build_sections(r['toks'], r['kind'])
        S['region'] = None
        if r['kind'] == 'intro':
            if not secs: out.append(lead); return
            out.append(lead + '<section class="rk intro">' + ''.join(sec_html(s) for s in secs) + '</section>')
            return
        rk = r['rk']
        if r.get('src') in ('loc', 'h3'):          # (headings of the old builders) the verse number printed at the end of the Saṃhitā is the better witness where a heading of the working file names another number (Vol 7: 'Rik 6' above the fourth verse)
            sn = _samhita_no([T('blk', '', 'p', '', ''.join(sc['items'])) for sc in secs if sc['key'] == 'sam'])
            if sn and sn != rk: rk = sn; inc('Ṛk numbers taken from the Saṃhitā where the heading names another')
        S['rk'] = rk
        out.append(lead + '<section class="rk"><h4 class="rk-no">Ṛk ' + addr(rk) + '</h4>' + ''.join(sec_html(s) for s in secs) + '</section>'); inc('Ṛk headers')
    def emit_opening():
        if S['sukta'] is None or S.get('opened'): return
        S['opened'] = True
        d = parts.get((S['mand'] or cfg_m or '', str(S['sukta']))) or next((v for (m, s), v in parts.items() if s == str(S['sukta']) and not (S['mand'] or cfg_m)), None)
        if not d: inc('sūkta details not found in the Kannada text'); return
        out.append(opening_block(d, st)); inc('sūkta opening blocks')
    def start_rk(rk):
        # the details block stands after the introduction, directly before the first Ṛk of the sūkta
        r = S['region']
        if r and r['kind'] == 'intro': flush()
        elif r: flush()
        if OPENING_AFTER_INTRO: emit_opening()
        new_region('rk', rk)
    i = 0; n = len(toks)
    while i < n:
        t = toks[i]; i += 1
        if t.kind == 'other' and re.match(r'</?(?:section|body)\b', t.raw):
            flush(); S['sukta'] = None if t.raw.startswith('<section') else S['sukta']; out.append(t.raw); continue
        if t.kind == 'blk' and t.tag in ('h1', 'h2', 'h3', 'h4'):
            h = _heading(t)
            if h is None:
                if t.tag in ('h1', 'h2') and S['region'] is not None: flush(); S['sukta'] = None
                if S['region'] is not None and t.tag in ('h3', 'h4') and _LOC.match(plain(t.inner)):
                    inc('working-file locator headings taken off'); rr = _loc_addr(plain(t.inner))
                    if rr and S['region']['kind'] == 'rk' and re.fullmatch(r'\d+', rr) and re.fullmatch(r'\d+', S['region']['rk'] or '') and int(rr) == int(S['region']['rk']) + 1 and not re.search(r'concluded|closes', plain(t.inner).split(';')[-1]):
                        start_rk(rr); S['rk'] = rr; S['region']['src'] = 'loc'
                    continue
                if S['region'] is not None and t.tag in ('h3', 'h4'): S['region']['toks'].append(t); continue
                out.append(t.raw); continue
            kind, a, b = h
            if kind == 'sukta':
                flush(); S['sukta'] = a; S['mand'] = b or (re.search(r'data-short="Maṇḍala (\d+)', t.at) or [None, None])[1] or cfg_m; S['rk'] = None; S['opened'] = False; S['explicit'] = False
                out.append(t.raw); new_region('intro')
                if not OPENING_AFTER_INTRO: emit_opening()
                continue
            if kind == 'cont' or (kind == 'rk' and S['region'] and S['region']['kind'] == 'rk' and S['region']['rk'] == b and a in (None, S['sukta'])):
                inc('continuation headings of a Ṛk taken off'); continue
            if kind == 'rk':
                if a is not None and a != S['sukta']: S['sukta'] = a; S['opened'] = False; S['mand'] = S['mand'] or cfg_m
                start_rk(b); S['rk'] = b; S['explicit'] = True; S['region']['src'] = 'h3' if t.tag == 'h3' else 'h4'; continue
        if S['region'] is None:
            out.append(t.raw); continue
        r = S['region']
        # inside a sūkta: particulars lines are taken out of the text (the block carries them)
        if r['kind'] == 'intro':
            if t.kind == 'blk' and t.tag in ('h4', 'h5', 'h6') and re.fullmatch(r'Particulars(?: of the S[ūu]kta)?', plain(t.inner)): S['drop_next'] = True; inc('particulars taken out of the text (paragraphs)'); continue
            if S.get('drop_next') and t.kind == 'blk' and t.tag in ('ul', 'p'):
                S['drop_next'] = False
                if _PK.search(plain(t.inner)): continue
            if is_om(t) or is_particulars(t): inc('particulars taken out of the text (paragraphs)'); continue
            if t.kind == 'blk' and t.tag == 'p' and _TAIL.search(t.inner):
                t.inner = _TAIL.sub('', t.inner); t.raw = f'<p{t.at}>{t.inner}</p>'; inc('particulars taken out of the text (run-on at the end of a paragraph)')
        # a Saṃhitā title opens a Ṛk of its own where the text has no Ṛk heading (Vols 1-10)
        if t.kind == 'blk' and t.tag in ('p', 'h4', 'h5', 'h6'):
            key = None
            if t.tag == 'p' and ('rik-title' in t.at or re.fullmatch(r'\s*<(?:strong|em)>.*</(?:strong|em)>(?:\s*<span class="fn">.*?</span>)*\s*', t.inner, re.S) or re.match(r'\s*(?:<strong>)?\s*॥', t.inner)): key, _ = _label_key(t.inner)
            elif t.tag != 'p': key, _ = _label_key(t.inner)
            if key == 'sam' and (r['kind'] == 'intro' or any(x.kind == 'blk' and x.tag in ('p', 'h4', 'h5', 'h6') and _label_key(x.inner)[0] == 'sam' for x in r['toks'])):
                nxt = _samhita_no(toks[i:i + 8])
                if nxt and r['kind'] == 'rk' and nxt == r['rk']: S['region']['toks'].append(t); continue          # the same Ṛk's Saṃhitā again (a repeated block of one Ṛk), not a new Ṛk
                if not nxt and S['rk'] and re.match(r'\d+$', S['rk']): nxt = str(int(S['rk']) + 1)
                start_rk(nxt or '1'); S['rk'] = S['region']['rk']; S['region']['toks'].append(t); continue
        S['region']['toks'].append(t)
    flush()
    return head + ''.join(out), st

# ---- the check that can be made without a picture: no working label left in a label position
_FORBID = re.compile(r'(?:॥\s*)?(?:Prati-?\s?pad[āa]rtha[ḥh]?|Bh[āa]v[āa]rtha[ḥh]?|Vi[śs]e[ṣs]a-?vi[ṣs]ayagaḷu|Sa[ṃm]hit[āa]-?p[āa][ṭt]ha[ḥh]?|Pada-?p[āa][ṭt]ha[ḥh]?|S[āa]ya[ṇn]a-?bh[āa][ṣs]yam?|Vy[āa]karaṇa-prakriy[āa]|Anuv[āa]da(?:\s*\([^)]*\))?|Translation(?:\s*\([^)]*\))?|Gist|Gist of the b[hḥ][āa][ṣs]ya|Sense|संहितापाठः|पदपाठः|सायणभाष्यम्|भावार्थ|प्रतिपदार्थ[ः]?|विशेषविषयगळु|व्याकरणप्रक्रिया)(?:\s*॥)?\s*[:.]?(?:\s*\((?:[^()]|\([^()]*\))*\))?', re.I)
def leftover_labels(doc):
    """number of block elements whose whole text is a working label (A4 rules 26, 34, 35); the label inside a sentence is not counted"""
    n = 0
    for m in re.finditer(r'<(h[1-6]|p)\b([^>]*)>(.*?)</\1>', doc, re.S):
        if 'rk-title' in m.group(2) or 'rk-sub' in m.group(2): continue
        tx = plain(_FN.sub('', m.group(3)))
        if len(tx) <= 90 and _FORBID.fullmatch(re.sub(r'\s*[—–-]\s.*$', '', tx).strip()): n += 1
    return n
def rik_headers_wrong(doc):
    """Ṛk headers that do not read 'Ṛk M.S.R' / 'Ṛk M.S.R–R'"""
    return sum(1 for h in re.findall(r'<h4 class="rk-no">([^<]*)</h4>', doc) if not re.fullmatch(r'Ṛk \d+\.\d+\.\d+(?:–\d+)?', h))
