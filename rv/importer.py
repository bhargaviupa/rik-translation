"""`rv import N`: lay a volume's existing English file into the units (docs/DESIGN.md §7).

The English file is cut at its own headings; each piece goes to the unit of the same sūkta, Ṛk and part.  Text is taken over as it stands.
Sanskrit blocks of the English file are NOT taken over (the printer makes them from the source); they are only compared with the source.
`**NOTE**` marks leave the text: the unit keeps a place-holder and the question from review/notes.tsv."""
import re, os, csv, collections
from .common import *

HEAD = [('संहितापाठः', 'samhita'), ('पदपाठः', 'pada'), ('सायणभाष्यम्', 'bhashya'), ('Gist of', 'summary'), ('Sāyaṇa-bhāṣya', 'bhashya'), ('English Translation', 'english'), ('प्रतिपदार्थ', 'pratipada'), ('भावार्थ', 'bhavartha'), ('विशेषविषय', 'vishesha'), ('Pratipad', 'pratipada'), ('Bhāvārtha', 'bhavartha'),
        ('English translation', 'english'), ('Printed English', 'english'), ('Special Topics', 'vishesha'), ('Viśeṣa', 'vishesha'), ('Grammar', 'grammar'), ('Vyākaraṇa', 'grammar')]
NOTE = '⟨NOTE⟩'
ORD = {w: i + 1 for i, w in enumerate('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth'.split())}

