#!/usr/bin/env python3
"""Put the Sūkta / Maṇḍala headings of a Kannada Text file where REQUIREMENTS A3/N9 want them.

  python3 tools/rv/kn_sukta_heads.py N [N …] [--write]

A sūkta begins with its heading, followed by what the original prints before the first verse (the Sāyaṇa introduction, its
ordinal line "ಎಪ್ಪತ್ತಮೂರನೆಯ ಸೂಕ್ತವು."), then the title line "ಮಂಡಲ—M ॥ ಅನುವಾಕ—A ॥ ಸೂಕ್ತ—N ॥".  kn_headings.py put the heading before the
title line, i.e. AFTER the introduction, so the introduction (and, for the first sūkta of a volume, the whole opening of the book)
stood under the heading "ಪೀಠಿಕೆ" (Preface).  This script
  * moves every existing `## ಸೂಕ್ತ N (ಮಂಡಲ M)` up to the start of that sūkta's introduction (after the page mark and running head);
  * adds the headings where a file has none (numbers from the English file when the counts agree, else the numbers of the title lines
    when they run on without a gap; otherwise nothing is written for that volume and the reason is printed);
  * ends the Preface at the first printed page 1: `## ಮಂಡಲ M` is put there when no Maṇḍala heading stands before the first sūkta
    (a volume that begins inside a Maṇḍala gets the heading of that Maṇḍala; the chapter introduction belongs under it).
Only heading lines and blank lines change; every other line stays as it is.  Without --write: report only.  With --write the file is
rewritten and a line is added to volN/review/repair_log.md."""
import re, sys, pathlib, datetime
root = pathlib.Path(__file__).resolve().parents[2]
KD = str.maketrans('0123456789', '೦೧೨೩೪೫೬೭೮೯'); ED = {c: str(i) for i, c in enumerate('೦೧೨೩೪೫೬೭೮೯')}
def kdig(n): return str(n).translate(KD)
def edig(s): return int(''.join(ED[c] for c in s))
HSUK = re.compile(r'^## ಸೂಕ್ತ ([೦-೯]+) \(ಮಂಡಲ ([೦-೯]+)\)\s*$')
TITLE = re.compile(r'^(?:>\s*)?["“”\'॥।\s]*(?:ಮಂಡಲಿ?|ಸುಂಡಲ)\s*[-—–]+\s*([೦-೯]+).*ಸೂಕ್ತ\s*[-—–]+\s*([೦-೯]+)')
TITLE2 = re.compile(r'^(?:>\s*)?ಸೂಕ್ತ\s*[-—–]+\s*([೦-೯]+)\s*$')
ORD = re.compile(r'^.{0,60}ಸೂಕ್ತವು\.?\s*$')
BR = re.compile(r'^\*\[೧ ಸಾಯಣಭಾಷ್ಯಂ ೧\]\*\s*$')
def process(vol, write):
    global prev_m
    kf = root / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_Kannada_Text.md'
    kn = kf.read_text(encoding='utf8').split('\n')
    # 1 take the existing sūkta headings out
    heads = []; keep = []; 
    for l in kn:
        m = HSUK.match(l)
        if m: heads.append((edig(m.group(1)), edig(m.group(2)))); keep.append(None); continue
        keep.append(l)
    # remove the blank line that followed a removed heading
    lines = []; skip_blank = False
    for l in keep:
        if l is None: skip_blank = True; continue
        if skip_blank and not l.strip(): skip_blank = False; continue
        skip_blank = False; lines.append(l)
    # 2 the title lines (one per sūkta)
    tl = []
    for i, l in enumerate(lines):
        m = TITLE.match(l.strip())
        if m:
            if tl and tl[-1][1] is None and (tl[-1][2] == edig(m.group(2)) or i - tl[-1][0] <= 3): tl[-1] = (tl[-1][0], edig(m.group(1)), edig(m.group(2))); continue
            if tl and tl[-1][2] == edig(m.group(2)) and tl[-1][1] is not None: continue          # the same sūkta line printed twice (Vol 28 Sūkta 48), at any distance
            tl.append((i, edig(m.group(1)), edig(m.group(2)))); continue
        m = TITLE2.match(l.strip())
        if m and not (tl and tl[-1][2] == edig(m.group(1))): tl.append((i, None, edig(m.group(1))))          # the same sūkta line again (printed twice, Vol 28 Sūkta 48): once
    full = [x for x in tl if x[1] is not None]
    if heads and len(full) == len(heads): tl = full
    if not heads:
        en = root / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'
        eh = [(int(m.group(1)), int(m.group(2))) for l in en.read_text(encoding='utf8').split('\n') for m in [re.match(r'## Sūkta (\d+) \(Maṇḍala (\d+)\)', l)] if m]
        if len(eh) == len(full): tl = full; heads = eh
        elif len(eh) == len(tl): heads = eh
        else:
            nums = [x[2] for x in full]; ms = [x[1] for x in full]
            if full and len(full) == len(tl) and all(b == a + 1 or b == 1 for a, b in zip(nums, nums[1:])): tl = full; heads = list(zip(nums, ms))
            else: return f'Vol {vol}: NOT DONE — Kannada title lines {len(tl)} (full {len(full)}), English headings {len(eh)}: cannot number the sūktas safely'
    if len(heads) != len(tl): return f'Vol {vol}: NOT DONE — {len(heads)} headings vs {len(tl)} title lines'
    # 3 start of each sūkta's introduction
    sam = [i for i, l in enumerate(lines) if l.strip() == '*ಸಂಹಿತಾಪಾಠಃ*']
    bh = [i for i, l in enumerate(lines) if l.strip() == '*ಸಾಯಣಭಾಷ್ಯಂ*']
    VL = {'*ಸಂಹಿತಾಪಾಠಃ*', '*ಪದಪಾಠಃ*', '*ಪ್ರತಿಪದಾರ್ಥ*', '*ಭಾವಾರ್ಥ*', '*English Translation.*', '*ವಿಶೇಷವಿಷಯಗಳು*', '*ವ್ಯಾಕರಣಪ್ರಕ್ರಿಯಾ*'}
    sam_set = [i for i, l in enumerate(lines) if l.strip() in VL]
    # the Sāyaṇa labels of the verses come after their Saṃhitā label; the introduction's label has no Saṃhitā label above it in its sūkta:
    # so the boundary is the last verse label (or the last English text) before the title line that belongs to the previous sūkta
    verse_labs = [i for i in sam_set]
    ins = {}; not_moved = 0; moved = 0
    prev_end = -1
    for (ti, _m, _s), (s, m) in zip(tl, heads):
        # a sūkta's own introduction lies after the last Saṃhitā block of the previous sūkta
        lastsam = max([j for j in sam if j < ti] or [-1])
        before = [j for j in bh if lastsam < j < ti or (lastsam < 0 and j < ti)]
        j0 = max([j for j in bh if j < ti] or [-1])
        # the introduction's label is the last Sāyaṇa label above the title line; between it and the title line no verse label (Pada, Pratipada, Bhāvārtha)
        if j0 >= 0 and not any(lines[k].strip() in ('*ಪದಪಾಠಃ*', '*ಪ್ರತಿಪದಾರ್ಥ*', '*ಭಾವಾರ್ಥ*', '*ಸಂಹಿತಾಪಾಠಃ*') for k in range(j0, ti)): cand = [j0]
        else: cand = []
        # an introduction in several labelled parts: go up over earlier labels that have no verse label between them and this one
        while cand:
            prev = max([j for j in bh if j < cand[0]] or [-1])
            if prev > lastsam and not any(lines[k].strip() in ('*ಪದಪಾಠಃ*', '*ಪ್ರತಿಪದಾರ್ಥ*', '*ಭಾವಾರ್ಥ*', '*ಸಂಹಿತಾಪಾಠಃ*', '*English Translation.*') for k in range(prev, cand[0])): cand.insert(0, prev)
            else: break
        start = min(cand) if cand else ti
        if cand: moved += 1
        else: not_moved += 1
        j = start
        while j > 0 and (not lines[j - 1].strip() or BR.match(lines[j - 1].strip()) or ORD.match(lines[j - 1].strip()) or lines[j - 1].strip() in ('॥ ಓಂ ॥', '॥ ಶ್ರೀ ॥', '॥ ಶ್ರೀಃ ॥')) and j - 1 > lastsam:
            if lines[j - 1].strip(): start = j - 1
            j -= 1
        if cand and ti - start > 400: pass
        ins.setdefault(start, []).append((s, m))
    # 4 the end of the Preface: first printed 1
    first_sukta_line = min(ins) if ins else None
    body = next((i for i, l in enumerate(lines) if re.match(r'<!-- printed 1 -->\s*$', l)), None)
    if body is None and first_sukta_line is not None:          # older volumes: no mark for page 1; the translator's signature ends the Preface (the lines "ಅನುವಾದಕ / ಹೆಚ್. ಪಿ. ವೆಂಕಟರಾವ್, / ಆಸ್ಥಾನ ಮಹಾವಿದ್ವಾನ್")
        sg = [i for i, l in enumerate(lines[:first_sukta_line]) if re.search(r'ವೆಂಕಟರಾವ್|ವೆಂಕಟರಾವ', l) and i < 800]
        if sg:
            body = sg[-1]
            while body + 1 < len(lines) and lines[body + 1].strip() and body - sg[-1] < 3: body += 1
            body = ('after', body)
    mhead = None
    if body is not None and first_sukta_line is not None and (isinstance(body, tuple) or body < first_sukta_line) and not any(re.match(r'## ಮಂಡಲ', l) for l in lines[:first_sukta_line]):
        mhead = (body, heads[0][1])
    out = []; added = 0
    for i, l in enumerate(lines):
        pre = []
        for (s, m) in ins.get(i, []):
            if prev_m is not None and m != prev_m: pre += [f'## ಮಂಡಲ {kdig(m)}', '']
            pre += [f'## ಸೂಕ್ತ {kdig(s)} (ಮಂಡಲ {kdig(m)})', '']; added += 1
            prev_m = m
        if pre and out and out[-1].strip(): out.append('')
        out += pre
        out.append(l)
    return out, added, moved, not_moved, mhead, lines
