"""Step 2 of docs/DESIGN.md: the structure of a volume, made by script.

Input: the volume's Kannada text as the existing scripts make it from the supplied text (page marks, section labels, Sanskrit blocks) and the
reference text of the verses.  Output: volN/data/units.jsonl — one unit per part of a Ṛk (and per sūkta introduction, and the front matter),
each with its Kannada-side content in order; and the report of what does not fit (volN/review/source_faults.tsv, structure_report.md)."""
import re, os, csv, difflib, collections
from .common import *

LABELS = {'ಸಂಹಿತಾಪಾಠಃ': 'samhita', 'ಪದಪಾಠಃ': 'pada', 'ಸಾಯಣಭಾಷ್ಯಂ': 'bhashya', 'ಸಾಯಣಭಾಷ್ಯಮ್': 'bhashya', 'ಪ್ರತಿಪದಾರ್ಥ': 'pratipada', 'ಭಾವಾರ್ಥ': 'bhavartha',
          'English Translation': 'english', 'ವಿಶೇಷವಿಷಯಗಳು': 'vishesha', 'ವ್ಯಾಕರಣಪ್ರಕ್ರಿಯಾ': 'grammar'}
STRAY = re.compile(r'[-–—_.:;,|\s0-9೦-೯]*[0-9೦-೯_][-–—_.:;,|\s0-9೦-೯]*')      # a loose figure or an ornament line: no letter in it
STRAY_LATIN = re.compile(r'[A-Za-z0-9\-]{1,8}')                                  # a short Latin scrap in Kannada text (page signature misread)
ORDER = ['intro', 'samhita', 'pada', 'bhashya', 'summary', 'pratipada', 'bhavartha', 'english', 'vishesha', 'grammar']
APPENDIX = re.compile(r'ಪರಿಶಿಷ್ಟಮಂತ್ರಗಳು\s*[.।]?')                       # the heading of the Pariśiṣṭa mantras printed after a Maṇḍala: no Ṛks of the Saṃhitā follow until the next sūkta
MANDALA_TITLE = re.compile(r'\S*ನೆಯ\s+ಮಂಡಲವು\s*[.।]?')                    # "ಐದನೆಯ ಮಂಡಲವು.": the introduction to the next Maṇḍala begins (inside a volume)
TITLE = re.compile(r'\s*\S+(\s+\S+)?\s+ಸೂಕ್ತವು\s*[.।]?\s*')            # the sūkta's title line: an ordinal and 'sūktavu', nothing else

ORDINAL_TITLE = re.compile(r'(\S+\s+){0,3}\S*ನೆಯ\s+ಸೂಕ್ತ(ವು)?\s*[.।]?')      # "ಐದನೆಯ ಮಂಡಲದ ಒಂಭತ್ತನೆಯ ಸೂಕ್ತವು.": a title line, also with the Maṇḍala before it

def _label(t):
    mm = re.fullmatch(r'\*([^*\[\]]+?)[.:]?\*', t)
    return LABELS.get(mm.group(1).strip()) if mm else None