def parse_en(vol, mandalas=(), have=None, order=()):
    """-> ordered list of pieces {m, s, rk, kind, en: [items]}; item = ['text', line] | ['block', [Devanagari lines]] | ['label', name]."""
    L = open(vol_paths(vol)['en'], encoding='utf8').read().split('\n'); pieces = []; cur = None; m = s = rk = None; last = {}; st = collections.Counter()
    def start(kind):
        nonlocal cur
        cur = dict(kind=kind, m=m, s=s, rk=rk, en=[]); pieces.append(cur)
        if rk: last[(m, s, rk)] = kind
        return cur
    def ensure():
        if cur is None: start('preface' if s is None else ('intro' if rk is None else last.get((m, s, rk), 'loose')))
        return cur
    def kind_of(text):
        for k, v in HEAD:
            if k in text: return v
    inblock = None; nn = [0]; loose_notes = []; appendix = False
    si = [-1]; last_rk = {}                                                   # the volume's sūktas in order (from the units): for an English file whose sūktas are not all headed
    for (m_, s_, r_) in have or (): last_rk[(m_, s_)] = max(last_rk.get((m_, s_), 0), r_)
    def enter(m_, s_):
        if (m_, s_) in order: si[0] = order.index((m_, s_))
    def nxt_sukta(): return order[si[0] + 1] if si[0] + 1 < len(order) else None
    def piece_of(kind):                                                       # the piece of this Ṛk and kind (made if it is not there yet)
        nonlocal cur
        prev = next((p for p in reversed(pieces) if (p['m'], p['s'], p['rk'], p['kind']) == (m, s, rk, kind)), None) if rk else None
        if prev is not None: cur = prev
        else: start(kind)
        return cur
    def number(mm):
        nn[0] += 1; return f'⟨NOTE:{nn[0]}⟩'
    for i, l in enumerate(L):
        t = l.strip()
        if '**NOTE**' in l:
            if l.startswith('> ') or re.match(r'#', t): k0 = nn[0]; l = re.sub(r'\s*\*\*NOTE\*\*', lambda mm: (number(mm), '')[1], l); loose_notes.append((i, list(range(k0 + 1, nn[0] + 1)))); t = l.strip()
            else: l = re.sub(r'\*\*NOTE\*\*', number, l); t = l.strip()
        if i < 3 and l.startswith('# '): continue
        if t == '---' or t.startswith('**Progress note:**'): continue
        if l.startswith('> '):
            body = l[2:].rstrip()
            if body.startswith('*') and body.rstrip().endswith('*') and not DEVA.search(body): st['transliteration lines left behind (made again at print time)'] += 1; continue
            u = ensure()
            if u['kind'] == 'summary' and inblock is None: u = piece_of('bhashya')    # the bhāṣya goes on after a page break, with no label of its own
            if inblock is None: inblock = ['block', []]; u['en'].append(inblock); st['Sanskrit blocks in the English file'] += 1
            if loose_notes and loose_notes[-1][0] == i: u.setdefault('loose', []).extend(loose_notes[-1][1])
            inblock[1].append(body.rstrip()); continue
        if not t: continue                                                      # a blank line does not end a block: its transliteration follows after one
        inblock = None
        if re.match(r'### Printed p\. ', t): st['page headings (not taken over: pages come from the Kannada side)'] += 1; continue
        if t == '## Preface (Pīṭhike)': m = s = rk = None; start('preface'); continue
        if re.match(r'## ', t): appendix = False
        if re.fullmatch(r'\*\*Pariśiṣṭa Mantras\*\*', t) and s is not None and not appendix:      # the Pariśiṣṭa after a Maṇḍala: one piece, to the next sūkta
            rk = None; appendix = True; start('appendix'); st['Pariśiṣṭa sections (one piece each)'] += 1
        if appendix and re.match(r'#{4,6} ', t): ensure()['en'].append(['text', '**' + re.sub(r'^#+\s*', '', t) + '**']); continue      # its headings are text of the Pariśiṣṭa
        mm = re.match(r'## Maṇḍala (\d+)\s*$', t) or (re.fullmatch(r'\*{0,2}The (' + '|'.join(ORD) + r') Maṇḍala\.?\*{0,2}', t, re.I) if s is not None and (rk or appendix) else None)
        if mm:                                                                  # the introduction to the next Maṇḍala inside a volume: a piece of its own
            was = cur is not None and cur['kind'] == 'mandala'; m_ = int(mm.group(1)) if mm.group(1).isdigit() else ORD[mm.group(1).capitalize()]
            if (mandalas and m_ not in mandalas) or (m_ == m and s is not None):      # a Maṇḍala the volume has not (a misread running head), or the Maṇḍala we are in: not a new Maṇḍala
                if t.startswith('## '): st['Maṇḍala headings that open no new Maṇḍala, passed over'] += 1; continue
                m_ = None
            if m_ is not None: m = m_
            if m_ is not None and s is not None and not was: s = rk = None; appendix = False; start('mandala'); st['introductions to a Maṇḍala (one piece each)'] += 1
            if t.startswith('## '): continue
        mm = re.match(r'## Sūkta (\d+) \(Maṇḍala (\d+)\)', t)
        if mm:
            s, m_, rk = int(mm.group(1)), int(mm.group(2)), None
            if mandalas and m_ not in mandalas and m in mandalas: st['sūkta headings with a Maṇḍala the volume has not, given the Maṇḍala before them'] += 1
            else: m = m_
            enter(m, s); start('intro'); continue
        mm = re.match(r'## Sūkta (\d+)\s*$', t) or re.fullmatch(r'\*\*Sūkta\s*[—–-]?\s*(\d+)\*\*.*', t)
        if mm and nxt_sukta() and nxt_sukta()[1] == int(mm.group(1)):          # a sūkta headed without its Maṇḍala, or only by the bold line "Sūkta—184" (older volumes): the next sūkta of the volume
            m, s = nxt_sukta(); rk = None; appendix = False; enter(m, s); start('intro'); st['sūktas of the English file entered by a heading without Maṇḍala or a bold "Sūkta—N" line'] += 1; continue
        mm = re.match(r'#### Ṛk (\d+)(.*)$', t)
        if mm:
            n_ = int(mm.group(1))
            if n_ == 1 and 'contin' not in mm.group(2) and rk and rk > 1 and nxt_sukta() and rk >= last_rk.get((m, s), 10 ** 6) - 1 and any((pp['m'], pp['s'], pp['rk']) == (m, s, 1) for pp in pieces):
                m, s = nxt_sukta(); rk = None; appendix = False; enter(m, s); start('intro')      # Ṛk 1 again after the last Ṛk of a sūkta and no sūkta heading: the next sūkta of the volume begins
                st['sūktas of the English file entered at "Ṛk 1" (no sūkta heading)'] += 1
            elif s is None and m is not None and si[0] >= 0 and nxt_sukta() and nxt_sukta()[0] == m:      # a Ṛk right after the introduction to a new Maṇḍala, its first sūkta not headed
                m, s = nxt_sukta(); rk = None; appendix = False; enter(m, s); start('intro'); st['sūktas of the English file entered at "Ṛk 1" (no sūkta heading)'] += 1
            if n_ == rk and 'contin' not in mm.group(2) and (have is None or (m, s, n_ + 1) in have) and any(pp['kind'] == 'samhita' and (pp['m'], pp['s'], pp['rk']) == (m, s, n_) for pp in pieces):
                nxt = next((x.strip() for x in L[i + 1:i + 8] if x.strip()), '')      # the same number a second time, and a verse under it again: the next Ṛk (a misprinted verse number kept by the translator)
                if re.match(r'#{5,6} ', nxt) and kind_of(nxt) == 'samhita': n_ += 1; st['Ṛk headings with the number of the Ṛk before them and a verse of their own, taken as the next Ṛk'] += 1
            rk = n_; cur = None
            if 'contin' in mm.group(2): st['"(continued)" headings dropped'] += 1
            continue
        mm = re.match(r'#{5,6} (.*)$', t) or re.fullmatch(r'\*\*(Bhāvārtha|Special Topics|Pratipad[aā]rtha|Grammar)\*\*(\s*\*\(contin[^)]*\)\*)?', t)
        if not mm and rk:                                                       # the older volumes (12, 14, 15) set the part labels in bold: **॥ संहितापाठः ॥**, **भावार्थ (Bhāvārtha)**, **Printed English translation**
            mm = re.fullmatch(r'\*\*([^*]{3,60}?)[.:]?\*\*[.:]?', t)
            if mm and (kind_of(mm.group(1)) is None or not re.fullmatch(r'[॥\s]*(संहितापाठः|पदपाठः|सायणभाष्यम्|Sāyaṇa-bhāṣya|प्रतिपदार्थ|Pratipad[aā]rtha|भावार्थ|Bhāvārtha|Printed English|English Translation|विशेषविषयगळु|Special Topics|Viśeṣa-?viṣaya\w*|Grammar|Vyākaraṇa-prakriyā)[॥\s]*(translation)?(\s*\([^)]*\))*', mm.group(1), re.I)): mm = None
            elif mm: st['part labels set in bold (older volumes)'] += 1
        if mm:
            kind = kind_of(mm.group(1))
            if rk is None and (s is not None or (cur is not None and cur['kind'] == 'mandala')):      # inside a sūkta's introduction: Sāyaṇa's block, Anuvāda, Particulars
                ensure()['en'].append(['label', mm.group(1).strip()]); continue
            if kind is None: ensure()['en'].append(['text', '**' + mm.group(1).strip() + '**']); st['other sub-headings kept as text'] += 1; continue
            prev = next((p for p in reversed(pieces) if (p['m'], p['s'], p['rk'], p['kind']) == (m, s, rk, kind)), None) if rk else None
            if prev is not None: cur = prev; last[(m, s, rk)] = kind
            else: start(kind)
            continue
        u = ensure()
        if u['kind'] == 'bhashya' and rk: u = piece_of('summary')                # English under the bhāṣya is its summary
        u['en'].append(['text', l.rstrip()])
    st['NOTE marks numbered in file order'] = nn[0]
    return pieces, st

