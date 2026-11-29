# Volume 11 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol11/` (STATUS.md, CONTINUE_PROMPT_API.md, CONTINUE_PROMPT_HTML.md, parts/batch_costs.md, parts/bhashya_costs.md, review/repair_log.md, review/qa_sample.md, review/import_report.md and the other review files), `docs/SESSION_REPORT_Vol11_verification.md`, `docs/LESSONS.md` (lessons 63–66), `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol11/`, `archive/vol11/` and the old root files `Rigveda_Samhita_Vol11_*` (443 commits, listed with `git log --reverse`; by day: Oct 17: 6, Oct 21: 64, Oct 22: 25, Oct 23: 63, Oct 24: 76, Nov 12: 137, Nov 18: 32, others few). Vol 11 has **two** translations, kept side by side; this report treats both. "Checked now" = a command run for this report.*

## 0. What Volume 11 is

Maṇḍala 1, **Sūktas 137–157** (21 sūktas, 143 Ṛks; the Second Adhyāya of the Second Aṣṭaka), printed pp. 1–696 (Pīṭhike i–vi before them). Files in `vol11/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol11_English_Translation.md` | **the current English** (Nov 12 2026, from the supplied text; 2.74 MB; checked now: 471 `**NOTE**` marks, 0 `[?]`) |
| `Rigveda_Samhita_Vol11_Kannada_Text.md` | the Kannada book made by script from the supplied text |
| `Rigveda_Samhita_Vol11_scan_English_Translation.md`, `…_scan_Kannada_Text.md` | **the old scan-based files** (Oct 17–24 2026), renamed `_scan_` on Nov 12 and kept for comparison. (There is no `vol11/legacy/` folder, unlike Vol 13.) |
| `Rigveda_Samhita_Vol11_Sayana_Bhashya.md`, `bhashya_en/` | the Sāyaṇa-bhāṣya book and the per-sūkta English of the bhāṣya (Nov 18–24) |
| `html/` | the user's machine-read text `rig_11.md` (merged from `rig_11_1.md`, `rig_11_2.md`) and 33 extracted pictures |
| `data/units.jsonl` | the unit data of the structure import (1,307 units) |
| `parts/`, `review/`, `contents_src/`, `own_preface.json`, `pubcfg.json`, `volcfg.json` | cost files, logs and checks, contents scan and transcription, print configuration |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from scans | Oct 17, 21–23 | Sūktas 137–157 in about 160 commits of 3–6 printed pages, English + Kannada text together |
| 2. Better-scan verification, numeral review, accents | Oct 24 | PDF 25–140 re-read; the user's numeral review applied; accents on Sūktas 137–139; first PDFs |
| 3. Housekeeping | Nov 3–9 | files moved, accents by script on all Saṃhitā blocks, scans removed and purged, a Kannada-first bhāṣya pilot |
| 4. Decision and set-up of the re-translation | Nov 12 (03:40–05:17) | user decided: re-translate from the supplied text, Batch API route |
| 5. Re-translation, 3 stages | Nov 12 (05:26–15:34) | 110 windows, $10.36, 696 pages |
| 6. Finishing job | Nov 12 (15:48–16:17) | checks, second QA sample, first review PDFs |
| 7. Sāyaṇa-bhāṣya English | Nov 18–24 | English of the bhāṣya for 21 sūktas; a bhāṣya book; Wikisource three-way comparison |
| 8. Reference names, contents, Kannada book | Nov 18–28 | names unified; contents from the user's scan; English contents and Preface in the md |

## 2. Chronology

### 2.1 Oct 17–23 — the first translation (from scans)

- **Source:** the Vol 11 scan PDF, read as page images (scan-period method of `docs/LEGACY_SCAN_WORKFLOW.md`; "Vol 11 onwards: build the Kannada file alongside the English, sūkta by sūkta, from the same single viewing of each page"). Sanskrit layers were converted from the Devanagari by script (set-up commit `354d88dee`, Oct 17 08:33: "English and Kannada files, Devanagari-to-Kannada converter").
- **Record:** Oct 17 (08:33–11:12): Sūkta 137 complete (pp. 1–14), Pīṭhike i–vi. **Oct 21** (00:11–12:03, 64 commits): Sūktas 138–142 (138 complete at 00:25; 139 at 08:53; 140 completed at 10:44 on p. 156; 141 completed on p. 220 at 11:25; 142 complete at 12:03). **Oct 22** (05:12–16:10, 25 commits): 143 to 149. **Oct 23** (00:03–12:02, 63 commits): 150 to 157; "Sūkta 157 complete; volume 11 fully translated (pp. 692–696)" at 12:02 (`dd5405679`). Commits cover 3–6 printed pages each (English + Kannada text).
- **Not recorded:** which sessions or agents translated, and any token cost. The state of the volume's `[?]`: STATUS of Nov 12 says "2,602 `[?]` marks on 718 printed pages"; the comparison script (`legacy_refs.py`) quotes "5,666 `[?]` marks" for the old text; the two figures come from different counts and are not reconciled in the records.

