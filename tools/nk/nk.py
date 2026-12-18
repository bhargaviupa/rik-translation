#!/usr/bin/env python3
"""Nirukta (Vols 34, 35) translation loop, agent route.  One shared tool for both volumes.

  python3 tools/nk/nk.py plan N [--letters 9000]   build windows (whole paragraphs) from volN/work/scan_pages/*.md -> volN/nk/windows.json
  python3 tools/nk/nk.py next N                    prepare the next undone window: volN/nk/work/wNNNN/{kn.md,TASK.md}; prints its path
  python3 tools/nk/nk.py done N WIN [--note T]     gates on WIN/en.md; if all pass: append to the English file, convert ⟦ ⟧, commit, push
  python3 tools/nk/nk.py check N K                 gates only for window K (WIN/en.md), no append, no commit
  python3 tools/nk/nk.py audit N                   progress and invariants
Rules: the translator never types Devanagari/IAST; Sanskrit is copied from kn.md inside ⟦ ⟧ (script converts); numbers as printed."""
import os, re, sys, json, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = {31: ('Aitareya', 'Aitareya Brahmana, first part'), 33: ('Aitareya', 'Aitareya Brahmana and Aranyaka')}   # vol -> (file prefix, title); default Nirukta
def wname(n): return WORK.get(n, ('Nirukta', 'Nirukta'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'rv')); sys.path.insert(0, os.path.join(ROOT, 'publish', 'tools', 'translit'))
KN = 'ಀ-೿'
KDIG = str.maketrans('೦೧೨೩೪೫೬೭೮೯', '0123456789')
END = tuple('.।॥?:”’)]!;')

def paths(n):
    v = f'vol{n}'; d = os.path.join(ROOT, v)
    return dict(d=d, pages=os.path.join(d, 'work', 'scan_pages'), nk=os.path.join(d, 'nk'), win=os.path.join(d, 'nk', 'windows.json'),
                work=os.path.join(d, 'nk', 'work'), en=os.path.join(d, f'{wname(n)[0]}_Vol{n}_English_Translation.md'), review=os.path.join(d, 'review'))

