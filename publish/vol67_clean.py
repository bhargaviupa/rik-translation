#!/usr/bin/env python3
"""Clean Volume 6 / Volume 7 working drafts for publication.  python3 vol67_clean.py 6|7"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).resolve().parent / "work"; OUT.mkdir(exist_ok=True)
ADH = {6: 'The Fifth Adhyāya of the First Aṣṭaka', 7: 'The Sixth Adhyāya of the First Aṣṭaka', 8: 'The Seventh Adhyāya of the First Aṣṭaka', 9: 'The Eighth Adhyāya of the First Aṣṭaka', 10: 'The First Adhyāya of the Second Aṣṭaka', 11: 'The Second Adhyāya of the Second Aṣṭaka', 13: 'The Fourth Adhyāya of the Second Aṣṭaka'}
SAM = re.compile(r'^\*\*(?:॥ संहिता(?:पाठः|खण्डः) ॥ — )?Saṃhitā')


def clean9(vol=9, first=113):
    text = (ROOT / f"vol{vol}" / f"Rigveda_Samhita_Vol{vol}_English_Translation.md").read_text(encoding='utf-8')
    i = text.rfind('**Progress note'); text = text[:i] if i > 0 else text
    k = text.find('## Sūkta %d' % first); front = text[:k]; body = text[k:]
    out = []
    fl = front.split('\n')          # the Pīṭhike (preface of the original) stands before the first sūkta in the English file: keep it (it is page 8 of the common front pages, slot original_preface)
    ps = next((i for i, l in enumerate(fl) if re.match(r'^## (Pīṭhike|Preface)', l)), None)
    if ps is not None:
        pe = next((i for i in range(ps + 1, len(fl)) if re.match(r'^## ', fl[i]) or fl[i].strip() == '---'), len(fl))
        out.append('# Pīṭhike — Preface of H. P. Venkata Rao')
        for l in fl[ps + 1:pe]:
            if re.match(r'^\*\((PDF |Translated at)', l): continue          # a working remark of the file, not text of the preface
            if re.match(r'^\*\*(Source|Covers|Page offset|Reference aids|Conventions|Status):\*\*', l) or re.match(r'^\*\(Ornament:', l): continue   # set-up notes of the file, not preface text
            m = re.match(r'^### Printed p\. (\S+)', l)
            out.append('<div class="pgmark">original p. %s</div>' % m.group(1) if m else l)
    out.append('# ' + ADH[vol])
    lines = body.split('\n')
    def incipit(i):
        # sūkta heading without a name (Vol 11 from Sūkta 139): first two words of its first IAST Saṃhitā line
        seen_rk1 = False
        for ln in lines[i+1:i+1500]:
            if re.match(r'^#{3,4} Ṛk 1\b', ln): seen_rk1 = True; continue
            mm = re.match(r'^> \*([^*|]+)', ln) if seen_rk1 else None
            if mm: return ' '.join(re.sub(r'[\u0300-\u036f]', '', mm.group(1)).split()[:2])
        return ''
    for i, ln in enumerate(lines):
        m = re.match(r'^## Sūkta (\d+) — \*?([^*(]+?)\*? ?(?:\(.*)?$', ln)
        if m: out.append('## Sūkta %s — "%s"' % (m.group(1), m.group(2).strip())); continue
        m = re.match(r'^## Sūkta (\d+)\s*$', ln)
        if m: out.append('## Sūkta %s — "%s"' % (m.group(1), incipit(i))); continue
        m = re.match(r'^### Printed p\. (\S+)', ln)
        if m: out.append('<div class="pgmark">original p. %s</div>' % m.group(1)); continue
        m = re.match(r'^#{3,4} Ṛk (\d+)(?: — .*)?\s*$', ln)
        if m: out.append('### Rik %s' % m.group(1)); continue
        if ln.strip() == '---': continue
        out.append(ln)
    md = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)) + '\n'
    (OUT / f'vol{vol}_clean.md').write_text(md, encoding='utf-8')
    print(f'vol{vol} cleaned:', len(md))

def clean13(vol=13, first=166):
    """Vol 13's file was written with irregular markers (Ṛk headings as #### / bold / 'Sūkta N, Ṛk N', sūkta headings ## or ###, uppercase SŪKTA, no Ṛk markers at all in 174-180): normalise to the Vol 9-11 shapes."""
    text = (ROOT / f"vol{vol}" / f"Rigveda_Samhita_Vol{vol}_English_Translation.md").read_text(encoding='utf-8')
    i = text.rfind('**Progress note'); text = text[:i] if i > 0 else text
    k = text.find('## Sūkta %d' % first); lines = text[k:].split('\n')
    SH = re.compile(r'^#{2,3} S[ūŪ]KTA? (\d+)\b(?!,)', re.I)
    RK = re.compile(r'^(?:#{3,4} |\*\*)(?:S[ūŪ]kta (\d+), )?Ṛk (\d+)\b')
    def sno(ln):
        m = SH.match(ln); return int(m.group(1)) if m and ', Ṛk' not in ln else None
    decl, cur = {}, None
    for ln in lines:
        s_ = sno(ln)
        if s_: cur = s_
        mm = re.search(r'Number of ṛks in the [Ss]ūkta\s*[:—-]\s*(\d+)', ln)
        if mm and cur and cur not in decl: decl[cur] = int(mm.group(1))
    def incipit(i):
        seen = False
        for ln in lines[i+1:i+1500]:
            if SAM.match(ln): seen = True; continue
            mm = re.match(r'^> \*([^*|]+)', ln) if seen else None
            if mm: return ' '.join(re.sub(r'[\u0300-\u036f]', '', mm.group(1)).split()[:2])
        return ''
    out, cur, rik, found, pending = ['# ' + ADH[vol]], None, 0, {}, False
    for i, ln in enumerate(lines):
        s_ = sno(ln)
        if s_ and s_ == cur:                              # a second heading line for the same sūkta (Vol 13: 166)
            continue
        if s_:
            cur, rik, pending = s_, 0, False
            m = re.match(r'^## Sūkta \d+ — \*?([^*(]+?)\*? ?(?:\(.*)?$', ln)
            out.append('## Sūkta %d — "%s"' % (cur, m.group(1).strip() if m else incipit(i)))
            pm = re.search(r'printed p\. (\d+)', ln)
            if pm: out.append('<div class="pgmark">original p. %s</div>' % pm.group(1))
            continue
        m = re.match(r'^### Printed p\. (\S+)', ln)
        if m: out.append('<div class="pgmark">original p. %s</div>' % m.group(1).rstrip(',;')); continue
        m = RK.match(ln)
        if m and cur:
            rik = int(m.group(2)); found.setdefault(cur, set()).add(rik); pending = True
            out.append('### Rik %d' % rik)
            pm = re.search(r'printed p\. (\d+)', ln)
            if pm: out.append('<div class="pgmark">original p. %s</div>' % pm.group(1))
            continue
        if cur and (SAM.match(ln) or re.match(r'^\*\*॥ ?संहिता', ln)):
            if pending: pending = False
            elif rik < decl.get(cur, 0):                 # a Saṃhitā label with no Ṛk marker before it
                rik += 1; found.setdefault(cur, set()).add(rik); out.append('### Rik %d' % rik)
            out.append(ln); continue
        if ln.strip() == '---': continue
        out.append(ln)
    md = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)) + '\n'
    (OUT / f'vol{vol}_clean.md').write_text(md, encoding='utf-8')
    print(f'vol{vol} cleaned:', len(md), 'Ṛk counts:', {k: len(v) for k, v in sorted(found.items())})