prev_m = None
def main():
    global prev_m
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; write = '--write' in sys.argv
    for a in args:
        prev_m = None
        vol = int(a); r = process(vol, write)
        if isinstance(r, str): print(r); continue
        out, added, moved, not_moved, mhead, lines = r
        # Maṇḍala heading at the start of the body (after the mark `<!-- printed 1 -->` line and a running head right under it)
        if mhead:
            k = None
            if isinstance(mhead[0], tuple):
                k = mhead[0][1]; p = k + 1          # right after the signature of the Preface
                out_idx = None
            else:
                for i, l in enumerate(out):
                    if re.match(r'<!-- printed 1 -->\s*$', l): k = i; break
                p = k + 1 if k is not None else None
                while p is not None and p < len(out) and not out[p].strip(): p += 1
                if p is not None and p < len(out) and out[p].startswith('*[') and out[p].rstrip().endswith(']*'): p += 1
            if isinstance(mhead[0], tuple):
                # the index is in the file without the sūkta headings; find the same line in out (signature lines are unique before the first heading)
                sig = lines[mhead[0][1]]; k = next(i for i, l in enumerate(out) if l == sig and i >= mhead[0][1] - 5); p = k + 1
            if p is not None: out[p:p] = ['', f'## ಮಂಡಲ {kdig(mhead[1])}', '']
        print(f'Vol {vol}: {added} sūkta headings placed ({moved} before the Sāyaṇa introduction, {not_moved} before the title line); Maṇḍala heading at the start of the body: {"yes" if mhead else "no"}')
        if write:
            kf = root / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_Kannada_Text.md'
            kf.write_text('\n'.join(out), encoding='utf8')
            with (root / f'vol{vol}' / 'review' / 'repair_log.md').open('a', encoding='utf8') as g:
                g.write(f'- {datetime.date.today()}: tools/rv/kn_sukta_heads.py: {added} Sūkta headings placed before the Sāyaṇa introduction of their sūkta (A3/N9), Preface ended at printed p. 1 (Maṇḍala heading: {"added" if mhead else "none needed"}); only heading and blank lines changed.\n')
main()