def read_pages(n):
    P = paths(n); out = []
    for f in sorted(glob.glob(os.path.join(P['pages'], 'p*.md'))):
        pg = int(os.path.basename(f)[1:5]); L = open(f, encoding='utf-8').read().split('\n')
        head = L[0] if L and not L[0].startswith('<!--') else ''
        body = '\n'.join(L[1:] if L and (L[0].startswith('<!--') or head) else L)
        paras = [re.sub(r'\s*\n\s*', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip()]
        out.append((pg, head, paras))
    return out

def clean_marks(n, out):
    # the translator never sees '?' marks: [?] and ? inside Kannada text become '…' (a lost letter); logged per page
    P = paths(n); log = []; res = []
    for pg, head, paras in out:
        c = 0; new = []
        for p in paras:
            q, k = re.subn(r'\[\?\]|(?<=[' + KN + r'\d-])\?|\?(?=[' + KN + r'\d-])', '…', p); c += k; new.append(q)
        if c: log.append((pg, c))
        res.append((pg, head, new))
    os.makedirs(P['review'], exist_ok=True)
    open(os.path.join(P['review'], 'marks_replaced.tsv'), 'w').write('pdf_page\tmarks_replaced_by_ellipsis\n' + ''.join(f'{a}\t{b}\n' for a, b in log))
    return res

def plan(n, letters=9000, keep=0):
    P = paths(n); os.makedirs(P['nk'], exist_ok=True)
    paras = []   # [pdf_page, text]
    skipped = []
    for pg, head, ps in clean_marks(n, read_pages(n)):
        for i, p in enumerate(ps):
            kk = len(re.findall('[' + KN + ']', p)); ll = len(re.findall('[A-Za-z]', p))
            if n in WORK and ll > 3 * kk and ll > 20: skipped.append((pg, ll)); continue   # printed English of the book
            if i == 0 and paras and not paras[-1][1].rstrip().endswith(END) and not re.match(r'\s*(ಅಥ|ಇತಿ)\b', p):
                paras[-1][1] += ' ' + p; paras[-1][2] = pg     # sentence continues over the page break
            else: paras.append([pg, p, pg])
    wins = []; cur = []; size = 0; skip = 0
    if keep:      # windows already translated stay as they are (ids and cut); only their text is refreshed from the pages
        old = json.load(open(P['win'], encoding='utf-8'))['windows'][:keep]; skip = sum(len(w) for w in old)
        for w in old:
            wins.append([{'id': q['id'], 'p0': paras[int(q['id'][len(str(n))+1:]) - 1][0], 'p1': paras[int(q['id'][len(str(n))+1:]) - 1][2],
                          'kn': paras[int(q['id'][len(str(n))+1:]) - 1][1]} for q in w])
    for k, (pg0, text, pg1) in enumerate(paras, 1):
        if k <= skip: continue
        if cur and size + len(text) > letters:
            wins.append(cur); cur = []; size = 0
        cur.append({'id': f'P{n}{k:05d}', 'p0': pg0, 'p1': pg1, 'kn': text}); size += len(text)
    if cur: wins.append(cur)
    os.makedirs(P['review'], exist_ok=True)
    open(os.path.join(P['review'], 'english_paragraphs_not_translated.tsv'), 'w').write('pdf_page\tlatin_letters\n' + ''.join(f'{a}\t{b}\n' for a, b in skipped))
    print(len(skipped), 'printed-English paragraphs left out')
    json.dump({'vol': n, 'windows': wins}, open(P['win'], 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'vol{n}: {len(paras)} paragraphs, {len(wins)} windows (about {letters} letters)')

def state(n):
    P = paths(n); W = json.load(open(P['win'], encoding='utf-8'))['windows']
    done = 0
    if os.path.exists(P['en']):
        m = re.findall(r'<!-- done W(\d+)\b', open(P['en'], encoding='utf-8').read())
        done = len(m)
    return W, done

BRIEF = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BRIEF.md'), encoding='utf-8').read() if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'BRIEF.md')) else ''

def nxt(n):
    P = paths(n); W, done = state(n)
    if done >= len(W): print('ALL DONE'); return
    w = W[done]; wd = os.path.join(P['work'], f'w{done+1:04d}'); os.makedirs(wd, exist_ok=True)
    kn = '\n\n'.join(f"[{p['id']}] (PDF p. {p['p0']})\n{p['kn']}" for p in w)
    open(os.path.join(wd, 'kn.md'), 'w', encoding='utf-8').write(kn + '\n')
    tail = ''
    if os.path.exists(P['en']):
        tail = open(P['en'], encoding='utf-8').read().rstrip().split('\n')
        tail = '\n'.join([l for l in tail if l.strip() and not l.startswith('**Progress')][-12:])
    open(os.path.join(wd, 'TASK.md'), 'w', encoding='utf-8').write(
        f"# Window {done+1} of {len(W)} (vol {n}), {len(w)} paragraphs, PDF pages {w[0]['p0']}-{w[-1]['p1']}\n\n"
        f"Read tools/nk/BRIEF.md once. Source: `{wd}/kn.md`. Write `{wd}/en.md`, then run\n"
        f"`python3 tools/nk/nk.py done {n} {wd} --note \"what the window covers\"` until it prints VERIFIED.\n\n"
        f"## End of what is already translated (context only, do not repeat)\n{tail or '(start of the volume)'}\n\n## kn.md\n\n{kn}\n")
    print(wd)

def norm(s): return re.sub(r'[\s\-\u200c\u200d–—]+', '', s)

def diverge(seg, kn):
    a, b = norm(seg), norm(kn); lo, hi = 0, len(a)
    while lo < hi:
        m = (lo + hi + 1) // 2
        if a[:m] in b: lo = m
        else: hi = m - 1
    return f"the copy matches the Kannada up to '{a[max(0,lo-12):lo]}' and then goes wrong at '{a[lo:lo+8]}' (check this spot letter by letter in kn.md)"

def numbers(s): return set(re.findall(r'\d+', s.translate(KDIG)))

def gates(n, wd, k=None):
    W, done = state(n); w = W[done if k is None else k - 1]
    en = open(os.path.join(wd, 'en.md'), encoding='utf-8').read(); prob = []
    parts = re.split(r'^\[(P\d+)\]\s*$', en, flags=re.M)
    got = {parts[i]: parts[i+1].strip() for i in range(1, len(parts), 2)}
    order = [parts[i] for i in range(1, len(parts), 2)]
    want = [p['id'] for p in w]
    if order != want: prob.append(f'ids differ: missing {sorted(set(want)-set(order))[:5]}, extra {sorted(set(order)-set(want))[:5]}, or out of order/doubled')
    for p in w:
        t = got.get(p['id'], ''); i = p['id']
        if not t: prob.append(f'{i}: empty'); continue
        for seg in re.findall(r'⟦([^⟧]*)⟧', t):
            if seg.strip() and norm(seg) not in norm(p['kn']): prob.append(f'{i}: ⟦{seg[:30]}…⟧ not in kn.md; {diverge(seg, p["kn"])}'); break
        if t.count('⟦') != t.count('⟧'): prob.append(f'{i}: unbalanced ⟦ ⟧')
        outside = re.sub(r'⟦[^⟧]*⟧|\*\*NOTE\*\*\{[^}]*\}', '', t)
        if re.search(r'[ऀ-ॿ]', outside): prob.append(f'{i}: Devanagari typed')
        if re.search(r'[' + KN + ']', outside): prob.append(f'{i}: Kannada letters outside ⟦ ⟧')
        if re.search(r'[āīūṛṝḷṅñṭḍṇśṣḥṃțșţ]', outside.replace('**NOTE**','')): prob.append(f'{i}: IAST typed')
        mm = re.search(r'(?i)as supplied|as printed|\bsic\b|\[\?\]|translator\x27?s? note|note by the translator|in the print|garbled in the', outside)
        if mm: prob.append(f'{i}: remark "{mm.group()}" (rephrase; also the grammar term sic is caught)')
        bad = numbers(re.sub(r'⟦[^⟧]*⟧|\*\*NOTE\*\*\{[^}]*\}', '', t)) - numbers(p['kn'])
        if bad: prob.append(f'{i}: number(s) {sorted(bad)[:4]} not in the Kannada')
        eng = re.sub(r'⟦[^⟧]*⟧|\*\*NOTE\*\*', '', t)
        if len(re.findall('[' + KN + ']', p['kn'])) > 60 and len(re.findall(r'[A-Za-z]', eng)) < 25: prob.append(f'{i}: no English rendering (only Sanskrit copies); give the sense in English')
        if re.search(r'[।॥]|\|', p['kn']) and len(re.findall('[' + KN + ']', p['kn'])) > 40 and '⟦' not in t: prob.append(f'{i}: the Kannada has Sanskrit (danda) but the English has no ⟦ ⟧ copy of it')
        r = len(t) / max(1, len(re.findall('[' + KN + ']', p['kn'])))
        if len(p['kn']) > 150 and r < 0.25: prob.append(f'{i}: English very short for its Kannada ({len(t)} vs {len(p["kn"])})')
    return w, got, prob

def convert_seg(m):
    import convert, add_iast
    d = convert.kn2deva(m.group(1).strip()); return f'{d} (*{add_iast.deva_to_iast(d)}*)'

def done(n, wd, note=''):
    P = paths(n); w, got, prob = gates(n, wd)
    notes = []
    if prob:
        print('FAIL'); [print(' -', x) for x in prob[:30]]; sys.exit(1)
    k = state(n)[1] + 1
    out = [f"\n<!-- done W{k:04d} (PDF pp. {w[0]['p0']}-{w[-1]['p1']}) -->"]
    for p in w:
        t = got[p['id']]
        for q in re.findall(r'\*\*NOTE\*\*\{([^}]*)\}', t): notes.append((p['id'], q))
        t = re.sub(r'\*\*NOTE\*\*\{[^}]*\}', '**NOTE**', t)
        t = re.sub(r'⟦([^⟧]*)⟧', convert_seg, t)
        out.append(f"\n<!-- {p['id']} -->\n{t}\n")
    txt = open(P['en'], encoding='utf-8').read() if os.path.exists(P['en']) else f'# {wname(n)[1]}, Vol {n}: English translation\n'
    txt = re.sub(r'\n\*\*Progress note:\*\*.*\n?$', '\n', txt).rstrip('\n') + '\n' + ''.join(out)
    txt += f"\n**Progress note:** Done through PDF page {w[-1]['p1']}\n"
    open(P['en'], 'w', encoding='utf-8').write(txt)
    if notes:
        os.makedirs(P['review'], exist_ok=True)
        with open(os.path.join(P['review'], 'notes.tsv'), 'a', encoding='utf-8') as f:
            for i, q in notes: f.write(f'{i}\t{q}\n')
    subprocess.run(['git', 'add', '-f', P['en'], P['review'], wd], cwd=ROOT)
    subprocess.run(['git', 'commit', '-qm', f"{wname(n)[0]} Vol {n}: window {k} (PDF pp. {w[0]['p0']}-{w[-1]['p1']}) {note}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01CtcBQRDtsF3NoPxUgWfH8U"], cwd=ROOT)
    r = subprocess.run(['git', 'push', '-q', 'origin', 'HEAD'], cwd=ROOT, capture_output=True, text=True)
    print('VERIFIED' if r.returncode == 0 else 'PUSH FAILED ' + r.stderr[-200:], f'window {k}')

def render(n, k, wd):
    W = json.load(open(paths(n)['win'], encoding='utf-8'))['windows']; w = W[k-1]
    en = open(os.path.join(wd, 'en.md'), encoding='utf-8').read()
    parts = re.split(r'^\[(P\d+)\]\s*$', en, flags=re.M); got = {parts[i]: parts[i+1].strip() for i in range(1, len(parts), 2)}
    out = [f"\n<!-- done W{k:04d} (PDF pp. {w[0]['p0']}-{w[-1]['p1']}) -->"]
    for p in w:
        t = re.sub(r'\*\*NOTE\*\*\{[^}]*\}', '**NOTE**', got[p['id']]); t = re.sub(r'⟦([^⟧]*)⟧', convert_seg, t)
        out.append(f"\n<!-- {p['id']} -->\n{t}\n")
    return ''.join(out), w[-1]['p1']

def rebuild(n):
    """Regenerate the English file from the en.md of every finished window (the en.md files are the source; repairs are made there)."""
    P = paths(n); d = state(n)[1]; txt = f'# {wname(n)[1]}, Vol {n}: English translation\n'; last = 0
    for k in range(1, d + 1):
        o, last = render(n, k, os.path.join(P['work'], f'w{k:04d}')); txt += o
    open(P['en'], 'w', encoding='utf-8').write(txt + f'\n**Progress note:** Done through PDF page {last}\n'); print('rebuilt', d, 'windows')

def recheck(n):
    P = paths(n); bad = 0
    for k in range(1, state(n)[1] + 1):
        w, got, prob = gates(n, os.path.join(P['work'], f'w{k:04d}'), k)
        if prob: bad += 1; print(f'w{k:04d}:', *prob[:8], sep='\n  ')
    print('recheck: windows with problems', bad)

def check(n, wd, k):
    """Gates only (no append, no commit): for a translator who works ahead of `done` (Vol 31: windows translated in parallel, appended in order afterwards)."""
    w, got, prob = gates(n, wd, k)
    if prob: print('FAIL'); [print(' -', x) for x in prob[:30]]; sys.exit(1)
    print('PASS')

def audit(n):
    P = paths(n); W, d = state(n); print(f'vol{n}: {d}/{len(W)} windows done')
    if os.path.exists(P['en']):
        t = open(P['en'], encoding='utf-8').read()
        print('progress note lines:', t.count('**Progress note:**'), '(must be 1)')

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    c, n = a[0], int(a[1])
    if c == 'plan': plan(n, int(a[a.index('--letters')+1]) if '--letters' in a else 9000, int(a[a.index('--keep')+1]) if '--keep' in a else 0)
    elif c == 'next': nxt(n)
    elif c == 'done': done(n, a[2], a[a.index('--note')+1] if '--note' in a else '')
    elif c == 'audit': audit(n)
    elif c == 'check': check(n, a[3] if len(a) > 3 else os.path.join(paths(n)['work'], f'w{int(a[2]):04d}'), int(a[2]))
    elif c == 'rebuild': rebuild(n)
    elif c == 'recheck': recheck(n)
    else: sys.exit(__doc__)
