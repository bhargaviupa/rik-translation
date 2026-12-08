"""The grammatical tail of a Ṛk (the edition's "Vyākaraṇa-prakriyā") as items, the way the word meanings are: one row per word,
headword first, then what the edition says about it (docs/DATASET.md, "Grammar").

The printed section is a run of paragraphs, each opening with the word it explains and a dash ("ಸೋಮಪಾತಮಃ—ಸೋಮಂ ಪಿಬತಿ ಇತಿ ಸೋಮಪಾಃ. ಆತೋ…"), in
every volume of the edition that has it (Vols 1–17: the supplied Kannada of Vols 18–30 has no such section).  The English files carry it in
four different shapes.  The items are therefore made from the **Kannada**, which is the same everywhere, and the English is attached to them where
its own lines give the same headword; an English unit that does not split into such lines stays as it is in `units.en`.

* A line opens an item only if its headword is a word of the verse (the Pada of the same Ṛk): a sūtra's opening words before a dash
  ("ಹಲ್ ಜ್ಯಾಭೋ—ಸೂತ್ರದಿಂದ") or a sentence with a dash is a continuation of the item before.  So a headword is always checked against the verse.
* Headword in Devanagari and IAST are made from the Kannada by the project's transliteration; nothing is typed.
* References to the grammarians' texts (Pāṇini, Uṇādi …) are read out of the Kannada by the names of the one list `rv/references.tsv`, in Latin digits,
  into a table of their own, so that "every place that cites Pā. Sū. 6-1-163" is a query.
Returns (items, refs)."""
import re, os, csv, json, collections
from .common import *
from .common import KD

def _words_of(lines):
    out = []
    for l in lines:
        for w in re.split(r'[।॥|\s\-–—.,;:()\[\]0-9೦-೯]+', l):
            if len(w) >= 2: out.append(w)
    return out

def hkey(kn_word):
    d = kn2deva(re.sub('[‌‍]', '', kn_word))
    return habit(d)

def _pada_keys(U):
    """{(m, s, rk): set of keys} from the Pada and the Saṃhitā of each Ṛk (a Ṛk printed as two: every number it covers)"""
    keys = collections.defaultdict(set)
    for u in U:
        if u['kind'] not in ('pada', 'samhita') or not u.get('rk'): continue
        blocks = u.get('kn_corrected') or [l for it in (u.get('kn') or []) if it[0] == 'block' for l in it[1]]
        ks = {hkey(w) for w in _words_of(blocks)}
        for r in range(u['rk'], (u.get('rk_to') or u['rk']) + 1): keys[(u['m'], u['s'], r)] |= ks
    return keys

START = re.compile(r'^\s*([ಀ-೿‌‍]{2,40}(?:[  ][ಀ-೿‌‍]{2,30}){0,2})\s*[—–\-:]+\s*(?!\()(.*)$')
def _is_headword(head, keys):
    hk = hkey(head)
    if hk in keys: return True
    parts = [hkey(p) for p in head.split()]
    if len(parts) > 1 and all(p in keys or any(len(p) >= 4 and (p in k or k in p) for k in keys) for p in parts): return True
    return any(len(hk) >= 4 and len(k) >= 4 and (hk in k or k in hk) for k in keys)

_REFS = None
def _ref_patterns():
    global _REFS
    if _REFS is None:
        _REFS = []
        for r in csv.DictReader(open(os.path.join(ROOT, 'rv', 'references.tsv'), encoding='utf8'), delimiter='\t'):
            if r['status'] not in ('legend', 'extra') or not r['kannada'].strip(): continue
            kf = re.split(r'\s+ಅಥವಾ\s+', r['kannada'].strip())[0].strip()
            pat = r'\s*'.join(re.escape(x) for x in re.split(r'(?<=\.)\s*', kf) if x)
            en = re.split(r'\s+or\s+', r['english'])[0].strip()
            _REFS.append((re.compile(pat + r'\s*[-–—.:]?\s*([೦-೯0-9]+(?:\s*[-–—.]\s*[೦-೯0-9]+)*)'), en))
        _REFS.sort(key=lambda x: -len(x[0].pattern))
    return _REFS

