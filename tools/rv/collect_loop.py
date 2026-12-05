#!/usr/bin/env python3
"""Run `api_batch.py collect N` again and again, repairing by script the faults that stopped the Batch API volumes 22, 28 and 13, until a fault it does not know stops it.

  python3 -u tools/rv/collect_loop.py N BRANCH      (run in the background; one job on the repository, nothing else writing meanwhile)

Known faults, repaired and logged (each repair is a line of volN/review/repair_log.md that YOU add afterwards; the loop prints what it did):
  * VERIFY FAIL after a committed window with 'Saṃhitā sub-headings' too many: two Ṛk headings and an empty Saṃhitā heading in front of a verse -> removed from the English file (committed and pushed)
  * 'blocks under the label of another section' / '[[bN]] does not exist': a Pratipadārtha line quoted as a block in kn.md -> un-quoted; a leading Saṃhitā label before [[b1]] of a continuation block removed; a script-placed block note removed; then `done`
  * a window with no <en> answer (cut off): re-sent by api_window.py, then `done`
Anything else (a remark, Sanskrit typed in Latin letters, a wrong sūtra number, a missing label in the supplied text, unbalanced ⟪ ⟫ ...) stops the loop with 'MANUAL:' and the gate text: repair that window by hand (docs/prompts/CLEANUP_SETTLE_PROMPT.md section 3), run `batch.py done N WIN`, start the loop again (finished windows are skipped).
Status: written Nov 27 2026 from the helper scripts of Vols 22/28/13; the `rkheads`-type faults are not repaired here."""
import subprocess, re, sys, os, datetime
VOL, BR = sys.argv[1], sys.argv[2]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); os.chdir(ROOT)
SH = r'##### ॥ संहितापाठः ॥ \(Saṃhitā-pāṭha\)'
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True).stdout
def commit(msg): sh(f'git add -A; git commit -q -m "{msg}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"; git push -q origin {BR}')
def fixdup():
    p = f'vol{VOL}/Rigveda_Samhita_Vol{VOL}_English_Translation.md'
    s = open(p, encoding='utf8').read()
    pat = re.compile(r'(#### Ṛk (\d+)\n\n)#### Ṛk \d+\n\n' + SH + r'\n\n#### Ṛk \d+\n\n(' + SH + r'\n\n>)')
    n = len(pat.findall(s))
    if not n: return False
    s = pat.sub(lambda m: m.group(1) + m.group(3), s); open(p, 'w', encoding='utf8').write(s)
    open(f'vol{VOL}/review/repair_log.md', 'a', encoding='utf8').write(f'- {datetime.date.today()}: Vol {VOL}: {n} doubled Ṛk headings + empty Saṃhitā heading removed from the output file (collect_loop.py; VERIFY FAIL).\n')
    commit(f'Vol {VOL}: repair doubled Ṛk headings'); return True
def unquote_prat(w):
    p = w + '/kn.md'; L = open(p, encoding='utf8').read().split('\n'); n = 0; inprat = False
    for i, l in enumerate(L):
        s = l.strip()
        if re.match(r'^\*ಪ್ರತಿಪದಾರ್ಥ\*?$', s): inprat = True; continue
        if inprat and (s.startswith('*') or s.startswith('<!--') or s.startswith('#')): inprat = False
        if inprat and l.startswith('>'): L[i] = re.sub(r'^>\s?', '', l); n += 1
    open(p, 'w', encoding='utf8').write('\n'.join(L)); return n
for rnd in range(80):
    out = sh(f'python3 tools/rv/api_batch.py collect {VOL} 2>&1')
    m = re.search(r'STOP at (\S+?):', out); done = re.search(r'windows done: (\d+) of', out)
    print(rnd, done.group(0) if done else '?', m.group(1) if m else 'NO STOP', flush=True)
    if not m: break
    w = m.group(1)
    if 'VERIFY FAIL' in out and 'DONE through' in out:
        if fixdup(): continue
        print('MANUAL (verify fail):', out[-700:], flush=True); break
    if not os.path.exists(w + '/gate_failure.txt') or 'no <en>' in out:
        pg = re.findall(r'<!-- printed (\d+)', open(w + '/kn.md', encoding='utf8').read())
        print(sh(f'python3 tools/rv/api_window.py {VOL} {",".join(pg)} 2>&1 | tail -2'), flush=True)
        r = sh(f'python3 tools/rv/batch.py done {VOL} {w} --note "(batch API; answer re-sent directly)" 2>&1 | tail -3'); print(r, flush=True)
        if 'VERIFIED' in r: continue
        gf = r
    else: gf = open(w + '/gate_failure.txt', encoding='utf8').read()
    if 'another section' in gf or 'does not exist' in gf:
        print('unquoted', unquote_prat(w), 'Pratipadārtha lines', flush=True)
        p = w + '/en.md'; L = open(p, encoding='utf8').read().split('\n')
        kl = [x for x in open(w + '/kn.md', encoding='utf8').read().split('\n') if x.strip()]
        if len(L) > 2 and re.match(r'### Printed p\. \d+$', L[0]) and L[1].startswith('**') and L[1].endswith('**') and L[2] == '[[b1]]' and len(kl) > 2 and kl[2].startswith('>'): del L[1]
        for i, l in enumerate(L):
            if l.startswith('**NOTE**{the Sanskrit block that follows was placed'):
                k = i
                while k < len(L) and not re.fullmatch(r'\[\[b\d+\]\]', L[k].strip()): k += 1
                del L[i:k + 1]; break
        open(p, 'w', encoding='utf8').write('\n'.join(L))
        r = sh(f'python3 tools/rv/batch.py done {VOL} {w} --note "(batch API), repaired by collect_loop.py" 2>&1 | tail -3'); print(r, flush=True)
        if 'VERIFIED' in r: continue
    print('MANUAL:', w, gf[:600], flush=True); break