### 2.2 Oct 24 — verification against the better scan, numeral review, first PDFs

- **Verification session** (`docs/SESSION_REPORT_Vol11_verification.md`, tools `publish/tools/verify11/`: `strips.py`, `ctx.py`, `tiles.py`, `fx.py`, `vcrop.py`, `merge_scans.sh`): the user's 600-dpi scan (printed = PDF − 18, PDF pp. 1–140) was checked page by page, English and Kannada, each page one commit (about 76 commits; e.g. "corrections on printed p. 78 (PDF 96)", "re-transcribe Ṛk 9 bhāṣya … from the better scan"). Coverage: PDF 25–140 (printed to p. 122, Sūkta 140 Ṛks 5–6), Sanskrit bhāṣya/Saṃhitā/Pada and quotations re-transcribed where wrong or incomplete, Varga numbers filled from the running heads, paragraphs cut at page breaks mended. Instruction followed: numerals left as `[?]` for a separate pass. Caveats of the session report: numbers read without zoom listed as provisional; a few edits that found no match; PDF 141–714 needed further scans from the user.
- **Numeral review:** the user's numeral review applied to PDF 91–140, 25–90 and 1–24 (07:54–08:59; "two changes; the rest confirm the files").
- **Accents:** a trial on Sūkta 137–139 Saṃhitā lines (Oct 24 02:55–03:38); later Nov 4 (`accent_volume.py`) put accents on all Saṃhitā blocks of Vols 8–11 from the accented Maṇḍala 1 reference.
- **15:25–15:49:** English DOCX/PDF and Kannada DOCX and PDF rebuilt (fonts Noto Serif Devanagari/Kannada, Annapurna SIL, Lohit Devanagari for the svarita stroke).
- The scan was only improved for PDF 1–140; the other 580 or so pages stayed as first read.

### 2.3 Nov 3–9 — housekeeping

Nov 3: volume files moved into `vol11/`. Nov 8: scan PDFs removed from the tree (8cf66cfb9) and purged from all history (6b7dbd8d2). Nov 9: a Kannada-first bhāṣya pilot (3 pages, comparison and README) added from the branch `claude/kn-bhashya-pilot` (`vol11/review/pilot_kannada_first/`).

### 2.4 Nov 12 — decision and re-translation by the Batch API

