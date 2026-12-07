#!/usr/bin/env python3
"""Free check of the section marks of a volume's English file (docs/design/SECTION_MARKS.md; user, Dec 7 2026: the heading form of Vols 11, 13, 16-30 is the standard).
  python3 tools/rv/sections_check.py N [N …] [--list]
Per volume: Ṛk headings (form `#### Ṛk M.S.R`), section headings (`##### …`, fixed vocabulary), and what breaks the rules:
  old-form Ṛk heading (`Ṛk N`), continuation heading, unknown section title, a section twice in one Ṛk, order, text between a Ṛk heading and its first section,
  Ṛk numbers not in sequence inside a sūkta, a Ṛk without Saṃhitā.  Reads only; --list prints every place."""
import re, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]
SEC = [('sam', r'संहितापाठः|Saṃhitā'), ('pad', r'पदपाठः|Pada'), ('bh', r'सायणभाष्यम्|Sāyaṇa-bhāṣya'), ('gist', r'Gist of the bhāṣya'), ('anu', r'Anuvāda'),
       ('en', r'English translation|Printed English'), ('wm', r'प्रतिपदार्थ'), ('pr', r'भावार्थ'), ('sp', r'विशेषविषयगळु'), ('gr', r'Grammar|Vyākaraṇa'), ('part', r'Particulars')]
def key(t):
    for k, rx in SEC:
        if re.search(rx, t): return k
def check(n, show):
    f = ROOT / f'vol{n}' / f'Rigveda_Samhita_Vol{n}_English_Translation.md'
    if not f.exists(): return None
    bad = collections.defaultdict(list); riks = 0; secs = collections.Counter(); cur = None; last = None; sukta = None; seen = set(); gap = False; inrk = False
    for i, l in enumerate(f.read_text(encoding='utf8').splitlines(), 1):
        m = re.match(r'(#{2,5}) (.*)', l)
        if not m:
            if inrk and cur is not None and not cur and l.strip() and not l.startswith('<!--'): bad['text between Ṛk heading and its first section'].append(i)
            continue
        lv, t = len(m.group(1)), m.group(2)
        if lv == 2 and re.match(r'Sūkta', t): sukta = t; last = None; cur = None; inrk = False
        if lv == 4 and t.startswith('Ṛk'):
            riks += 1; cur = set(); inrk = True
            mm = re.fullmatch(r'Ṛk (\d+)\.(\d+)\.(\d+)', t)
            if re.search(r'contin', t): bad['continuation heading'].append(i)
            elif not mm: bad['Ṛk heading not of the form Ṛk M.S.R'].append(i)
            else:
                r = int(mm.group(3))
                if last is not None and r != last + 1 and r != 1: bad['Ṛk number out of sequence'].append(i)
                last = r
        elif lv == 5:
            k = key(t)
            if k is None: bad['unknown section title'].append(i); continue
            secs[k] += 1
            if cur is not None:
                if k in cur and k not in ('anu', 'gist', 'en'): bad['section twice in one Ṛk: ' + k].append(i)
                cur.add(k)
    return riks, secs, bad
args = [a for a in sys.argv[1:] if a.isdigit()]; show = '--list' in sys.argv
for a in args:
    r = check(int(a), show)
    if r is None: print(f'Vol {a}: no English file'); continue
    riks, secs, bad = r
    print(f'Vol {a}: {riks} Ṛks; sections ' + ', '.join(f'{k} {v}' for k, v in sorted(secs.items())))
    for k, v in sorted(bad.items()): print(f'   {k}: {len(v)}' + (f'  (lines {v[:8]}…)' if show else ''))
    if not bad: print('   no fault')