def refs_of(text):
    """[(work abbreviation, number 'a-b-c')] cited in a Kannada paragraph"""
    out, taken = [], []
    for rx, en in _ref_patterns():
        for m in rx.finditer(text):
            if any(m.start() < b and a < m.end() for a, b in taken): continue
            taken.append((m.start(), m.end()))
            no = re.sub(r'\s*[-–—.]\s*', '-', m.group(1).translate(KD).strip()).strip('-')
            out.append((m.start(), en, no))
    return [(en, no) for _, en, no in sorted(out)]

def _en_items(en_lines):
    """the English of a grammar unit, where it is a list of items: [(key, head as printed, text)]; the key is the headword in diacritic-free Latin"""
    from .dataset import fold, to_iast
    out = []
    for l in en_lines:
        l = l.strip()
        m = re.match(r'^-\s*\*\*([^*]+)\*\*\s*[:—–-]+\s*(.+)$', l) or re.match(r'^-\s*([^—–:]{1,40}?)\s*[—–]\s*(.+)$', l) \
            or re.match(r'^([ऀ-ॿ][ऀ-ॿ\s]*?)\s*(?:\(\*[^*]+\*\))?\s*[—–]\s*(.+)$', l)
        if not m: continue
        head = re.sub(r'\*\*|\*', '', m.group(1)).strip()
        key = fold(to_iast(head) if re.search('[ऀ-ॿ]', head) else head)
        key = re.sub(r'[^a-z]', '', key)
        if key: out.append((key, head, m.group(2).strip()))
    return out

def rows(vol, U=None):
    """items and refs of one volume; U = its units (units.jsonl) when they are at hand"""
    from .dataset import fold, to_iast, NOTE
    if U is None:
        p = os.path.join(vol_paths(vol)['data'], 'units.jsonl')
        if not os.path.exists(p): return [], []
        U = [json.loads(l) for l in open(p, encoding='utf8')]
    keys = _pada_keys(U); items, refs = [], []
    for u in U:
        if u['kind'] != 'grammar' or not u.get('rk'): continue
        k = (u['m'], u['s'], u['rk']); K = keys.get(k, set())
        lines = [it[1] for it in (u.get('kn') or []) if it[0] == 'text']
        cur = None; parsed = []
        for l in lines:
            m = START.match(l)
            if m and K and _is_headword(m.group(1), K):
                cur = dict(head=m.group(1).strip(), text=m.group(2).strip()); parsed.append(cur)
            elif cur is not None: cur['text'] = (cur['text'] + ' ' + l.strip()).strip()
            elif l.strip(): cur = dict(head='', text=l.strip()); parsed.append(cur)
        en = _en_items([NOTE.sub('', it[1]) for it in (u.get('en') or []) if it[0] == 'text'])
        used = set()
        for n, it in enumerate(parsed, 1):
            dev = kn2deva(it['head']) if it['head'] else ''
            iast = to_iast(dev) if dev else ''
            ikey = re.sub(r'[^a-z]', '', fold(iast))
            e = ''
            for j, (key, head, text) in enumerate(en):
                if j not in used and ikey and (key == ikey or (len(key) >= 4 and len(ikey) >= 4 and (key in ikey or ikey in key))): e = text; used.add(j); break
            items.append(dict(unit_id=u['id'], vol=vol, mandala=u['m'], sukta=u['s'], rk=u['rk'], n=n, head=it['head'], word=dev, iast=iast, kn=it['text'], en=e))
            for w, no in refs_of(it['text']): refs.append(dict(unit_id=u['id'], vol=vol, mandala=u['m'], sukta=u['s'], rk=u['rk'], n=n, work=w, ref=no))
        n = len(parsed)
        for j, (key, head, text) in enumerate(en):                    # English lines that match no Kannada item: kept, after the others
            if j in used: continue
            n += 1; dev = head if re.search('[ऀ-ॿ]', head) else ''
            items.append(dict(unit_id=u['id'], vol=vol, mandala=u['m'], sukta=u['s'], rk=u['rk'], n=n, head='', word=dev, iast=to_iast(dev) if dev else head, kn='', en=text))
    return items, refs