- **Decision (user, Nov 12):** the old translation has too many doubt marks; **re-translate from the user's machine-read text** (REQUIREMENTS M8, PUBLICATION_TODO: "Vol 11 done, Vol 13 waiting for its text"). The user uploaded `rig_11_1.md` (source pages 350, printed pp. 2–332) and `rig_11_2.md` (364 pages, pp. 333–696); merged by script into `html/rig_11.md` (658 pages found, printed 2–696; 37 page numbers without a head of their own; heads repaired by the neighbour rule: 93→92, 153→155, 263→268, 533→535, 638→658, 693→695; p. 211/212 undecided).
- **Set-up (03:40–05:17):** page 1 marker, 33 pictures extracted (`extract_figures.py`), old files renamed `_scan_`, `volcfg.json` (Vol 17 conventions: NOTE style, bhāṣya block Devanagari only + Gist, grammar rendered into Sanskrit, window = 6 pages, Sonnet 5.5, effort medium), lessons 63–65 written, the session prompt `CONTINUE_PROMPT_API.md` / `CONTINUE_PROMPT_HTML.md` (stage 1 = 41 windows); the Preface translated by `api_front` (hand repairs logged).
- **Stage 1 (05:26–05:41):** printed pp. 1–267, 41 windows in one batch, no retries; **$4.31** (estimate $3.7–7.4). 10 of 41 windows stopped `collect` and were repaired by hand: missing page heading and an Arabic letter in "Paruchchhepa" (w0014), Pāṇini sūtra numbers changed from memory (w0020, w0052, w0202), two `<en>` blocks (w0033), heading inside a grammar entry (w0064), "[as printed]" (w0229). Shared tools changed the same morning (stray-script gate, last `<en>` block, `join_split_entries`, a BRIEF line on sūtra numbers).
- **QA sample after stage 1 (05:41):** 24 pages by three fresh Opus agents, read-only: 8 ERROR and about 20 MINOR, 4 pages clean; six of the ERRORs were one pattern (a page heading a few lines off the true break; text present once); the content errors were repaired ("straight like fingers" for *curved*, p. 132; a wrongly named triplet, p. 64; a Kannada phrase in Devanagari, p. 156). The doubled sample the checklist asks for was not run.
- **Stage 2 (10:29–10:34):** pp. 268–519, 40 windows, **$3.67**, 7 stops (w0281, w0356, w0405: sūtra numbers whose hyphen the print lost; w0324 stray heading; w0424 "[as printed]"; w0493 heading and label repeated for a verse over a page break; Sūkta 147 stray heading).
- **Stage 3 (15:30–15:34):** pp. 520–696, 29 windows, **$2.37**, 5 stops (w0581, w0587, w0648, w0661 Telugu letter in the supplied text, w0692 answer without `<en>` tags). **Whole volume: 110 windows, $10.36** (checked now: `parts/batch_costs.md` sums to $10.356 over 110 rows; about $0.015 a page; the Preface cost was not logged). 22 of 110 windows stopped once; no retries. `audit 11` passed at "done through printed p. 696".
- **End-of-volume scripts:** Kannada headings (`kn_headings`), Dravidian vowel signs in Devanagari (146 lines, `dravidian_signs.tsv`), doubled daṇḍa (8 lines), and a comparison with the old translation (`tools/rv/legacy_refs.py` → `legacy_compare.tsv`: 550 of 696 pages differ in references; 1,024 reference numerals only in the old text, 1,828 only in the new; nothing changed from it).
- **Finishing job (15:48–16:17):** 22 leftover ⟦ ⟧ wrappers removed (pp. 299–304); accent report (119 lines: 88 no match in the reference, 22 OK_VERSE, 7 DIFF, 2 OK_PART; nothing accented by hand); remarks turned into NOTE marks; second QA sample of 24 pages (pp. 268–696; no wrong verse beyond 5 remarks, repaired); review PDFs built with `publish/volbook.py 11` (English 962 pp., Kannada 766 pp.). STATUS warned that the credits page of the PDFs said things (scanned cover, translated board and contents) that did not yet exist for Vol 11, and that the year 1950 was taken from the preface's date.

### 2.5 Nov 17–24 — structure import, Sāyaṇa-bhāṣya English

- **Nov 17:** the structure and import steps of the new tool run as a check (`data/units.jsonl`, `review/import_report.md`: 1,309 pieces, 1,307 units; 4 paragraphs not placed, 4 placed twice; 38 parts the Kannada file has no label for).
- **Nov 18:** reference names made uniform (`refs_apply.py`: en Devanagari 55, Latin 51, twins 2, Kannada 89, places 1). **Bhāṣya English** (PUBLICATION_TODO T14): written by "Fable agents" for all 21 sūktas, sūkta by sūkta or in 5-sūkta runs, each with a reference-text check; token counts of `parts/bhashya_costs.md`: 85,612 (1.137), 91,228 (1.138), 188,649 (1.139), 195,359 (1.145–149), 202,932 (1.150–154), 151,232 (1.155–157); 1.140–1.144 not reported (agent hit the 5-hour limit); sum of the reported figures 915,012. Found: the supplied text lacks Sāyaṇa's introduction to at least nine sūktas. The run was stopped at the user's request on Nov 19 (3 am IST); a reading copy PDF of the bhāṣya (166 pp.) was built Nov 19.
- **Nov 21–24:** Wikisource Sāyaṇa fetcher and three-way comparison (supplied / Wikisource / vishvasa; `review/wikisource_compare.tsv`, `ws_structure.tsv`, `ws_notes.tsv`); a "Sāyaṇa book" experiment: all 21 sūktas, 410 units with Devanagari, IAST and English, units cut at sentence ends; the user's decisions (Nov 22): a final consonant without virāma is not an error; Wikisource is the correct base, spelling variants are not errors (75 "is it a typo" NOTEs removed, 15 kept); document rebuilt Nov 24 from the index-based `wsbook.py` (file `Rigveda_Samhita_Vol11_Sayana_Bhashya.md`, 1.08 MB).

