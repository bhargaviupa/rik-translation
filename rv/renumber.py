"""`rv renumber VOL [--write]`: carry a volume's decisions over when the numbers of its NOTE marks have changed (docs/DATASET_STATUS.md, Vol 17).

The editor's decisions (volN/data/decisions.tsv) and the text repairs that depend on them (volN/data/import_fixes.json, replace_en) name a NOTE
mark by its number.  The numbers are the order of the marks in the English file, so they change whenever a session closes a mark.  The OLD numbering is
the one in the committed units (volN/data/units.jsonl: unit 'notes' = [number, question]); the NEW one is volN/review/notes.tsv (row number = mark
number).  The two lists are aligned by the text of the question, in order (difflib); a number that has a partner is renumbered, one that has none
(its mark is closed or gone) is dropped, and every dropped row is listed so that it can be logged.  Nothing is written without --write; the units
are not rebuilt here (run `rv structure` and `rv import` afterwards)."""
import re, os, csv, json, difflib
from .common import *

def run(vol, write=False):
    P = vol_paths(vol); old = {}
    for l in open(os.path.join(P['data'], 'units.jsonl'), encoding='utf8'):
        for it in json.loads(l).get('notes') or []: old[it[0]] = it[1]
    new = {i: r[2] for i, r in enumerate(list(csv.reader(open(P['notes'], encoding='utf8'), delimiter='\t'))[1:], 1)}
    ok, nk = sorted(old), sorted(new)
    sm = difflib.SequenceMatcher(None, [old[k] for k in ok], [new[k] for k in nk], autojunk=False); amap = {}
    for b in sm.get_matching_blocks():
        for k in range(b.size): amap[ok[b.a + k]] = nk[b.b + k]
    print(f'vol{vol}: old marks {len(old)}, new marks {len(new)}, aligned by the question {len(amap)}')
    dp = os.path.join(P['data'], 'decisions.tsv'); rows = list(csv.reader(open(dp, encoding='utf8'), delimiter='\t')); head, body = rows[0], rows[1:]
    keep, drop, bad = [], [], []
    for r in body:
        n = int(r[0])
        if n in amap:
            if r[2].strip() != new[amap[n]].strip(): bad.append((n, amap[n]))
            keep.append([str(amap[n])] + r[1:])
        else: drop.append(r)
    print(f'decisions.tsv: {len(body)} rows; renumbered {len(keep)}; dropped (no mark any more) {len(drop)}; question differs after renumbering {len(bad)}')
    for r in drop: print('  dropped:', r[0], '|', r[5] if len(r) > 5 else '', '|', r[2][:70], '|', r[3][:30])
    fp = os.path.join(P['data'], 'import_fixes.json'); fx = json.load(open(fp, encoding='utf8')); out, fdrop = [], []
    for rp in fx.get('replace_en', []):
        ns = rp.get('notes') or [int(x) for x in re.findall(r'⟨NOTE:(\d+)⟩', rp['old'] + rp['new'])]
        if any(n not in amap for n in ns): fdrop.append(rp); continue
        sub = lambda t: re.sub(r'⟨NOTE:(\d+)⟩', lambda m: f'⟨NOTE:{amap[int(m.group(1))]}⟩', t)
        out.append(dict(rp, old=sub(rp['old']), new=sub(rp['new']), notes=[amap[n] for n in ns]))
    print(f'import_fixes.json replace_en: {len(fx.get("replace_en", []))} entries; renumbered {len(out)}; dropped {len(fdrop)}')
    for rp in fdrop: print('  dropped:', rp['unit'], rp.get('notes'))
    if write:
        with open(dp, 'w', encoding='utf8', newline='') as f: csv.writer(f, delimiter='\t', lineterminator='\n').writerows([head] + keep)
        fx['replace_en'] = out; json.dump(fx, open(fp, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print('written', dp, fp)
    return amap, drop, fdrop
