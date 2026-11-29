# Volume 9 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol9/` (STATUS, TODO, `numerals/README.md`, `contents_src/NOTES.md`, `review/`, `review/second_pass/`, `review/repair_log.md`), `docs/HISTORY.md`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md`, `publish/tools/numeral_pass/METHOD.md`, `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol9/`, the old root paths and `publish/*vol9*` (271 commits, Oct 12 – Nov 28). There is no `archive/vol9/`. "Checked now" marks a figure I measured today.*

## 0. What Volume 9 is

The ninth volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 113–121, the Eighth Adhyāya of the First Aṣṭaka**, with the Pīṭhike (pp. i–vi) and the printed contents (pp. vii–x), printed pp. 1–603. The English file's headings list nine sūktas, starting at printed pp. 2 (113), 97 (114), 149 (115), 177 (116), 308 (117), 415 (118), 452 (119), 495 (120), 537 (121). Note on scope: the set-up commit (Oct 12) and a HISTORY paragraph say "Sūktas 113–130"; the commit of Oct 15 15:07 corrected the range to 113–121 ("CLAUDE.md range corrected"), which is what the file and `STATUS.md` now say. Legacy volume, translated from page scans in Oct 2026.

| File | What it is |
|---|---|
| `vol9/Rigveda_Samhita_Vol9_English_Translation.md` | the English (14,382 lines, 1.99 MB, checked now) |
| `vol9/Rigveda_Samhita_Vol9_Kannada_Text.md` | Kannada book from the supplied text, pp. 2–603 (601 pages made, no gaps, one extra marker p. 361) |
| `vol9/html/rig_9_1.md`, `rig_9_2.md`, `html/figures/` | supplied machine-read text (Nov 27) and 68 pictures |
| `vol9/numerals/` | the user's numeral files (xlsx) and logs |
| `vol9/contents_src/` | the user's contents scan, transcription, English |
| `vol9/review/vol9_full.pdf`, `vol9_full_Kan.pdf`, `second_pass/`, `repair_log.md`, `numerals_aligned_v10.tsv` | review PDFs (833 and 525 pp.), records |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Oct 12 14:21 | output file and project notes, offset −20 |
| 2. Translation from the scan | Oct 15 05:02 – 15:04 | one day, 223 commits; Pīṭhike, contents and Sūktas 113–121 |
| 3. First PDFs | Oct 15 15:07–15:45 | plain PDF, designed print PDF, cover |
| 4. Numerals from the reader's OCR lists | Oct 15 10:26–16:28 | Pīṭhike, pp. 351–353, 335–348, 36–83 |
| 5. User's numeral sheets | Nov 2–5 | pp. 1–100 sheet, then the merged files: 647 tokens set |
| 6. Housekeeping | Nov 4–26 | accents, scans purged, names unified, Nov 18 alignment |
| 7. Supplied text and `[?]` pass | Nov 27 | `[?]` 1,921 → 40; 4 reader batches, 1.24 M tokens |
| 8. Contents, Pīṭhike, Preface | Nov 28 | |

## 2. Chronology

### 2.1 Oct 12–15 — set-up and translation
- Oct 12 14:21 (`d9be53e93`): set-up of the output file. Source `vol9/scans/Rig_Vol9.pdf` (623 PDF pages, Git LFS): **printed = PDF − 20** (title page PDF 21 = printed 1; Sūkta 113 on printed p. 2; contents PDF 14–20). HISTORY records the method decision: OCR (Tesseract, Google Docs) was tried and rejected; read page images directly, **read numerals correctly in the first pass** (digit key in `METHOD.md`), crop to the text area.
- **Oct 15 05:02–15:04** the whole translation: Pīṭhike pp. i–iii, iv–vi and the contents table pp. vii–x (05:02–05:04); Sūkta 113 complete 05:54 (pp. 2–96), 114 at 06:10, 115 at 06:15, 116 at 06:42, Sūkta 117 from 06:42 (the long one, pp. 308–414, to the afternoon: Ṛk 5 at 10:05, Ṛk 11 at 10:46, Ṛk 16 at 14:06), 118–120 by 14:48, Sūkta 121 (Ṛk 14 at 15:03) and **"Sūkta 121 concluded; Volume 9 translation complete (printed pp. 598–603)" at 15:04** (`c6bbc0a2b`). Commit hours: 30 at 05, 58 at 06, 20 at 10, 101 at 14, 10 at 15, 3 at 16. Commits are batches of about 4 printed pages ("Ṛk 8 concluded, Ṛk 9 (printed pp. 574–577)"). Cost of the translation: not recorded.
- Mid-run (10:20) a draft PDF through Sūkta 117 Ṛk 5 was built; at 10:26 the Pīṭhike references were corrected against "the reader's OCR numeral list (PDF 9–12)"; at 10:45–10:50 numerals on pp. 351–353 and sūtra numbers on pp. 335, 344, 347–348 were reconciled with "the reader's numeral lists", disagreements flagged. These lists are the user's own OCR output (Google-Docs OCR), supplied the same day.