### 2.6 Nov 26–28 — references, preface, contents

Nov 26: further reference names unified in all volumes (units rebuilt for Vols 11, 19, 20, 21). Nov 28: own-preface skeleton (`own_preface.json`); Kannada review PDF with the contents pages from the user's scan (`contents_src/contents_scan.pdf`, `contents_kn.md`, `contents_en.tsv`; PDF 705 pp. now vs 689 in BUILD_STATUS of 01:59); English contents written into the md and placed right after the Preface.

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Scan-period reading | `archive/vol11/tools/`, `publish/tools/verify11/` (`strips.py`, `ctx.py`, `tiles.py`, `fx.py`, `vcrop.py`), `accent_volume.py` |
| Supplied text | `html_pages.py` (splitter and neighbour rule), `extract_figures.py`, `html_to_kn.py`, `kn_headings.py` |
| Batch API run | `api_batch.py plan/submit/status/collect`, `api_front.py` (Preface), `batch.py audit/check`, `check_labels.py`, `repair_inline`, `join_split_entries`, `rkheads` |
| Comparison | `legacy_refs.py` (new shared script, old vs new), `pratipada`/accent report scripts, `qa_sample.md` (Opus agents) |
| Bhāṣya | `publish/bhashya_book.py`, reference-text helper, `wsbook.py`, Wikisource fetcher |
| Print | `publish/volbook.py 11` from `pubcfg.json`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| Old: translator + scan | model viewing scans | Oct 17–23 | `[?]` marks 2,602 / 5,666 (two counts in the records) |
| Old: better-scan verification | session of Oct 24 | PDF 25–140 | many words re-read |
| Old: user's numeral review | review sheets | PDF 1–140 | applied Oct 24 |
| New: gates | `batch.py done/collect` gates (scripts) | every window | 22 stops repaired |
| New: QA samples | 3 Opus agents × 2 samples of 24 pages | pp. 1–267, then 268–696 | 8 ERROR after stage 1; none beyond remarks after stages 2–3 |
| New: free scripts | Dravidian signs, doubled daṇḍa, accent report, `legacy_refs.py` | whole volume | listed, not applied |
| Bhāṣya | Fable agents + reference text; Wikisource comparison | 21 sūktas | NOTEs settled, differences listed |

Not done for Vol 11: a second pass by readers (Vol 11 is not a legacy volume of the Vols 1–10 second pass); the doubled QA sample; answers to its 471 NOTE questions (PUBLICATION_TODO U10 lists "Vol 11: 471"); page 211/212; Saṃhitā accents `--write`; the front matter from the user's scan.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 24 | old English DOCX/PDF, Kannada PDF | not recorded in the commit messages |
| Nov 12 | `vol11_full_Eng.pdf` / `_Kan.pdf` (new text) | 962 / 766 |
| Nov 28 01:59 | `BUILD_STATUS.md`: Eng / Kan | 962 / 689 (its row of `vol11_full.pdf`, 983 pp., is the old file) |
| now | `vol11/review/vol11_full_Eng.pdf`, `vol11_full_Kan.pdf` | 962 / 705 (checked now with `pdfinfo`; Eng last committed Nov 25) |

The Nov 28 BUILD_STATUS counts show footer marks absent (0 of 962 "Kannada edition p.", "REVIEW COPY"), i.e. the English PDF predates the print rules of Nov 25–29. No final copy.

## 6. Where Vol 11 stands (Nov 29 2026)

- Complete English from the supplied text, 0 `[?]`, 471 NOTE marks (rows in `review/notes.tsv`, 472 lines with header).
- Open: page 211/212 (no heading; the NOTE stands), the question list, missing sūkta introductions (the supplied text lacks about ten; REQUIREMENTS K9.6 decides to insert them from the source), front matter, the print-rule rebuild, release gate (H2.1: no NOTE in a published book).
- The old `publish/` Vol 11 scripts still use the old file names (STATUS).

## 7. Lessons specific to Vol 11

1. Redoing a doubtful volume from supplied text cost $10.36 for 696 pages against 25–36k tokens per 3 pages by fresh agents (lessons 63–66).
2. Splitter faults: even-page heads of 12 characters; the first head of a second file renumbered by the neighbour rule (lesson 65).
3. Models change Pāṇini sūtra numbers from memory and write self-notes; a number twin check was extended; letters of another script inside English words need a gate.
4. A QA sample finds a pattern no gate sees: headings a few lines off at page breaks (half of 24 pages in the first sample).
5. Supplied text must be the base: the Sāyaṇa comparison found the supplied text, not Wikisource, was the one misread (K9.4: 2,267 letter differences in 12,239 words).

