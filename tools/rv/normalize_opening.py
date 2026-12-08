#!/usr/bin/env python3
"""The head of the text of a volume (user, Dec 5 2026): the common opening (Om, Śrī, the invocation verses, the series title) is printed by the print step
(REQUIREMENTS A4 rule 33), so the English file must not repeat it, and the volume's aṣṭaka/adhyāya headline is in English everywhere (no Sanskrit line).

  python3 tools/rv/normalize_opening.py [N …] [--write]        (default: all volumes; without --write only a preview is printed)

Region: from the first page marker (`### Printed p. 1` / `### Page 1`) up to the first `#####` heading (the Sāyaṇa-bhāṣya block) or the next page marker, 60 lines at most.
Lines taken out: the invocation verses (Devanagari and IAST, plain or in a quote), the Om/Śrī/Gaṇādhipati lines, "Invocation verses:", the English renderings of the three
verses, and any Sanskrit aṣṭaka/adhyāya line (the English line that follows says the same).  The title line is made one: "Ṛgveda Saṃhitā with Sāyaṇa's Bhāṣya, Part N."
Every removed line is written to volN/review/opening_removed.tsv and a line to volN/review/repair_log.md (--write).  Nothing else in the file changes."""
import re, sys, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parents[2]
VERSE = re.compile(r'स्पुटं द्वितीयमध्यायं|spuṭaṃ dvitīyamadhyāyaṃ|यं नत्वा|yaṃ natvā|निर्ममे तमहं|nirmame|तस्मात्सर्वप्रयत्नेन|tasmāt ?sarvaprayatnena|दशतय्यः|daśatayyaḥ|धीमता सायणार्येण|dhīmatā sāyaṇāryeṇa|प्राज्ञः श्रीसायणाचार्य|व्याख्याय निगमाभिज्ञः|प्रक्रिया प्रथमे|prakriyā prathame|अत ऊर्ध्वं|ata ūrdhvaṃ|यस्य निश्|सायणभाष्यसहिता|ऋग्वेद ?संहिता|भाग—|ಮೊದಲನೆಯ|sāyaṇabhāṣyasahitā|वागीशाद्याः|नागीशाद्याः|यस्य नि[ःश]्?श?्?वसितं|वेदः शिवः शिवो|vāgīśādyāḥ|yasya ni[ḥś]+vasitaṃ|vedaḥ śivaḥ śivo|nāgīśādyāḥ|वेदः शिवः', re.I)
OM = re.compile(r'^\*\*Title page\*\*\s*$|^(?:[>*\s]*)(?:\*\*)?(?:Title page)?(?:\*\*)?\s*(?:Om\.?\s*$|Śrī Gaṇādhipataye namaḥ|Śrī\s*9\.|\*?Translation[:*)(\s]*(?:the same verses|"Him whose|"May the gods)|Om\.?\s*(?:Śrī\.?|Obeisance|Homage|Salutation)|Śrī\.\s*(?:Salutation|Homage|Obeisance)|Invocation verses|Verses of invocation|श्रीः\s*\(|श्री\s+(?:महा)?गणाधिपतये|॥\s*श्री|॥\s*ॐ|ओं\s*\(|ॐ\b|\*\(An Oṃ|Four Sanskrit verses)', re.I)
RENDER = re.compile(r'^\s*\*?\(Reading of the third line|^\s*\*\(Title page of the|elephant-faced one|Vidyātīrtha-Maheśvara, whose breath|The Veda is Śiva and Śiva is the Veda|^\s*I bow to Gajānana|May the gods headed by Vāgīśa|Verses of invocation:', re.I)
SKT_HEAD = re.compile(r'^[>\s]*(?:\*\*)?\s*(?:॥\s*)?(?:अथ\s+[^\n]*?ष्टके|[^\n]*?ष्टके[^\n]*?ऽ?\s*ध्यायः|[^\n]*ष्टके\s*[^\n]*अध्यायं|अथाष्टमाष्टके)')
TITLE = [re.compile(r'^(?:\*\*)?(?:The )?Ṛgveda[- ]?[Ss]aṃhitā with (?:the )?(?:Bhāṣya of Sāyaṇa|Sāyaṇa.s (?:commentary|Bhāṣya))[^\n]*?(?:Part|Volume) (\d+)\.?(?:\*\*)?\s*$', re.I),
         re.compile(r'^With the Bhāṣya of Sāyaṇa\. Ṛgveda-Saṃhitā\. Part (\d+)\.?\s*$'), re.compile(r'^Sāyaṇa.s Bhāṣya together with the Ṛgveda Saṃhitā, Part (\d+)\.?\s*$')]