### 2.2 Oct 15 — first PDFs and more OCR corrections
15:07 PDF of the complete translation; 15:20 designed print PDF (`publish/out/vol9_full.pdf`, build config for Vol 9, `build_vol45.py 9 full`, cleaner `vol67_clean.py`; title page image `assets/title_vol9.jpg`); 15:45 ornate cover from PDF p. 1 and the original title-page scan at p. 9. 16:17–16:28: numerals of pp. 36–83 corrected against the OCR (6-3-60, 3-4-94, 7-1-82/85, Ni. 11-48, 12-7, 3-19, Ṛ. 1-95-13) and the sūtra/Nirukta numbers "added per page". The page count of the first designed PDF is not in the commit message.

### 2.3 Nov 2–5 — the user's numeral sheets
- **Nov 2 13:51** (`854247688`): the user's numeral sheet for PDF 1–100 applied "by location (ordered alignment)"; the tools take a `NUM_VOL` variable. `review/numerals_aligned_v10.tsv` and `numerals_aligned_review_v10.tsv` are the output of this alignment (the first rows: PDF p. 10 `6-62-2` → `6-62-5`; p. 12 `1-123-4` → `1-123-9`).
- **Nov 4 15:15:** Vedic accent marks added to Saṃhitā blocks of Vols 8–11 (`accent_volume.py`; `review/accent_report.tsv`).
- **Nov 5** (`vol9/numerals/README.md`): `Rigveda_Clean_Numerals_9_1_100.xlsx` (PDF 2–100, 422 rows) + `…_9_101_623.xlsx` (2,330 rows) merged into `Rigveda_Numerals_Lines_9_2_623.xlsx`; **file page = PDF page** (1,212 exact overlaps at offset 0, ≤ 74 elsewhere). First alignment: SAME 1,449, SAME-but-md-has-`[?]` 8, DIFFERENT 616, NOT FOUND 723; `[?]` dropped on rows equal to the file. On the user's word "all are correct in my file": incomplete md tokens (`4-?`, `3-?? as read [?]`) read and replaced by the file's full value (170) and multi-reference lines applied in order: **647 tokens changed**, 34 rows skipped (30 at edit distance ≥ 4, 4 incomplete). Re-run: SAME 1,897, DIFFERENT 274, NOT FOUND 625. A second matching of NOT FOUND rows with the English gloss of column E was made (report only). The page headings were changed to `### Printed p. N (PDF M)` (script updated).

### 2.4 Nov 8–26 — housekeeping
Nov 8 scans purged; Nov 13 built files removed from the volume folder; Nov 18 `refs_apply.py` (en deva 44, en latin 1,809, twin 44; the Pāṇini label held); Nov 18 alignment (nothing applied: all 8 rows of equal part count and context ≥ 0.8 were read, e.g. `10-?? → 10-16` skipped because the same token pairs with 10-15 from the neighbouring page; Pā. Sū. 6-2-172 vs 6-2-171 left for the user); list for the user `Vol9_for_user_Nov18.tsv` (281 DIFFERENT rows not applied, 10 md numerals still `[?]`, 622 file rows not found). Vol 9 has **no GLOSS markers** (checked now: 0) — the gloss sessions of Nov 17–18 did not touch it. Nov 26: reference list forms applied in every volume (`55d14d604`; one change in the Kannada).

### 2.5 Nov 27 — supplied text and `[?]` pass (14:08–15:00)
- `da3ee3b2c`: supplied text pp. 2–603 in two files, 68 pictures, Kannada book (601 pages; head anomalies at pp. 2, 36, 362, 597).
- S3 `qmark_strip.py 9` (`0165e6f88`): BLOCK 765 marks from 501 Sanskrit-block lines, BARE 2, NUMREAD/NUMOK 599 (marks on numerals that the Kannada confirms): **1,921 → 555** `[?]` (the tool was taught Latin "as read" and "as printed [?]" confirmed by the Kannada).
- **Four mark-only reader batches** (14:19–14:50; pages 1–150, 24–173, 29–178, 29–133 of the Kannada; `batches.tsv`): 547 findings, **507 applied (578 edits, none failed)**, 40 kept; 1,235k reader tokens (6.9k per page): 228k, 363k, 309k, 335k; first batch 555 → 428 marks. Result: **40 `[?]` left** (Kannada non-words, front matter/progress note, sūtras the Kannada lacks). The status report lists 20 "other" open items — unmarked places where the English disagrees with the Kannada (e.g. p. 59/60 Ni. 3-9 vs Kannada Ni. 2-19; p. 181 impossible 11-25-10; p. 286 Pā. 9-1-15; p. 290 Vaśa sūkta "three Ṛks" vs 33), left unedited.
- 15:00 (`9b2548be2`): `pratipada_apply.py` on the Kannada file: **56 certain word-meaning fixes** (28 skipped: not one letter or not unique; `data/source_fixes.tsv`); `recheck_numbers.py 9 --apply`: **68 reference corrections from the Kannada** (repair log, tag NUMBER; 3 more proposals and 626 manual cases remain in `review/recheck/numbers_candidates.tsv`).
- Decision recorded in TODO: legacy form, no NOTE conversion.