def add_headings(L, ref, st):
    """A Kannada file without sūkta and Ṛk headings (Vols 14, 19, 20, 21, 26: only the part labels are there): the headings are found from the
    verses themselves.  Every block under a Saṃhitā label is compared with the reference verses, in the order of the reference; a block that is
    the next verse opens that Ṛk, a block that is the rest of the verse just located (the label repeated after a page break) opens nothing.  A
    reference verse that has no label of its own is looked for among the lines between its neighbours and gets its label.  -> L with
    '## ಸೂಕ್ತ n (ಮಂಡಲ m)' and '#### ಋಕ್ n' lines put in, so that the rest of the parser reads every volume alike."""
    from rapidfuzz import fuzz, process
    keys = sorted(ref); rc = [re.sub('[०-९ ]', '', canon(' '.join(ref[k]))) for k in keys]
    cz = lambda lines: re.sub('[०-९ ]', '', canon(' '.join(kn2deva(x[2:] if x.startswith('> ') else x) for x in lines)))
    def score(b, v):
        if not b or not v: return 0
        return fuzz.ratio(b, v) if len(b) >= 0.75 * len(v) else (fuzz.partial_ratio(b, v) if len(b) >= 12 else 0)
    blocks = []; lab = labline = None; i = 0                                  # (first line, end, label line) of every block that stands under a Saṃhitā label
    while i < len(L):
        k = _label(L[i].strip())
        if k: lab, labline = k, i
        if L[i].startswith('> '):
            j = i
            while j < len(L) and L[j].startswith('> '): j += 1
            if lab == 'samhita': blocks.append((i, j, labline)); lab = None      # only the first block after the label is the verse
            i = j; continue
        i += 1
    noverse = {}                                                              # Saṃhitā labels with a block under them that is no verse
    pos = -1; spans = {}; opens = {}                                                      # line number -> key of the Ṛk that opens there
    located = []                                                              # (key index, label line, block end)
    for (i, j, ll) in blocks:
        b = cz(L[i:j]); hit = None
        if pos >= 0 and len(b) < 0.75 * len(rc[pos]) and score(b, rc[pos]) >= 80 and not (pos + 1 < len(rc) and fuzz.ratio(b, rc[pos + 1]) >= 80):
            st['Saṃhitā blocks that continue the verse before them (label repeated)'] += 1; located[-1] = (pos, located[-1][1], j); continue
        span = 1
        for k in range(pos + 1, min(pos + 6, len(rc))) if pos >= 0 else []:
            if score(b, rc[k]) >= 75:
                hit = k                                                       # the next verse that it reads as; a later one only if it reads clearly better as that
                for k2 in range(k + 1, min(pos + 6, len(rc))):                # (1.108.9 and 10 open with the same words: the verse of 10 was taken for 9)
                    if score(b, rc[k2]) >= 92 and score(b, rc[k2]) >= score(b, rc[hit]) + 3: hit = k2
                if hit != k: st['verses that read as a later verse clearly better than as the next one (taken as the later one)'] += 1
                break
            for n in (2, 3):                                                  # two or three short verses printed as one (a dvipadā pair: "॥ ೧ ॥ ॥ ೨ ॥")
                if k + n <= len(rc) and len({keys[x][:2] for x in range(k, k + n)}) == 1 and len(b) > 1.3 * len(rc[k]) and fuzz.ratio(b, ''.join(rc[k:k + n])) >= 80: hit, span = k, n; break
            if hit is not None: break
        if hit is None:
            best = process.extractOne(b, rc, scorer=fuzz.ratio)
            if best and best[1] >= 60 and best[2] > pos: hit = best[2]
            elif pos < 0:
                best = process.extractOne(b, rc, scorer=fuzz.partial_ratio)
                if best and best[1] >= 85: hit = best[2]
        if hit is None: st['Saṃhitā blocks that are no verse of the reference in order (left in the Ṛk before them)'] += 1; noverse[ll] = b; continue
        if located and hit == pos + 1 and keys[hit][:2] == keys[pos][:2] and not any(_label(L[x].strip()) not in (None, 'samhita') for x in range(located[-1][2], ll)):
            # the next verse under a repeated Saṃhitā label, with no other part between: the edition prints the two as one (the pair broken by a page)
            pl = located[-1][1]; spans[pl] = keys[hit + span - 1][2]; pos = hit + span - 1; located[-1] = (pos, pl, j)
            st['verses printed together under one number pair (one Ṛk unit for them)'] += 1; continue
        if span > 1: spans[ll] = keys[hit + span - 1][2]; st['verses printed together under one number pair (one Ṛk unit for them)'] += 1
        opens[ll] = keys[hit]; pos = hit + span - 1; located.append((pos, ll, j))
    # reference verses between two located ones that have no label: look for their lines
    xspan = {}; extra = {}                                                                # line -> (key, n lines): a label and a heading are put before it
    figopen = {}                                                              # line of a figure that stands for a verse -> key
    used = {ll for (_, ll, _) in located}; seq = list(located)
    if located:                                                               # the verses of the first sūkta that stand before the first verse located (its label garbled: 1.95.1)
        f0 = located[0][0]; g0 = next(x for x in range(f0, -1, -1) if x == 0 or keys[x - 1][:2] != keys[f0][:2])
        if g0 < f0: seq.insert(0, (g0 - 1, -1, 0))
    for a in range(len(seq) - 1):
        (k0, l0, e0), (k1, l1, e1) = seq[a], seq[a + 1]
        kprev, lprev = k0, l0; gap0 = e0; lost = []
        for k in range(k0 + 1, k1):
            best = (0, None, None)
            for x in range(e0, l1):
                if not L[x].strip() or L[x].startswith('#') or L[x].startswith('<!--') or L[x].strip().startswith('*'): continue
                for n in (1, 2, 3, 4):
                    seg = L[x:x + n]
                    if x + n > l1 or any(not y.strip() or y.strip().startswith('*') or y.startswith('<!--') for y in seg): break
                    sc = fuzz.ratio(cz(seg), rc[k])
                    if sc > best[0]: best = (sc, x, n)
            if best[0] >= 75 and k == kprev + 1 and keys[k][:2] == keys[kprev][:2] and not any(_label(L[x].strip()) not in (None, 'samhita') for x in range(e0, best[1])):
                (spans if lprev in opens else xspan)[lprev] = keys[k][2]; kprev = k; e0 = best[1] + best[2]      # the second verse of a pair, after a page break, under the label of the first
                st['verses printed together under one number pair (one Ṛk unit for them)'] += 1
            elif best[0] >= 75:
                kprev, lprev = k, best[1]
                extra[best[1]] = (keys[k], best[2]); e0 = best[1] + best[2]; st['verses without a Saṃhitā label, found by their letters (label restored)'] += 1
                if k + 1 == k1 and keys[k][:2] == keys[k1][:2] and l1 in opens and l1 not in spans and not any(_label(L[x].strip()) not in (None, 'samhita') for x in range(e0, l1)):
                    xspan[best[1]] = keys[k1][2]; del opens[l1]; st['verses printed together under one number pair (one Ṛk unit for them)'] += 1      # its second verse follows under a repeated label
            else: lost.append(k)
        if lost:
            # the verse is not in the supplied text as letters.  Places where a Ṛk opens all the same: a Saṃhitā label with a figure (the verse is a picture
            # in the supplied text) or with a block that is no verse under it; a figure after which the parts start over (no label at all).  If there
            # are exactly as many such places between the two neighbours as verses lost, each place is its verse, in order: the count makes it certain.
            pts = []; lastk = None
            for x in range(gap0, l1):
                t = L[x].strip(); kd_ = _label(t)
                if kd_ == 'samhita' and x not in used and x not in opens:
                    nx = next((y for y in range(x + 1, l1) if L[y].strip()), None)
                    far = x in noverse and max(fuzz.partial_ratio(rc[k], noverse[x]) for k in lost + [k0, k1] if 0 <= k < len(rc)) < 60      # the block under it has nothing of a verse here (it is the bhāṣya: verse and Pada lost)
                    if nx is not None and (L[nx].strip().startswith('[figure') or far): pts.append(('label', x))
                    elif x in noverse: pts.append(('doubt', x))                # a block that may be part of a verse (verses printed in pairs): nothing is decided by counting here
                elif t.startswith('[figure') and not (pts and pts[-1][0] == 'label' and not any(_label(L[y].strip()) for y in range(pts[-1][1] + 1, x))):
                    nk = next((_label(L[y].strip()) for y in range(x + 1, l1) if _label(L[y].strip())), None)
                    if lastk in ORDER and nk in ('pada', 'bhashya', 'pratipada') and ORDER.index(nk) < ORDER.index(lastk): pts.append(('figure', x))
                if kd_: lastk = kd_
            if len(pts) == len(lost) and not any(h == 'doubt' for h, x in pts) and not any(x in extra for x in range(gap0, l1)):
                for (how, x), k in zip(pts, lost):
                    if how == 'label': opens[x] = keys[k]
                    else: figopen[x] = keys[k]
                    st['Ṛks whose verse is a picture or is missing in the supplied text, opened at their Saṃhitā label or figure (the verse stands in the reference)'] += 1
            else: st['reference verses not found between their neighbours'] += len(lost)
    out = []; cur_s = None; marks = sorted(list(opens.items()) + [(x, k) for x, (k, n) in extra.items()] + list(figopen.items()))
    # where a new sūkta begins: at its title line if there is one after the Ṛk before it
    sukta_at = {}; prev_line = 0
    for x, key in marks:
        if (key[0], key[1]) != cur_s:
            tl = [y for y in range(prev_line, x) if not L[y].startswith('> ') and ORDINAL_TITLE.fullmatch(L[y].strip())]
            if tl:
                y = tl[-1]; strict = TITLE.fullmatch(L[y].strip()) and cur_s is not None
                sukta_at[y + 1 if strict else y] = key; st['sūkta headings put at the title line'] += 1
            else: sukta_at[x] = key; st['sūkta headings put before the first verse (no title line found)'] += 1
            cur_s = (key[0], key[1])
        prev_line = x + 1
    kd = lambda n: str(n).translate(str.maketrans('0123456789', '೦೧೨೩೪೫೬೭೮೯'))
    for x, l in enumerate(L):
        if x in sukta_at: out += [f'## ಸೂಕ್ತ {kd(sukta_at[x][1])} (ಮಂಡಲ {kd(sukta_at[x][0])})', '']
        if x in opens: out += [f'#### ಋಕ್ {kd(opens[x][2])}' + (f'-{kd(spans[x])}' if x in spans else ''), '']; st['Ṛk headings made from the verses'] += 1
        if x in figopen: out += [f'#### ಋಕ್ {kd(figopen[x][2])}', '', '*ಸಂಹಿತಾಪಾಠಃ*', '']; st['Ṛk headings made from the verses'] += 1
        if x in extra: out += [f'#### ಋಕ್ {kd(extra[x][0][2])}' + (f'-{kd(xspan[x])}' if x in xspan else ''), '', '*ಸಂಹಿತಾಪಾಠಃ*', '']; st['Ṛk headings made from the verses'] += 1
        out.append(l)
        if any(x == y + n - 1 for y, (k, n) in extra.items()) and x + 1 < len(L) and L[x + 1].startswith('> ') and l.startswith('> '): out.append('')      # the verse ends here: what follows in the block is not verse
    return out