def region(L):
    s = next((i for i, l in enumerate(L) if re.match(r'### (?:Printed p\. 1|Page 1)\b', l)), None)
    if s is None:
        # page-structured file without a page-1 heading (Vol 3): the invocation block stands under the first sūkta heading, up to the Sāyaṇa-bhāṣya label
        k = next((i for i, l in enumerate(L) if re.match(r'## S[ūu]kta \d+', l)), None)
        if k is None: return None
        e = next((i for i in range(k + 1, min(k + 60, len(L))) if re.match(r'\*\*॥ S[āa]ya[ṇn]a-bh[āa][ṣs]yam', L[i])), None)
        if e is None or not any('Invocation' in L[i] for i in range(k, e)): return None
        return k, e
    e = s + 1
    while e < len(L) and e < s + 60 and not L[e].startswith('#####') and not re.match(r'### (?:Printed p\.|Page) ', L[e]): e += 1
    return s, e
def process(L):
    r = region(L)
    if not r: return L, []
    s, e = r; out = [L[s]]; rem = []
    skt_cleanup = False
    for l in L[s + 1:e]:
        t = l.strip()
        if t and ((L[s].startswith('## ') and t.startswith('>')) or re.match(r'^\*\(Printed pp?\. ', t) or re.match(r'^\*\*॥ Invocation and homage verses', t) or re.match(r'^\*\*Translation \(mine', t) or VERSE.search(l) or OM.search(l) or RENDER.search(l) or (SKT_HEAD.search(l) and len(t) < 200 and 'आरभ्यते' not in l)):
            rem.append(l); continue
        m = next((x.match(t) for x in TITLE if x.match(t)), None)
        if m: out.append(f"Ṛgveda Saṃhitā with Sāyaṇa's Bhāṣya, Part {m.group(1)}.\n" if l.endswith('\n') else f"Ṛgveda Saṃhitā with Sāyaṇa's Bhāṣya, Part {m.group(1)}."); 
        else: out.append(l)
    # the bold two-line title of some volumes: "**Ṛgveda Saṃhitā with the Bhāṣya of Sāyaṇa (…)**" + "**Part N**"
    res = []; i = 0
    while i < len(out):
        a = out[i].strip()
        if re.match(r'\*\*Ṛgveda Saṃhitā with the Bhāṣya of Sāyaṇa[^*]*\*\*$', a):
            j = i + 1
            while j < len(out) and not out[j].strip(): j += 1
            m = re.match(r'\*\*Part (\d+)\*\*$', out[j].strip()) if j < len(out) else None
            if m: res.append(f"Ṛgveda Saṃhitā with Sāyaṇa's Bhāṣya, Part {m.group(1)}.\n"); i = j + 1; continue
        res.append(out[i]); i += 1
    # three-line title "With Sāyaṇa's Bhāṣya / Ṛgveda Saṃhitā (…) / Part N" -> one line
    t = [i for i, x in enumerate(res)]
    for i in range(len(res) - 4):
        if res[i].strip() == "With Sāyaṇa's Bhāṣya":
            m = re.match(r'Part (\d+)$', res[i + 4].strip())
            if m and res[i + 2].strip().startswith('Ṛgveda Saṃhitā'):
                res[i:i + 5] = [f"Ṛgveda Saṃhitā with Sāyaṇa's Bhāṣya, Part {m.group(1)}.\n"]; break
    fin = []
    for l in res:                                   # no run of blank lines where lines were taken out (inside the region only)
        if not l.strip() and fin and not fin[-1].strip() and rem: continue
        fin.append(l)
    return L[:s] + fin + L[e:], rem
def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; write = '--write' in sys.argv
    vols = [int(a) for a in args] or range(1, 31)
    for v in vols:
        f = ROOT / f'vol{v}' / f'Rigveda_Samhita_Vol{v}_English_Translation.md'
        if not f.exists(): continue
        L = f.read_text(encoding='utf8').splitlines(keepends=True)
        new, rem = process(L)
        print(f'vol{v}: region {"none" if region(L) is None else region(L)}; lines removed {len(rem)}; title/other changes {"yes" if len(new) + len(rem) != len(L) or [x for x in new if x not in L] else "no"}')
        if '--show' in sys.argv:
            for l in rem: print('    - ' + l.rstrip()[:150])
        if write and (rem or new != L):
            f.write_text(''.join(new), encoding='utf8')
            rv = ROOT / f'vol{v}' / 'review'; rv.mkdir(exist_ok=True)
            with (rv / 'opening_removed.tsv').open('a', encoding='utf8') as o:
                for l in rem: o.write(l.rstrip('\n').replace('\t', ' ') + '\n')
            with (rv / 'repair_log.md').open('a', encoding='utf8') as o:
                o.write(f'\n- {datetime.date.today()} — tools/rv/normalize_opening.py: {len(rem)} lines of the head of the text taken out (invocation repeated by the print step\'s opening, Sanskrit aṣṭaka/adhyāya lines); list in review/opening_removed.tsv.\n')
if __name__ == '__main__': main()