def letters(lines): return canon(' '.join(lines))

def run(vol):
    P = vol_paths(vol); units = load_units(vol); pieces, st = parse_en(vol, {u['m'] for u in units if u.get('m') and u.get('s')}, {(u['m'], u['s'], u['rk']) for u in units if u.get('rk')}, list(dict.fromkeys((u['m'], u['s']) for u in units if u.get('s') and u.get('m'))))
    if not any(p['rk'] for p in pieces):                                       # an old English file that goes by pages, without Ṛk headings: nothing can be laid into the units
        st['paragraphs of an English file without Ṛk headings, not laid into the units (the dataset reads that file by its own headings)'] = sum(1 for p in pieces for it in p['en'] if it[0] == 'text'); pieces = []
    by = {}
    for u in units: by.setdefault((u['m'], u['s'], u['rk'], u['kind']), u); u['en'] = []; u['notes'] = []
    orphans = []; made = 0; nolabel = []
    # a Ṛk heading of the English file whose number the volume has not (a misprinted verse number kept as printed: "Ṛk 84" between 13 and 15):
    # its pieces go to the Ṛk that stands at that place, if that Ṛk is in the units and the English has no heading for it
    have = {(u['m'], u['s'], u['rk']) for u in units if u['rk']}; inen = {(p['m'], p['s'], p['rk']) for p in pieces if p['rk']}; prev = {}; remap = {}
    for p in pieces:
        if not p['rk']: continue
        k3 = (p['m'], p['s'], p['rk'])
        if k3 not in have and k3 not in remap:
            want = (p['m'], p['s'], prev.get((p['m'], p['s']), 0) + 1)
            if want in have and want not in inen: remap[k3] = want
        if k3 in remap: p['rk'] = remap[k3][2]
        prev[(p['m'], p['s'])] = p['rk']
    st['Ṛk headings of the English file with a number the volume has not, placed by their position'] = len(remap)
    for p in pieces:
        key = (p['m'], p['s'], p['rk'], p['kind']); u = by.get(key)
        if u is None and p['kind'] == 'summary':                               # the summary of the bhāṣya has no Kannada of its own: a unit beside the bhāṣya unit
            b = by.get((p['m'], p['s'], p['rk'], 'bhashya'))
            u = dict(kind='summary', m=p['m'], s=p['s'], rk=p['rk'], kn=[], en=[], notes=[]); u['id'] = unit_id(vol, u); by[key] = u; made += 1
            units.insert(units.index(b) + 1 if b is not None else len(units), u)
        if u is None and (p['rk'] or p['kind'] in ('appendix', 'mandala')) and any(it[0] == 'text' for it in p['en']):       # the English has a part whose label the Kannada file lacks: a unit without Kannada, listed
            after = [x for x in units if (x['m'], x['s'], x['rk']) == (p['m'], p['s'], p['rk'])] if p['rk'] else [x for x in units if (x['m'], x['s']) == (p['m'], p['s'])]
            u = dict(kind=p['kind'], m=p['m'], s=p['s'], rk=p['rk'], kn=[], en=[], notes=[], no_kn_label=True); u['id'] = unit_id(vol, u); by[key] = u; nolabel.append(u['id'])
            if p['kind'] == 'mandala': nxt = next((x for x in units if x['m'] == p['m'] and x['s']), None); units.insert(units.index(nxt) if nxt else len(units), u)
            else: units.insert(units.index(after[-1]) + 1 if after else len(units), u)
        if u is None: orphans.append(p); continue
        u['en'] += p['en']
        if p.get('loose'): u.setdefault('loose', []).extend(p['loose'])
    span = {(u['m'], u['s'], u['rk']): u['rk_to'] for u in units if u.get('rk_to')}      # verses printed together: the units made here stand for the same Ṛks
    for u in units:
        if u.get('rk') and (u['m'], u['s'], u['rk']) in span: u['rk_to'] = span[(u['m'], u['s'], u['rk'])]
    # repairs kept as data (data/import_fixes.json): applied at every run
    import json
    fp = os.path.join(P['data'], 'import_fixes.json'); fx = json.load(open(fp, encoding='utf8')) if os.path.exists(fp) else {}; fixed = []
    byid = {u['id']: u for u in units}
    for mv in fx.get('move', []):
        a, b = byid.get(mv['from']), byid.get(mv['to'])
        if a is None or b is None: fixed.append(f"NOT APPLIED move {mv['from']} -> {mv['to']} (unit not found)"); continue
        b['en'] = (a['en'] + b['en']) if mv.get('where') == 'prepend' else (b['en'] + a['en']); b.setdefault('loose', []).extend(a.pop('loose', []))
        units.remove(a); by.pop((a['m'], a['s'], a['rk'], a['kind']), None)
        if a['id'] in nolabel: nolabel.remove(a['id'])
        fixed.append(f"moved {mv['from']} -> {mv['to']} ({mv.get('where')}): {mv['why']}")
    for sa in fx.get('set_aside', []):
        u = byid.get(sa['id'])
        if u is None: fixed.append(f"NOT APPLIED set aside {sa['id']}"); continue
        u['set_aside'] = sa['why']; fixed.append(f"set aside (kept in the data, not printed) {sa['id']}: {sa['why']}")
        if u['id'] in nolabel: nolabel.remove(u['id'])
    for ad in fx.get('add_en', []):
        u = byid.get(ad['id'])
        if u is None or any(it[0] == 'text' for it in u.get('en', [])): fixed.append(f"NOT APPLIED add {ad['id']} (unit missing or already has English)"); continue
        u['en'] = [['text', f"- {kn2deva(k)} (*{deva_to_iast(kn2deva(k)).strip()}*)—{g}"] for k, g in ad['lines']]; u['supplied'] = ad['why']
        fixed.append(f"English supplied for {ad['id']} ({len(ad['lines'])} entries): {ad['why']}")
    # the Sanskrit blocks of the English file against the source (they are not taken over; this is the proof that the source has the same)
    cmp_ = collections.Counter(); bad = []
    for u in units:
        if u['kind'] not in ('samhita', 'pada', 'bhashya'): continue
        kb = [letters([kn2deva(x) for x in it[1]]) for it in u['kn'] if it[0] == 'block']; eb = [letters(it[1]) for it in u.get('en', []) if it[0] == 'block']
        a, b = ''.join(kb), ''.join(eb)
        if not eb: cmp_['no block in the English file'] += 1
        elif a == b: cmp_['equal to the source, letter for letter'] += 1
        else: cmp_['different from the source'] += 1; bad.append(u['id'])
        u['en'] = [it for it in u.get('en', []) if it[0] != 'block']             # verse, Pada and bhāṣya are printed from the source
    # NOTE marks -> questions (the i-th mark of the file is the i-th row of review/notes.tsv)
    rows = list(csv.reader(open(P['notes'], encoding='utf8'), delimiter='\t'))[1:] if os.path.exists(P['notes']) else []; marks = 0
    q = lambda k: (rows[k - 1][2] if 0 < k <= len(rows) else '')
    for u in units:
        for it in u.get('en', []):
            if it[0] != 'text': continue
            for k in re.findall(r'⟨NOTE:(\d+)⟩', it[1]): u['notes'].append([int(k), q(int(k))]); marks += 1
        for k in u.pop('loose', []): u['notes'].append([k, q(k)]); marks += 1
    for u in units: u['state'] = 'set aside' if u.get('set_aside') else 'supplied' if u.get('supplied') else 'imported' if u.get('en') else ('source only' if u['kind'] in ('samhita', 'pada', 'bhashya', 'english') else 'to do')
    src = collections.Counter(it[1] for p in pieces for it in p['en'] if it[0] == 'text')      # counted here, before decisions and list forms change a paragraph (the items are shared with the units)
    got = collections.Counter(it[1] for u in units if not u.get('supplied') for it in u.get('en', []) if it[0] == 'text')      # counted before the editor's decisions change any text
    # the editor's decisions (data/decisions.tsv): the text changes they require (data/import_fixes.json, replace_en), then the decided marks leave the text
    dp = os.path.join(P['data'], 'decisions.tsv'); dec = {}
    if os.path.exists(dp):
        for r in list(csv.reader(open(dp, encoding='utf8'), delimiter='\t'))[1:]:
            if len(r) >= 4 and r[3].strip() and (len(r) < 6 or r[5].strip() == 'decided'): dec[int(r[0])] = r[3].strip()      # only what was carried out counts as decided
    nrep = 0; miss = []
    for rp in fx.get('replace_en', []):
        u = byid.get(rp['unit']); hit = [it for it in (u or {}).get('en', []) if it[0] == 'text' and it[1] == rp['old']]
        if len(hit) == 1: hit[0][1] = rp['new']; nrep += 1
        else: miss.append(rp['unit'])
    # reference repairs by substring (data/import_fixes.json, replace_sub): {unit, old, new}; `old` must stand exactly once in the unit's text, else it is reported and nothing changes
    nsub = 0
    for rp in fx.get('replace_sub', []):
        u = byid.get(rp['unit']); hit = [it for it in (u or {}).get('en', []) if it[0] == 'text' and rp['old'] in it[1]]
        if len(hit) == 1 and hit[0][1].count(rp['old']) == 1: hit[0][1] = hit[0][1].replace(rp['old'], rp['new']); nsub += 1
        else: miss.append('replace_sub ' + rp['unit'] + ': ' + rp['old'])
    # abbreviations: the forms the one list (rv/references.tsv) marks as decided mistakes are replaced by the form to use; numbers are not touched
    amap = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'rv', 'references.tsv'), encoding='utf8'), delimiter='\t'):
        if r['status'] == 'mistake' and r['work'].startswith('→ ') and '?' not in r['work']: amap[r['english']] = r['work'][2:].strip()
    nabbr = collections.Counter()
    if amap:
        arx = re.compile(r'(?<![A-Za-zāīūṛṃḥṇṭḍśṣñĀĪŪṚŚṢ.] )(?<![A-Za-zāīūṛṃḥṇṭḍśṣñĀĪŪṚŚṢ])(' + '|'.join(re.escape(k).replace(r'\ ', r'\s?') for k in sorted(amap, key=len, reverse=True)) + r')(?=\s?\d)')
        def ab(mm):
            k = re.sub(r'\s+', ' ', mm.group(1)); k = k if k in amap else re.sub(r'\.(?=\S)', '. ', k)
            if k not in amap: return mm.group(0)
            nabbr[k] += 1; return amap[k]
        for u in units:
            for it in u.get('en', []):
                if it[0] == 'text': it[1] = arx.sub(ab, it[1])
    ndec = 0
    for u in units:
        for n_ in u.get('notes', []):
            if n_[0] in dec and len(n_) == 2: n_.append(dec[n_[0]]); ndec += 1
        ks = {n_[0] for n_ in u.get('notes', []) if len(n_) > 2}
        if ks:
            for it in u.get('en', []):
                if it[0] == 'text': it[1] = re.sub(r'\s*⟨NOTE:(\d+)⟩', lambda mm: '' if int(mm.group(1)) in ks else mm.group(0), it[1])
    save_units(vol, units)
    # proof 1: every English paragraph of the file is in exactly one unit
    lost = sum((src - got).values()); twice = sum((got - src).values())
    ntext = sum(src.values()); need = [u for u in units if not u.get('set_aside') and u['kind'] in ('pratipada', 'bhavartha', 'vishesha', 'grammar', 'intro', 'preface', 'summary')]
    empty = [u['id'] for u in need if not any(it[0] == 'text' for it in u.get('en', []))]
    kinds = collections.Counter(u['kind'] for u in units)
    rep = [f'# Vol {vol}: import report (rv import)', '', f'English file cut into {len(pieces)} pieces; units now {len(units)} ({made} summary units added beside their bhāṣya).', '',
           '## Proof 1: every English paragraph placed once', f'- paragraphs of English text in the file: {ntext}', f'- placed in a unit: {ntext - lost}', f'- not placed (their piece has no unit): {lost}' + (f' in {len(orphans)} pieces: ' + ', '.join(sorted({str((p["m"], p["s"], p["rk"], p["kind"])) for p in orphans})[:12]) if orphans else ''),
           f'- placed more than once: {twice}', f'- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): {len(nolabel)}' + (': ' + ', '.join(nolabel) if nolabel else ''), f'- units that should have English and have none: {len(empty)}' + (': ' + ', '.join(empty[:15]) if empty else ''), '',
           '## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)'] + [f'- {k}: {v}' for k, v in sorted(cmp_.items())] + ([f'- units that differ: ' + ', '.join(bad[:20])] if bad else []) + ['',
           '## Repairs applied from data/import_fixes.json'] + ([f'- {x}' for x in fixed] or ['- none']) + ['',
           '## Questions for the editor', f'- NOTE marks in the English file: {st["NOTE marks numbered in file order"]}; rows in review/notes.tsv: {len(rows)}; attached to units: {marks}', f'- decided (data/decisions.tsv): {ndec}; still open: {marks - ndec}', f'- abbreviations replaced by the form of the one list: {sum(nabbr.values())} (' + ', '.join(f'{k} {v}' for k, v in nabbr.most_common()) + ')', f'- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): {nrep}; reference repairs by substring (replace_sub): {nsub}' + (f'; NOT APPLIED (paragraph not found): {len(miss)}: ' + ', '.join(miss[:8]) if miss else ''), '',
           '## Left behind on purpose'] + [f'- {k}: {v}' for k, v in sorted(st.items())]
    open(os.path.join(P['review'], 'import_report.md'), 'w', encoding='utf8').write('\n'.join(rep) + '\n'); print('\n'.join(rep))
