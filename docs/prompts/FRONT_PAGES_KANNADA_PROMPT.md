# Prompt: Kannada front pages for the Kannada book of every volume (user, Dec 7 2026)

**Problem (user):** the first pages of the Kannada books carry English content (volume details, the king's name, the board, captions). In the Kannada book they must be in Kannada, in all volumes (1–30).

## What is there now (found Dec 7 2026)
- `publish/volbook.py` `build_kan` prints the builders' own front (`front(cfg, 'kan', …)`): English title page ("with the Bhāṣya of Sāyaṇācārya … VOLUME N", `cfg["range_line"]`, `cfg["adhyaya_line"]`, `cfg["imprint"]` are English text), English copyright, "Patron of the First Edition" / "Guru & President of the Board of Scholars" headings and captions in English, scan pages of the original where the volume has front-matter scans (`publish/assets/volN/frontmatter.json`, e.g. Vols 15, 18, 21).
- `publish/frontmatter/` (pages 01–06, `embed.py`, `order.json`) is written for the English book only: all strings are English; `embed.py` does not look at the language of the document. When `embed` is switched on it would put English pages into the Kannada book too.
- The per-volume fields `range_line`, `adhyaya_line`, `imprint` exist only in English in `volN/pubcfg.json` (Vols 2–10 have no pubcfg).

## What to do
1. **Language switch in the embedder:** `embed.py` reads `<html lang="kn">` (the builder sets it for the Kannada book) and takes the fragments from `publish/frontmatter/pages_kn/` (same file names, same ids, same `order.json` rows; a row without a Kannada fragment is skipped for the Kannada book and listed in the report, never filled with English). Tokens as now, plus `{{range_line_kn}}`, `{{adhyaya_line_kn}}`, `{{imprint_kn}}`.
2. **Kannada pages** (fragments in `pages_kn/`, same frames and layout as the English ones):
   - title (01) and imprint (02): "ಋಗ್ವೇದ ಸಂಹಿತಾ", volume number in Kannada numerals (೧–೩೦), range of the volume, Aṣṭaka/Adhyāya line, press line;
   - king (03) and guru (04): the Kannada captions are already inside the photos (`assets/king_vol1.jpg`, `guru_vol1.jpg`); the English caption lines under them are not printed in the Kannada book;
   - present day (05): the present king and the gurus by name, in Kannada;
   - board of scholars and thank-you (06): the board page in the Kannada book is the **original page itself** (user's scan `pic-team.pdf`, or the volume's own board scan where it exists) or its Kannada text from the supplied files; the thank-you page in Kannada;
   - our preface (07): in Kannada only if the editor supplies it; otherwise the row is skipped for the Kannada book.
3. **Per-volume Kannada fields, made by script, not typed:** `range_line_kn` and `adhyaya_line_kn` are generated from the structured data (Maṇḍala numbers, sūkta range, Aṣṭaka/Adhyāya numbers: from `volcfg.json`, the Kannada text's own headings and the contents) with Kannada numerals and the words used in the edition (ಮಂಡಲ, ಸೂಕ್ತ, ಅಷ್ಟಕ, ಅಧ್ಯಾಯ and the ordinals as the edition prints them: take them from the volume's printed contents/title lines in `volN/Rigveda_Samhita_VolN_Kannada_Text.md`). Where a volume's own printed title page text is in the supplied Kannada file, use it as it is. Write the result to `volN/pubcfg.json` (`range_line_kn`, `adhyaya_line_kn`, `imprint_kn`); a volume without pubcfg gets one only for these fields.
4. **Nothing is guessed:** names, titles and place/press lines in Kannada come from the supplied text or the user's scans. For a name that is not in any supplied text (the present king, the three Upādhyāya gurus, the translator's credit, the edition line), write the proposed Kannada form in `docs/scratch/KANNADA_FRONT_WORDING.tsv` (key, English, proposed Kannada, source or "proposal") and print it in the review copy marked as a proposal; the user confirms. Never type Devanagari/IAST (project rule).
5. **Checks:** a free check `publish/frontmatter/check_kn.py` that builds the Kannada front of every volume HTML-only and fails when a page of the Kannada book holds Latin-script words other than the permitted ones (numbers, ISBN, "Claude" must not appear at all); report per volume. Look at images of the first 10 pages of Vols 1, 11, 17, 23, 30 before reporting.
6. **Do not** rebuild whole PDFs for this (HTML-only builds and page images are enough); commit and push; update `publish/frontmatter/README.md`, `docs/REQUIREMENTS.md` (new A2 rule: the Kannada book has Kannada front pages) and `PUBLICATION_TODO.md`. Merge into `main` only when the user asks.

## Report
Per volume: which pages are Kannada, which skipped, which wording is still a proposal; the list of proposals for the user.