def fix_headings(L, ref, mandalas, st):
    """A Kannada file that has its headings: two faults of the headings are repaired from the reference before the file is read.
    (1) a sūkta heading with a Maṇḍala the volume has not (a misread running head) takes the Maṇḍala of the sūkta before it;
    (2) a Ṛk heading whose number is already used in its sūkta, or whose verse is not the reference verse of that number, takes the next number
        if the verse under it is that reference verse (a misprinted or misread verse number: "೧೦" twice in 5.4)."""
    from rapidfuzz import fuzz
    cz = lambda lines: re.sub('[०-९ ]', '', canon(' '.join(kn2deva(x[2:]) for x in lines)))
    kd = lambda n: str(n).translate(str.maketrans('0123456789', '೦೧೨೩೪೫೬೭೮೯'))
    out = list(L); m = s = None; seen = set(); last = 0
    for i, l in enumerate(L):
        t = l.strip()
        mm = re.match(r'## ಮಂಡಲ ([೦-೯]+)\s*$', t)
        if mm and int(mm.group(1).translate(KD)) not in mandalas: out[i] = ''; st['Maṇḍala headings with a Maṇḍala the volume has not, dropped'] += 1; continue
        mm = re.match(r'## ಸೂಕ್ತ ([೦-೯]+) \(ಮಂಡಲ ([೦-೯]+)\)', t)
        if mm:
            s_, m_ = int(mm.group(1).translate(KD)), int(mm.group(2).translate(KD))
            if m_ not in mandalas and m in mandalas: m_ = m; out[i] = f'## ಸೂಕ್ತ {kd(s_)} (ಮಂಡಲ {kd(m_)})'; st['sūkta headings with a Maṇḍala the volume has not, given the Maṇḍala before them'] += 1
            m, s, seen, last = m_, s_, set(), 0; continue
        mm = re.match(r'#### ಋಕ್ ([೦-೯]+)\s*$', t)
        if not mm or s is None: continue
        n = int(mm.group(1).translate(KD)); blk = []; lab = False
        for j in range(i + 1, min(i + 60, len(L))):
            if L[j].startswith('#'): break
            if _label(L[j].strip()): 
                if lab: break
                lab = _label(L[j].strip()) == 'samhita'
                if not lab: break
            elif lab and L[j].startswith('> '): blk.append(L[j])
            elif blk: break
        b = cz(blk) if blk else ''
        sc = lambda r: fuzz.ratio(b, re.sub('[०-९ ]', '', canon(' '.join(ref[(m, s, r)])))) if b and (m, s, r) in ref else 0
        if (n in seen or (b and sc(n) < 60)) and (last + 1) not in seen and last + 1 != n and sc(last + 1) >= 75:
            out[i] = f'#### ಋಕ್ {kd(last + 1)}'; st['Ṛk headings renumbered from the verse under them'] += 1; n = last + 1
        seen.add(n); last = n
    return out