## 8. Sources used

`vol11/STATUS.md`, `CONTINUE_PROMPT_API.md`, `CONTINUE_PROMPT_HTML.md`, `parts/batch_costs.md`, `parts/bhashya_costs.md`, `review/*` (repair_log, qa_sample, import_report, legacy_compare, wikisource_compare), `docs/SESSION_REPORT_Vol11_verification.md`, `docs/LESSONS.md`, `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`, git log.

*Caveats.* The first translation's sessions and costs are not recorded. The two `[?]` counts of the old text differ. The old Oct 24 PDF page counts are not in the commit messages. The bhāṣya token figures are the agents' own, as logged; 1.139 appears twice in the cost file. The Oct 24 verification report's "main" branch statement was not re-checked.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol11/`, `vol11/review/`, `archive/vol11/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol11/Rigveda_Samhita_Vol11_scan_Kannada_Text.md` | 2026-10-17 | Vol 11: set up English and Kannada files, Devanagari-to-Kannada converter |
| `vol11/review/Rigveda_Bhashya_Reader_Vol11_all.md` | 2026-11-19 | Bhāṣya reader: Vol 11 reading copy (PDF, 166 pages); the volume's Grammar lists are left out where the English of the bhāṣya exists; lists rebuilt |
| `vol11/review/Rigveda_Bhashya_Reader_Vol11_all.pdf` | 2026-11-19 | Bhāṣya reader: Vol 11 reading copy (PDF, 166 pages); the volume's Grammar lists are left out where the English of the bhāṣya exists; lists rebuilt |
| `vol11/review/accent_flags.tsv` | 2026-11-12 | Vol 11: printed pp. 337-342 |
| `vol11/review/accent_report.tsv` | 2026-11-04 | Vols 8-11: add Vedic accent marks to the Samhita blocks from the accented Mandala 1 reference (accent_volume.py); spelling unchanged |
| `vol11/review/accent_report_cumulative.tsv` | 2026-11-12 | Vol 11: printed pp. 1-7 |
| `vol11/review/accent_report_pages.tsv` | 2026-11-12 | Vol 11 finishing: accent report (119 lines, 88 unmatched) with pages |
| `vol11/review/bhashya_notes.tsv` | 2026-11-18 | Bhāṣya run: Vol 11 complete; questions and readings lists; publication list T13 updated |
| `vol11/review/bhashya_readings.tsv` | 2026-11-18 | Bhāṣya run: Vol 11 complete; questions and readings lists; publication list T13 updated |
| `vol11/review/doubled_danda.tsv` | 2026-11-12 | Vol 11: translation complete (pp. 1-696), end-of-volume scripts, legacy_refs.py, STATUS, lesson 66 |
| `vol11/review/inline_readings.tsv` | 2026-11-12 | Vol 11: printed pp. 1-7 |
| `vol11/review/kannada_verse_corrections.tsv` | 2026-11-17 | Vol 11: structure and import steps of the new tool run as a check (new files only; the volume's text is unchanged) |
| `vol11/review/legacy_compare_pages.tsv` | 2026-11-12 | Vol 11: translation complete (pp. 1-696), end-of-volume scripts, legacy_refs.py, STATUS, lesson 66 |
| `vol11/review/refs_applied.tsv` | 2026-11-18 | Vol 11: reference names made uniform by the one list (refs_apply: en deva 55, en latin 51, en latin-twin 2, kn kannada 89, places 1; held ಸೂ. (ಪಾ.।ಸೂ. |
| `vol11/review/source_faults.tsv` | 2026-11-13 | rv: Phase A of the design built and run on Vol 17 (structure by script, import of the existing English, print from the units) |
| `vol11/review/stray_lines_removed.tsv` | 2026-11-17 | Vol 11: structure and import steps of the new tool run as a check (new files only; the volume's text is unchanged) |
| `vol11/review/structure_report.md` | 2026-11-17 | Vol 11: structure and import steps of the new tool run as a check (new files only; the volume's text is unchanged) |
| `vol11/review/verse_misreadings_settled.tsv` | 2026-11-17 | Vol 11: structure and import steps of the new tool run as a check (new files only; the volume's text is unchanged) |