### 2.6 Nov 28 — contents, Pīṭhike, Preface
Contents from the user's scans (`ba178b9b5`: Kannada transcription, English contents, config; `contents_kan.py --transcription`); Kannada books of Vols 9, 20, 11 rebuilt with the printed contents page; Pīṭhike in Kannada (`kn_front.py`); English contents section written into the .md; Preface placed at the top (no text change). Kannada review PDF 525 pp.

## 3. The tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading scans (Oct 15) | direct viewing of page images; the shared legacy tools; the user's OCR lists as a numeral source |
| User numeral sheets | `publish/tools/ref_check/` (`numeral_align_all.py`, `numeral_apply_different.py` incl. `--parts-ok`, `numeral_drop_q_same.py`); `NUM_VOL` setting |
| Accents | `accent_volume.py` |
| Supplied text, `[?]` pass | `html_pages.py`, `prose_kn.py`, `qmark_strip.py`, reader brief `SECOND_PASS_BRIEF.md`, `sp_apply.py`, `sp_report.py`, `pratipada_check.py` + `pratipada_apply.py`, `recheck_numbers.py`, `refs_apply.py` |
| Front matter | `kn_front.py`, `contents_kan.py`, `contents_to_md.py` |
| Print | `publish/build_vol45.py`, `vol67_clean.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | model viewing scan pages | whole volume | 1,921 `[?]` before Nov 27 |
| 2. User's OCR lists | Oct 15 | Pīṭhike, pp. 36–83, 335–353 | numerals corrected |
| 3. User's numeral sheets | Nov 2–5 | all references | 647 tokens set; `[?]` dropped on equal rows |
| 4. `[?]` second pass | scripts + 4 Sonnet batches | marks only | 1,921 → 40 |
| 5. Kannada source repairs | `pratipada_apply`, `recheck_numbers` | Kannada words, references | 56 + 68 |

Not done: page-by-page reading of the 603 pages (8k tokens a page); the 20 open items; the 626 manual number cases; NOTE conversion (not now); bhāṣya English; remark clean-up (dry run Nov 26: 121 lines); scan check.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 15 15:07 | plain PDF of the complete translation | not recorded |
| Oct 15 15:20 | designed print PDF | not recorded in the commit |
| Nov 28 01:59 | English review PDF (BUILD_STATUS) | 833 |
| Nov 28 01:59 | Kannada review PDF | 525 |

`BUILD_STATUS.md` counts `[?]` 1,973 and "original p. N" 604 for the English PDF; the .md now has 25 lines with `[?]`, so the PDF predates the Nov 27 pass or counts differently (not reconciled). No final copy.

## 6. Where Vol 9 stands (Nov 29 2026)

Checked now: 25 lines with `[?]`, 25 with `[sic]`, 0 GLOSS. `STATUS.md` still says "Numeral pass status: not recorded (`vol9/numerals/` is empty)" and scope "113–121" — the first sentence is stale (the folder has the sheets and logs). Open: 40 marks (per the Nov 27 report), 20 unmarked disagreements, 281 DIFFERENT rows and 622 not-found rows on the Nov 18 list, page-by-page reading, `cleanup_remarks.py 9 all`, review PDF with the print rules.

## 7. Lessons specific to Vol 9

1. A whole volume of 603 pages was translated in 10 hours of one day (Oct 15), but numerals were still wrong or unread: the user's numeral sheets later changed 647 tokens.
2. A scope written at set-up ("113–130") was wrong; the contents table gives the sūkta range.
3. The cheapest `[?]` pass so far: 1,921 → 40 for 1.24 M reader tokens plus scripts, because `qmark_strip` cleared 1,366 marks by script (BLOCK 765, NUMREAD/NUMOK 599, BARE 2).
4. Incomplete tokens (`4-?`) are best filled from the user's sheet by ordered alignment.

## 8. Sources used

`vol9/STATUS.md`, `TODO.md`, `numerals/README.md`, `contents_src/NOTES.md`, `review/second_pass/STATUS_REPORT.md`, `batches.tsv`, `review/repair_log.md`; `docs/HISTORY.md` ("Volume 9 (set up Oct 2026)"), `LESSONS.md`, `REQUIREMENTS.md`; `publish/tools/numeral_pass/METHOD.md`, `NUMERAL_FILE_LESSONS.md`, `publish/BUILD_STATUS.md`; git log of `vol9` and old paths.

*Caveats.* The translation phase has no cost record and no page counts for the October PDFs; nothing records when the user's OCR lists were made, only that the commits cite "the reader's OCR"; the figures for the second pass are those of the Nov 27 report; no PDF was opened.