def parse_kn(vol, ref=None, mandalas=()):
    """-> (units in order, counters).  A unit: {kind, m, s, rk, kn: [items]}; an item is ['text', line] | ['block', [lines]] | ['page', n, head] | ['figure', path] | ['break']."""
    L = open(vol_paths(vol)['kn'], encoding='utf8').read().split('\n'); st = collections.Counter()
    if ref and not any(l.startswith('#### ಋಕ್ ') for l in L): L = add_headings(L, ref, st)
    elif ref: L = fix_headings(L, ref, mandalas, st)
    sfix = {}; sp = os.path.join(vol_paths(vol)['data'], 'source_fixes.tsv')          # corrections of the supplied text (DESIGN §3.3): the file is never edited
    if os.path.exists(sp):
        for r in list(csv.reader(open(sp, encoding='utf8'), delimiter='\t'))[1:]:
            if len(r) >= 3: sfix[(r[0].strip(), r[1].strip())] = r[2].strip()
    units = []; cur = None; m = s = rk = rk_to = None; appendix = False; mand = None; expect_head = False; lastpage = None; pending = None      # pending: the introduction of the next sūkta, begun at its title line
    def start(kind):
        nonlocal cur
        cur = dict(kind=kind, m=m, s=s, rk=rk, kn=[]); units.append(cur)
        if rk and rk_to: cur['rk_to'] = rk_to                                 # verses printed together: the unit stands for Ṛks rk … rk_to
        return cur
    def ensure():
        if cur is None: start('front' if s is None else ('intro' if rk is None else 'loose'))
        return cur
    mtitle = set(); nexth = None                                              # a Maṇḍala title line counts only when no Ṛk heading follows it before the next sūkta heading
    for i in range(len(L) - 1, -1, -1):
        if L[i].startswith('#### ಋಕ್ ') or L[i].startswith('## ಸೂಕ್ತ '): nexth = L[i][:3]
        elif MANDALA_TITLE.fullmatch(L[i].strip()) and nexth == '## ': mtitle.add(i)
    for i, l in enumerate(L):
        t = l.strip()
        if i < 6 and (l.startswith('# ') or (t.startswith('*The Kannada text') and t.endswith('*'))): continue
        if t == '---' or t.startswith('**Progress note:**'): continue
        mm = re.match(r'<!-- (printed|roman) (\S+) -->', t)
        if mm:
            lastpage = [ 'page', (int(mm.group(2)) if mm.group(1) == 'printed' else mm.group(2)), '']; ensure()['kn'].append(lastpage); expect_head = True; st['pages'] += 1; continue
        if t.startswith('*[') and t.endswith(']*'):
            if expect_head and lastpage is not None: lastpage[2] = t[2:-2].strip(); expect_head = False; st['running heads'] += 1
            else: st['bracketed lines of the Kannada file (not original text)'] += 1; ensure()['kn'].append(['knnote', t[2:-2]])
            continue
        if t: expect_head = False
        mm = re.match(r'## ಮಂಡಲ ([೦-೯]+)\s*$', t)
        if mm: m = int(mm.group(1).translate(KD)); continue
        mm = re.match(r'## ಸೂಕ್ತ ([೦-೯]+) \(ಮಂಡಲ ([೦-೯]+)\)', t)
        if mm:
            s = int(mm.group(1).translate(KD)); m = int(mm.group(2).translate(KD)); rk = None; appendix = False; st['sūktas'] += 1
            if mand is not None: mand['m'] = m; mand = None
            if pending is not None: pending['m'], pending['s'] = m, s; cur = pending; pending = None; st['sūkta introductions begun at their title line'] += 1
            else: start('intro')
            continue
        if t == '## ಪೀಠಿಕೆ': start('front'); cur['kind'] = 'preface'; continue
        mm = re.match(r'#### ಋಕ್ ([೦-೯]+)(?:\s*[-–]\s*([೦-೯]+))?', t)
        if mm and appendix: ensure()['kn'].append(['text', l.rstrip()]); continue      # a mantra number inside the Pariśiṣṭa is text of the Pariśiṣṭa
        if mm: rk = int(mm.group(1).translate(KD)); rk_to = int(mm.group(2).translate(KD)) if mm.group(2) else None; cur = None; st['Ṛk headings'] += 1; continue
        fx = sfix.get((f'{m}.{s}.{rk}', t))
        mm = re.fullmatch(r'\*([^*\[\]]+?)[.:]?\*', t)
        if (mm and mm.group(1).strip() in LABELS) or (fx and fx.startswith('label:')):
            kind = fx[6:] if fx else LABELS[mm.group(1).strip()]; st['label ' + kind] += 1
            if fx: st['labels restored from the corrections list (data/source_fixes.tsv)'] += 1
            if appendix or pending is not None or (cur is not None and cur['kind'] in ('intro', 'mandala') and rk is None): ensure()['kn'].append(['label', kind]); continue      # a label inside a sūkta's introduction (Sāyaṇa's introductory block)
            prev = next((u for u in reversed(units) if u['s'] == s and u['rk'] == rk and u['m'] == m and u['kind'] == kind), None) if rk else None
            if prev is not None: cur = prev; cur['kn'].append(['break'])          # the label repeated after a page break: the same part goes on
            else: start(kind)
            continue
        if not t:
            if cur is not None and cur['kn'] and cur['kn'][-1][0] != 'break': cur['kn'].append(['break'])
            continue
 
        if i in mtitle and s is not None and (rk is not None or appendix) and pending is None:      # the introduction to the next Maṇḍala: a unit of its own (its Maṇḍala is set at the next sūkta heading)
            s = rk = rk_to = None; appendix = False; mand = start('mandala'); st['introductions to a Maṇḍala inside the volume (one unit each)'] += 1
        if APPENDIX.fullmatch(t) and s is not None and not appendix:                 # the Pariśiṣṭa: one unit of its own after the sūkta, to the next sūkta
            rk = rk_to = None; appendix = True; start('appendix'); st['Pariśiṣṭa sections (one unit each, after their sūkta)'] += 1
        if TITLE.fullmatch(t) and pending is None and (s is not None or mand is not None) and not (cur is not None and cur['kind'] == 'intro' and rk is None and not any(it[0] in ('text', 'block') for it in cur['kn'])):
            appendix = False                                                         # the title line of the next sūkta: its introduction begins here (not the title of the sūkta whose heading stands just above it)
            pending = dict(kind='intro', m=m, s=None, rk=None, kn=[]); units.append(pending); cur = pending
        u = ensure()
        if l.startswith('> '):
            if u['kn'] and u['kn'][-1][0] == 'block': u['kn'][-1][1].append(l[2:].rstrip())
            else: u['kn'].append(['block', [l[2:].rstrip()]]); st['Sanskrit blocks'] += 1
        elif t.startswith('[figure'): u['kn'].append(['figure', t]); st['figures'] += 1
        elif STRAY.fullmatch(t) or (u['kind'] != 'english' and STRAY_LATIN.fullmatch(t)):
            u['kn'].append(['stray', t]); st['stray lines removed (record: review/stray_lines_removed.tsv)'] += 1
        else: u['kn'].append(['text', l.rstrip()])
    for u in units:
        while u['kn'] and u['kn'][-1][0] == 'break': u['kn'].pop()
    return units, st

