#!/usr/bin/env python3
"""Translate ONE page of a volume's Pīṭhike that the supplied text lacks and that was read from the user's scan (two agreeing readings).

  python3 tools/rv/en_page.py VOL ROMAN KN_FILE          # translate (one direct API request); nothing in the volume files changes
  python3 tools/rv/en_page.py VOL ROMAN KN_FILE --install --after 'KANNADA LINE START' --before-en 'ENGLISH TEXT START'

KN_FILE: the agreed Kannada transcription (one printed line per line, blank line between paragraphs; a table row as 'N. | name | .... | count').
Writes volN/review/page_ROMAN/{kn.md,en.md,en_final.md}.  --install puts `<!-- roman ROMAN -->` + the Kannada into the Kannada file after the line that
starts with --after, and `### Printed p. ROMAN` + the English into the English file before the paragraph that starts with --before-en;
the repair is logged in volN/review/repair_log.md.  Sanskrit is copied by the model inside ⟦ ⟧ and made Devanagari + IAST by script (as api_front.py).
Key: RIK_API_KEY."""
import os, re, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rvlib, batch, convert, api_batch, check_inline
ROOT = rvlib.ROOT
TASK = """This is ONE printed page (roman page number {roman}) of the volume's own preface (ಪೀಠಿಕೆ) by the translator-editor, read from a scan because the supplied text lacks it. Translate ALL of it into English, line by line, completely. Format of <en>: the first line is `### Printed p. {roman}`; then plain paragraphs (a table as a markdown table with the numbers copied exactly as printed, Kannada numerals converted to ordinary digits); join lines that are one sentence; the page may begin or end in the middle of a sentence: translate what is there, do not complete it. Sanskrit words and quotations are copied from kn.md inside ⟦ ⟧ as the brief says; references in Latin letters and digits. No remarks of yours, no Kannada script in the English, **NOTE**{{…}} only where a decision is needed.

kn.md of the page:

"""
a = sys.argv[1:]
if len(a) < 3: sys.exit(__doc__)
vol, roman, knf = int(a[0]), a[1], a[2]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
w = os.path.join(ROOT, f'vol{vol}', 'review', f'page_{roman}'); os.makedirs(w, exist_ok=True)
EN = os.path.join(ROOT, f'vol{vol}', f'Rigveda_Samhita_Vol{vol}_English_Translation.md'); KN = os.path.join(ROOT, f'vol{vol}', f'Rigveda_Samhita_Vol{vol}_Kannada_Text.md')
if '--install' not in a:
    kn = open(knf, encoding='utf8').read().strip() + '\n'; open(os.path.join(w, 'kn.md'), 'w', encoding='utf8').write(kn)
    cl = api_batch.client(); model = 'claude-sonnet-5-5'
    p = dict(model=model, max_tokens=16000, system=api_batch.system_blocks(), output_config={'effort': 'medium'}, messages=[{'role': 'user', 'content': TASK.format(roman=roman) + kn}])
    with cl.messages.stream(**p) as s: msg = s.get_final_message()
    u = msg.usage; pi, po = api_batch.PRICES.get(model, (0, 0)); usd = (u.input_tokens * pi + u.output_tokens * po) / 1e6
    text = ''.join(b.text for b in msg.content if b.type == 'text'); open(os.path.join(w, 'answer.txt'), 'w', encoding='utf8').write(text)
    m = re.search(r'<en>\s*\n?(.*?)\n?\s*</en>', text, re.S)
    if msg.stop_reason != 'end_turn' or not m: sys.exit(f'no usable answer ({msg.stop_reason}); cost ${usd:.3f}')
    en, fixed = api_batch.autofix_inline(w, m.group(1).strip() + '\n', kn); open(os.path.join(w, 'en.md'), 'w', encoding='utf8').write(en)
    en2, notes = batch.split_notes(en); json.dump(notes, open(os.path.join(w, 'notes.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    t, prob = convert.expand(en2, kn); fp = os.path.join(w, 'en_final.md'); open(fp, 'w', encoding='utf8').write(t)
    subprocess.run(['python3', 'publish/tools/translit/add_iast.py', fp, '--inline-only'], cwd=ROOT, check=True); t = open(fp, encoding='utf8').read()
    bad = check_inline.mismatches(w); kk = re.findall('[ಀ-೿]+', t)
    prob += [f'inline segment not in kn.md: {x[:50]}' for x in bad] + ([f'{len(kk)} Kannada-script words left, e.g. {kk[0]}'] if kk else [])
    open(os.path.join(ROOT, f'vol{vol}', 'review', 'preface_cost.md'), 'a', encoding='utf8').write(f"| p. {roman} (from scan) | {model} direct | in {u.input_tokens}, out {u.output_tokens} | ${usd:.3f} |\n")
    print(f'vol{vol} p. {roman}: kn {len(kn)} chars, en {len(en)} chars, {len(notes)} NOTE, cost ${usd:.3f}'); print('PROBLEMS:\n - ' + '\n - '.join(prob) if prob else 'checks: PASS')
else:
    after, before_en = opt('--after'), opt('--before-en')
    k = open(KN, encoding='utf8').read().split('\n'); e = open(EN, encoding='utf8').read()
    kn = open(os.path.join(w, 'kn.md'), encoding='utf8').read().strip(); en = open(os.path.join(w, 'en_final.md'), encoding='utf8').read().strip()
    if f'<!-- roman {roman} -->' in '\n'.join(k) or f'### Printed p. {roman}\n' in e: sys.exit('this page mark is already in a file')
    hits = [i for i, l in enumerate(k) if l.startswith(after)]
    if len(hits) != 1: sys.exit(f'--after matches {len(hits)} Kannada lines')
    if e.count(before_en) != 1: sys.exit(f'--before-en matches {e.count(before_en)} times in the English file')
    k[hits[0] + 1:hits[0] + 1] = ['', f'<!-- roman {roman} -->', ''] + kn.split('\n') + ['']
    p = e.index(before_en); e = e[:p] + en + '\n\n' + e[p:]
    open(KN, 'w', encoding='utf8').write('\n'.join(k)); open(EN, 'w', encoding='utf8').write(e)
    open(os.path.join(ROOT, f'vol{vol}', 'review', 'repair_log.md'), 'a', encoding='utf8').write(f"- 2026-11-28 front matter: page {roman} of the Pīṭhike, missing from the supplied text, added from the user's scan (publish/assets/vol{vol}/preface_scans/; two independent readings that agree; tools/rv/en_page.py): Kannada after the line starting '{after[:30]}', English before '{before_en[:30]}'.\n")
    print('installed')
