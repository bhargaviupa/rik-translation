#!/usr/bin/env python3
"""Check built PDFs against the print rules that can be counted (REQUIREMENTS A4, B2.5, B4, D19).

  python3 publish/pdf_check.py N [N…]        every PDF named *_full*.pdf or *review_copy*.pdf in volN/review/
  python3 publish/pdf_check.py FILE.pdf

Per PDF: pages; FAIL lines (dotted circle; 'original p.' or a 'Page N …' heading left in the body; a body page without the footer 'Kannada edition p.' /
'REVIEW COPY') and COUNT lines (what a release may not contain and a review copy still shows: [?], [sic], 'as printed', 'as supplied',
NOTE, GLOSS, words of the translating session).  Exit 1 if any PDF has a FAIL.  Needs pdftotext (poppler).
Text copied out of a PDF garbles Devanagari conjuncts, so nothing here compares Sanskrit: that is done on the .md files."""
import re, subprocess, sys, pathlib, glob
ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNTS = [('[?]', r'\[\?\]'), ('[sic]', r'\[sic\b'), ('as printed', r'\bas printed\b'), ('as supplied', r'\bas supplied\b|supplied text'), ('NOTE', r'\bNOTE\b'),
          ('GLOSS', r'\bGLOSS\b'), ('session words', r'better scan|numeral pass|600 dpi|\b(this|next) (batch|session)\b|best-effort|lower-confidence|mine and tentative|PDF pages? \d')]
# A4 rules 34-36 (docs/design/RIK_DESIGN.md): the header of a Ṛk reads "Ṛk M.S.R" (the old "Rik 7", "Rik 7 continued", "Ṛk 4" never print); no working label stands on a line of its own
OLD_HEADER = re.compile(r'(?m)^[ \t]*(?:R[iṛ]k|Ṛk)[ \t]+\d+(?:[–-]\d+)?(?:[ \t]+\(?continued\)?)?[ \t]*$')
NEW_HEADER = re.compile(r'(?m)^[ \t]*Ṛk[ \t]+\d+\.\d+\.\d+(?:[–-]\d+)?[ \t]*$')
LABEL_LINE = re.compile(r'(?m)^[ \t]*(?:॥[ \t]*)?(?:Prati-?[ \t]?pad[āa]rtha[ḥh]?|Bh[āa]v[āa]rtha[ḥh]?|Vi[śs]e[ṣs]a-?vi[ṣs]ayaga[ḷl]u(?:[ \t]*\(Special Topics\))?|Anuv[āa]da(?:[ \t]*\([^)]*\))?|Translation:?|Gist|Gist of the b[hḥ][āa][ṣs]ya|Vy[āa]karaṇa-prakriy[āa]|Sa[ṃm]hit[āa]-?p[āa][ṭt]ha[ḥh]?|Pada-?p[āa][ṭt]ha[ḥh]?|S[āa]ya[ṇn]a-?bh[āa][ṣs]yam?|संहितापाठः|पदपाठः|सायणभाष्यम्|भावार्थ|प्रतिपदार्थ)[ \t]*(?:॥)?[ \t]*$')
def check(pdf):
    pages = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True).stdout.split('\f')
    pages = pages[:-1] if pages and not pages[-1].strip() else pages
    n = len(pages); text = '\n'.join(pages); fails = []
    circ = text.count('◌'); orig = len(re.findall(r'\boriginal pp?\. ?\d', text))
    foot = sum(1 for p in pages if 'Kannada edition p' in p); rev = sum(1 for p in pages if 'REVIEW COPY' in p)
    if circ: fails.append(f'dotted circle ◌: {circ}')
    # A4 rule 23: no empty page; rule 20: the links of the contents and the back-links exist in the file
    blanks = [i + 1 for i, pg in enumerate(pages) if not [l for l in pg.split('\n') if l.strip() and not re.match(r'^\s*(REVIEW COPY|build \d+|[ivxlc]+|\d+|Kannada edition p\..*|↑ Contents)\b.*$|^\s*REVIEW COPY.*|.*build \d+ · .*', l)]]
    if blanks: fails.append(f"empty pages: {len(blanks)}, e.g. {blanks[:5]}")
    try:
        import pypdf; rd = pypdf.PdfReader(str(pdf)); nl = sum(1 for pg in rd.pages for x in (pg.get('/Annots') or []) if x.get_object().get('/Subtype') == '/Link')
        if 'Contents' in text and nl < 10 and n > 100 and 'Kannada' not in str(pdf): fails.append(f'links in the PDF: {nl} (the contents entries and the back-links of rule 2 are missing)')
    except ImportError: pass
    heads = re.findall(r'(?m)(?:\A|^[ \t]*\n)[ \t]*((?:Printed )?[Pp]ages? [0-9ivxlc]+(?:[–-][0-9ivxlc]+)?[ \t]*(?:$|[—(].*$))', text)       # a page heading of the working file left in the body: on a line of its own, after a blank line (a line of a wrapped sentence that begins "page 231 — so printed" is no heading; Dec 2 2026, Vol 12)
    if heads: fails.append(f"page heading of the original in the body: {len(heads)}, e.g. {heads[0].strip()[:60]!r}")
    if orig: fails.append(f"'original p. N' in the body: {orig}")
    old_h = OLD_HEADER.findall(text); new_h = NEW_HEADER.findall(text); labels = LABEL_LINE.findall(text)
    if old_h: fails.append(f"old Ṛk headers ('Rik 7', 'Ṛk 4', 'continued'): {len(old_h)}, e.g. {old_h[0].strip()!r}")
    if labels: fails.append(f"working labels on a line of their own: {len(labels)}, e.g. {labels[0].strip()!r}")
    if re.search(r'(?i)SAMHIT[ĀA] P[ĀA][ṬT]HA', text) and not new_h: fails.append("Ṛk sections without a header 'Ṛk M.S.R'")
    # the anusvāra before a stop is the nasal of its class in every transliteration (rule 36; the PDF text has Latin only where IAST is)
    anus = len(re.findall('ṃ(?=[kgcjṭḍtdpb])', text))
    if anus: fails.append(f"IAST 'ṃ' before a stop (rule 36): {anus}")
    if foot < 0.9 * n: fails.append(f"footer 'Kannada edition p.' on {foot} of {n} pages")
    if rev < 0.9 * n: fails.append(f"'REVIEW COPY' on {rev} of {n} pages")
    print(f'{pdf.relative_to(ROOT) if pdf.is_relative_to(ROOT) else pdf}: {n} pages')
    for f in fails: print('  FAIL  ' + f)
    print(f'  Ṛk headers Ṛk M.S.R: {len(new_h)}')
    print('  COUNT ' + '; '.join(f'{k} {len(re.findall(rx, text))}' for k, rx in COUNTS) + '   (lines of the PDF text; 0 wanted for a release)')
    return not fails
def main():
    pdfs = []
    for a in sys.argv[1:]:
        if a.isdigit(): pdfs += sorted(pathlib.Path(x) for x in glob.glob(str(ROOT / f'vol{a}' / 'review' / '*.pdf')) if re.search(r'_full|review_copy', x))
        else: pdfs.append(pathlib.Path(a).resolve())
    if not pdfs: sys.exit(__doc__)
    ok = [check(p) for p in pdfs]
    sys.exit(0 if all(ok) else 1)
if __name__ == '__main__': main()