def words(s): return [w for w in re.split(r'[\s।॥]+', strip_ac(s)) if w and not re.fullmatch('[०-९0-9]+', w)]

def compare_verses(vol, units, ref):
    """Every Saṃhitā unit against the reference verse of its number: is it that verse, and where do the letters differ?
    A differing word of the edition is 'supported' when the same letters stand in the Pada-pāṭha or the bhāṣya of the same Ṛk (so it is the
    edition's reading, not a slip of the machine reading: DESIGN §13, F17); otherwise 'unsupported'."""
    by = {(u['m'], u['s'], u['rk'], u['kind']): u for u in units}; rows = []; st = collections.Counter(); kfix = []
    dec = {}; dp = os.path.join(vol_paths(vol)['data'], 'verse_decisions.tsv')        # the editor's decisions from the printed book: they outlive every re-run
    if os.path.exists(dp):
        for r in list(csv.reader(open(dp, encoding='utf8'), delimiter='\t'))[1:]:
            if len(r) >= 4: dec[(r[0].strip(), canon(r[1]), canon(r[2]))] = r[3].strip()
    for u in units:
        if u['kind'] != 'samhita': continue
        key = (u['m'], u['s'], u['rk']); st['Saṃhitā units'] += 1
        ed = ' '.join(kn2deva(x) for it in u['kn'] if it[0] == 'block' for x in it[1])
        if key not in ref: st['no reference verse with this number'] += 1; rows.append((key, 'no reference verse', '', ed[:60], '')); u['ref'] = None; continue
        u['ref'] = [x for r_ in range(key[2], (u.get('rk_to') or key[2]) + 1) for x in ref.get((key[0], key[1], r_), [])]; rv = ' '.join(u['ref'])
        if not canon(ed).strip():                                             # a verse whose label was restored stands in plain lines, not in a block
            tx = [kn2deva(it[1]) for it in u['kn'] if it[0] == 'text'][:6]; cands = [' '.join(tx[:n]) for n in range(1, len(tx) + 1)]
            ed = max(cands, key=lambda e: difflib.SequenceMatcher(None, canon(rv), canon(e), autojunk=False).ratio(), default='')
            if difflib.SequenceMatcher(None, canon(rv), canon(ed), autojunk=False).ratio() < 0.6: ed = ''
        if not canon(ed).strip():                                             # a picture or a gap in the supplied text: the reference verse stands for it (listed for the editor)
            st['verse not in the supplied text as letters (a picture or a gap): the reference verse stands for it'] += 1; rows.append((key, 'verse missing in the supplied text', rv[:60], '', 'a picture or a gap; the reference verse is shown')); u['diffs'] = None; continue
        a, b = canon(rv), canon(ed); ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
        u['match'] = round(ratio, 3)
        if a == b or habit(rv) == habit(ed): st['equal to the reference (letters; spelling habits apart)'] += 1; u['diffs'] = []; continue
        if ratio < 0.6: st['does not look like the reference verse of its number'] += 1; rows.append((key, 'not this verse?', rv[:60], ed[:60], f'{ratio:.2f}')); u['diffs'] = None; continue
        st['same verse, letters differ'] += 1
        rw, ew = words(rv), words(ed)
        # the witnesses inside the edition itself: the Pada-pāṭha and the word meanings of the same Ṛk (user, Nov 13 2026: where they have
        # the reference form, the supplied verse is a misreading and is settled without the editor)
        wit = ''
        for kind in ('pada', 'pratipada'):
            o = by.get((u['m'], u['s'], u['rk'], kind))
            if not o: continue
            if kind == 'pada': wit += ' ' + ' '.join(habit(w) for it in o['kn'] if it[0] == 'block' for x in it[1] for w in kn2deva(x).split())
            else:                                                             # of the word meanings only the headwords (what stands before the dash of each entry)
                txt = ' '.join(it[1] for it in o['kn'] if it[0] == 'text')
                wit += ' ' + ' '.join(habit(w) for e in re.split(r'[।॥]', txt) for w in kn2deva(re.split(r'[—–-]', e)[0]).split())
        def judge(r_, e_):
            a_, b_ = habit(r_), habit(e_); rf = ef = False; seen = False
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a_, b_, autojunk=False).get_opcodes():
                if tag == 'equal': continue
                seen = True                                                   # several windows round the differing letters: sandhi changes a word's end in the verse
                for lo, hi in ((2, 0), (3, 0), (2, 1), (1, 1), (1, 2), (0, 2), (2, 2)):
                    g = a_[max(0, i1 - lo):i2 + hi]; h = b_[max(0, j1 - lo):j2 + hi]
                    if len(g) >= 3 and g in wit: rf = True
                    if len(h) >= 3 and h in wit: ef = True
            if not seen: return 'undecided'
            if rf: return 'misread'                       # the Pada-pāṭha or a headword of the word meanings has the reference form: the supplied verse is misread
                                                          # (also when the other of the two repeats the misreading: 3.40.2, Pada ತತೃಸಿಂ, headword ತಾತೃಪಿಂ; user, Nov 13 2026)
            if ef and not rf: return 'edition'            # they have the same form as the supplied verse: a reading of the edition
            return 'undecided'
        diffs = []
        sm = difflib.SequenceMatcher(None, [canon(w) for w in rw], [canon(w) for w in ew], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal': continue
            r_, e_ = ' '.join(rw[i1:i2]), ' '.join(ew[j1:j2])
            if canon(r_) == canon(e_) or habit(r_) == habit(e_) or ''.join(habit(w) for w in rw[i1:i2]) == ''.join(habit(w) for w in ew[j1:j2]): st['places that differ in spelling habit only (not listed)'] += 1; continue
            how = judge(r_, e_) if r_ and e_ else 'undecided'
            d_ = dec.get((f'{key[0]}.{key[1]}.{key[2]}', canon(r_), canon(e_)))
            # user, Nov 13 2026 (after checking six places against the printed book, all six agreeing with the reference): the reference is the
            # correct source; every difference of the supplied verse is taken as a misreading of the machine text and gets no footnote.
            # Only a place the editor marks 'edition' in data/verse_decisions.tsv (the printed book really differs) is footnoted.
            state = 'edition' if d_ == 'edition' else 'misread'
            why = ('the editor: the printed book differs' if d_ == 'edition' else 'checked by the editor against the printed book' if d_ == 'misread' else
                   'the Pada-pāṭha or the word meanings have the reference form' if how == 'misread' else 'by rule: the reference is taken as correct')
            diffs.append([r_, e_, state]); st['differing places: ' + ('footnoted (edition reading)' if state == 'edition' else why)] += 1
            rows.append((key, 'verse differs', r_, e_, ('edition reading — footnote' if state == 'edition' else 'misread — ' + why)))
        u['diffs'] = diffs
        # the Kannada book's verse, corrected from the reference in the same places (user, Nov 13 2026): only the differing words are replaced,
        # written in the edition's own spelling habit (anusvāra for the class nasal and for a final m); the supplied lines stay in u['kn']
        lines = [x for it in u['kn'] if it[0] == 'block' for x in it[1]]; spans = []
        for li, line in enumerate(lines):
            for mm in re.finditer(r'[^\s।॥]+', line):
                if not re.fullmatch('[೦-೯0-9]+', mm.group(0)): spans.append((li, mm.start(), mm.end()))
        if len(spans) == len(ew):
            edits = []
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == 'equal' or j1 == j2: continue
                r_, e_ = ' '.join(rw[i1:i2]), ' '.join(ew[j1:j2])
                if not r_ or canon(r_) == canon(e_) or habit(r_) == habit(e_) or ''.join(habit(w) for w in rw[i1:i2]) == ''.join(habit(w) for w in ew[j1:j2]): continue
                if dec.get((f'{key[0]}.{key[1]}.{key[2]}', canon(r_), canon(e_))) == 'edition': continue
                if spans[j1][0] != spans[j2 - 1][0]: st['Kannada verse: a correction that would cross a line, left'] += 1; continue
                new = ' '.join(deva2kn(re.sub('म्$', 'ं', w)) for w in rw[i1:i2]); edits.append((spans[j1][0], spans[j1][1], spans[j2 - 1][2], new))
            if edits:
                new_lines = list(lines)
                for li, a_, b_, new in sorted(edits, key=lambda x: (x[0], -x[1])):
                    kfix.append((key, new_lines[li][a_:b_], new)); new_lines[li] = new_lines[li][:a_] + new + new_lines[li][b_:]
                u['kn_corrected'] = new_lines; st['Kannada verses corrected from the reference'] += 1; st['Kannada verse words replaced'] += len(edits)
        else: st['Kannada verse: words could not be counted off against the comparison, left as supplied'] += 1
        if not diffs: st['same verse, letters differ'] -= 1; st['equal to the reference (letters; spelling habits apart)'] += 1
    return rows, st, kfix

def build(vol, mandalas):
    ref = read_reference(mandalas); units, st = parse_kn(vol, ref, mandalas)
    # merge parts that the Kannada file gives twice under one key (should not happen after the label rule above)
    first = next((u for u in units if u['kind'] == 'intro'), None)               # what stands after the preface and before the first sūkta heading is that sūkta's introduction
    loose = [u for u in units if u['s'] is None and u['kind'] not in ('preface', 'mandala')]
    if first is not None and loose:
        pre = []
        for u in loose: pre += ([['label', u['kind']]] if u['kind'] in ('bhashya',) else []) + u['kn']; units.remove(u)
        first['kn'] = pre + first['kn']; st['parts before the first sūkta heading joined to its introduction'] = len(loose)
    for u in units: u['id'] = unit_id(vol, u)
    ids = collections.Counter(u['id'] for u in units); st['unit ids used twice'] = sum(1 for v in ids.values() if v > 1)
    # the skeleton from the reference: which sūktas, how many verses
    suktas = sorted({(u['m'], u['s']) for u in units if u['s'] is not None and u['m'] is not None}); sk = []
    for (m, s) in suktas:
        nref = len({r for (mm, ss, r) in ref if mm == m and ss == s}); have = sorted({r for u in units if u['m'] == m and u['s'] == s and u['kind'] == 'samhita' for r in range(u['rk'], (u.get('rk_to') or u['rk']) + 1)})
        sk.append((m, s, nref, len(have), 'ok' if have == list(range(1, nref + 1)) else f'Ṛks present: {have}'))
    rows, st2, kfix = compare_verses(vol, units, ref)
    P = vol_paths(vol); os.makedirs(P['data'], exist_ok=True); os.makedirs(P['review'], exist_ok=True)
    save_units(vol, units)
    with open(os.path.join(P['review'], 'source_faults.tsv'), 'w', encoding='utf8') as f:
        f.write('maṇḍala.sūkta.ṛk\tkind\treference\tKannada edition (supplied text)\tnote\tdecision\n')
        for key, kind, a, b, n in rows:
            if kind != 'verse differs' or n.startswith('edition'): f.write(f'{key[0]}.{key[1]}.{key[2]}\t{kind}\t{a}\t{b}\t{n}\t\n')      # the editor's list holds only what is still open (user, Nov 13 2026)
    with open(os.path.join(P['review'], 'stray_lines_removed.tsv'), 'w', encoding='utf8') as f:      # a record only (user, Nov 13 2026: they really are strays; not a list for the editor)
        f.write('maṇḍala.sūkta.ṛk\tin\tline of the supplied text, not printed\n')
        for u in units:
            for it in u['kn']:
                if it[0] == 'stray': f.write(f"{u.get('m') or ''}.{u.get('s') or ''}.{u.get('rk') or ''}\t{u['kind']}\t{it[1]}\n")
    with open(os.path.join(P['review'], 'verse_misreadings_settled.tsv'), 'w', encoding='utf8') as f:      # the record of what the script settled; not a list for the editor
        f.write('maṇḍala.sūkta.ṛk\treference (printed)\tsupplied text (taken as misread)\thow it was settled\n')
        for key, kind, a, b, n in rows:
            if n.startswith('misread'): f.write(f'{key[0]}.{key[1]}.{key[2]}\t{a}\t{b}\t{n[10:]}\n')
    with open(os.path.join(P['review'], 'kannada_verse_corrections.tsv'), 'w', encoding='utf8') as f:
        f.write('maṇḍala.sūkta.ṛk\tsupplied text\tprinted in the Kannada book (from the reference)\n')
        for key, a, b in kfix: f.write(f'{key[0]}.{key[1]}.{key[2]}\t{a}\t{b}\n')
    kinds = collections.Counter(u['kind'] for u in units)
    rep = [f'# Vol {vol}: structure report (rv structure)', '', f'Units: {len(units)} (' + ', '.join(f'{k} {v}' for k, v in sorted(kinds.items())) + ')', '',
           '## Read from the Kannada file'] + [f'- {k}: {v}' for k, v in sorted(st.items())] + ['',
           '## Against the reference text (verses)', f'- sūktas in the volume: {len(sk)}; with every reference verse present once, in order: {sum(1 for x in sk if x[4] == "ok")}'] + \
          [f'  - {m}.{s}: reference {n} verses, volume {h}: {note}' for m, s, n, h, note in sk if note != 'ok'] + [f'- {k}: {v}' for k, v in sorted(st2.items())] + ['',
           'Every differing place is a row of `review/source_faults.tsv` (column "decision" for the editor).']
    open(os.path.join(P['review'], 'structure_report.md'), 'w', encoding='utf8').write('\n'.join(rep) + '\n')
    print('\n'.join(rep)); return units