def clean(vol):
    if vol == 13: return clean13()
    if vol == 9: return clean9()
    if vol == 10: return clean9(10, 122)
    if vol == 11: return clean9(11, 137)
    audit = []
    def log(kind, ln, text): audit.append(f"- **{kind}** (draft line {ln}): {text[:240].replace(chr(10), ' ')}{'…' if len(text) > 240 else ''}")
    text = (ROOT / f"vol{vol}" / f"Rigveda_Samhita_Vol{vol}_English_Translation.md").read_text(encoding='utf-8')
    incipit = {int(n): re.sub(r'\s+', ' ', re.sub(r'[*­\[\]?]', '', w)).strip() for n, w in re.findall(r'(?m)^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*\d+\s*\|\s*$', text)}
    i = text.rfind('**Progress note')
    if i > 0: text = text[:i]; log('removed (trailing progress note)', 0, '')
    text = re.sub(r'(?<!\n)\n(?=#{1,6} )', '\n\n', text)
    text = re.sub(r'(?m)^(#{1,6} .*)\n(?!\n)', r'\1\n\n', text)
    blocks, cur, start = [], [], 1
    for ln, l in enumerate(text.split('\n'), 1):
        if l.strip() == '':
            if cur: blocks.append((start, '\n'.join(cur))); cur = []
        else:
            if not cur: start = ln
            cur.append(l)
    if cur: blocks.append((start, '\n'.join(cur)))
    out, started, cur_s, rik, explicit = [], False, None, 0, False
    for ln, blk in blocks:
        first = blk.split('\n', 1)[0]; rest = blk.split('\n', 1)[1] if '\n' in blk else ''
        if not started:
            if first.startswith('## ॥') or first.startswith('## ಪೀಠಿಕೆ'):
                started = True
            else: log('removed (draft header / contents table)', ln, blk); continue
        if first.startswith('## ಪೀಠಿಕೆ'):
            out.append('# Pīṭhike — Preface of H. P. Venkata Rao'); log('converted heading', ln, first); continue
        if first.startswith('## ॥'):
            out.append('# ' + ADH[vol])
            if vol in (7, 8):
                f0 = 81 if vol == 7 else 95
                out.append('## Sūkta %d — "%s"' % (f0, incipit.get(f0, ''))); cur_s = f0
            continue
        if blk.strip() == '---': continue
        if blk.startswith('*(Running head') or blk.startswith('*(Translated at the user'):
            log('removed (working remark)', ln, blk); continue
        m = re.match(r'^#{1,2} (?:SŪKTA|Sūkta) (\d+)\b', first)
        if not m:
            m2 = re.match(r'^\*\*[^*]*— Sūkta (\d+)\*\*', first)
            if m2 and cur_s and int(m2.group(1)) == cur_s + 1: m = m2; blk = '## Sūkta %s' % m2.group(1) + ('\n' + rest if rest else ''); first = blk.split('\n',1)[0]
        if m:
            n = int(m.group(1)); cur_s = n; rik = 0; explicit = False
            out.append(f'## Sūkta {n} — "{incipit.get(n, "")}"' if incipit.get(n) else f'## Sūkta {n}')
            pg = re.search(r'printed pp?\. (\d+)', first)
            if pg: out.append(f'<div class="pgmark">original p. {pg.group(1)}</div>')
            if rest.strip(): out.append(rest)
            continue
        m = re.match(r'^#{2,4} (?:Sūkta \d+, )?Rik (\d+)(?:\.(\d+))?(?: \(([^)]*)\))?', first)
        if m:
            rk = int(m.group(2) or m.group(1))
            if rk != rik:
                rik = rk; out.append(f'### Rik {rk}')
            explicit = True
            if rest.strip(): out.append(rest)
            continue
        m = re.match(r'^### Pages? (\w+)(?:–\w+)?(?: \(PDF [^)]*\))?(.*)$', first)
        if m:
            out.append(f'<div class="pgmark">original p. {m.group(1)}</div>')
            tail = m.group(2)
            if re.search(r'SOURCE PAGE MISSING|mis-placed', tail):
                out.append('*(' + re.sub(r'[*]', '', tail).strip(' —') + ')*')
            if rest.strip(): out.append(rest)
            continue
        if first.startswith('### (continued'): continue
        if SAM.match(first) and not re.search(r'Rik \d+\.\d+,? ?\(?(?:concluded|continued)', first) and 'Saṃhitā text (concluded' not in first:
            m = re.search(r'Rik (\d+)\.(\d+)', first)
            rk = int(m.group(2)) if m else (rik if explicit else rik + 1)
            if rk != rik:
                rik = rk; out.append(f'### Rik {rk}')
            explicit = False
        out.append(blk)
    md = '\n\n'.join(out) + '\n'
    (OUT / f'vol{vol}_clean.md').write_text(md, encoding='utf-8')
    (OUT / f'vol{vol}_audit.md').write_text(f'# Volume {vol} cleaning audit\n\n' + '\n'.join(audit) + '\n', encoding='utf-8')
    print(f'vol{vol}:', len(blocks), 'blocks in;', len(out), 'out; incipits:', len(incipit))
if __name__ == '__main__': clean(int(sys.argv[1]))
