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
| 7. Supplied text and second pass (`review/second_pass/`) | Nov 27 14:08–15:00 | supplied text; sieve of all 603 pages; `qmark_strip` 1,921 → 555 `[?]`; 4 mark-only reader batches (547 findings, 507 applied, 578 edits, 1,235k tokens) → 40 `[?]`; then 56 Kannada word fixes and 68 reference fixes |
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
This day is the volume's **second pass** (`vol9/review/second_pass/`; legacy-volume method of CLAUDE.md, reader brief `tools/rv/SECOND_PASS_BRIEF.md`, with the mark-only reader brief `QMARK_READER_BRIEF.md` of the Vol 7/8/10 `[?]` pass). Commits of `vol9/review/second_pass` (14:09–14:50): `8197950f9`, `f103688f1`, `0165e6f88`, `ce3742281`, `ba8d105b6`, `89e3bf435`, `4420ee60e`, `45b1fd407`, `549141ea0`, `4d07e28fd`, `441e869b4`. The commit bodies carry only the attribution lines, so the figures below come from the record files, not from commit messages.
- 14:09 (`8197950f9`, `f103688f1`): **sieve** (`second_pass_sieve.py`; `sieve.tsv`, 604 data rows: page 0, pages 2–603; `sieve_segments.tsv`, 607 rows) and record files with headers; shared tools copied file by file from the Vol 10 branch (`qmark_strip`, reader brief); `recheck_numbers.py` mkdir fix. Sieve columns per page: reference only in the English, number only in the English, quotation not found in the Kannada, `[?]`, `[sic]`, remarks, GLOSS. Column totals (checked now, summed from the current `sieve.tsv`, which was rewritten at 14:50 after the marks fell): 723 references only in the English, 229 numbers only in the English, 325 quotations not found, 40 `[?]`, 36 `[sic]`, 972 remarks, 0 GLOSS. The sieve is a hint list for readers, not a reading.
- 14:09 S3 `qmark_strip.py 9` (`0165e6f88`): BLOCK 765 marks from 501 Sanskrit-block lines, BARE 2, NUMREAD/NUMOK 599 (marks on numerals that the Kannada confirms): **1,921 → 555** `[?]` (the tool was taught Latin "as read" and "as printed [?]" confirmed by the Kannada). `qmarks.tsv` (40 rows now: 36 `latin`, 4 `remark`) is the list of marks the readers worked from; it was renumbered after batch 3 and again at 14:50.
- **Four mark-only reader batches** (one fresh Sonnet reader each, one at a time; `batches.tsv`, edit files `edits/m1-150.tsv`, `m24-173.tsv`, `m29-178.tsv`, `m29-133.tsv` with `.result.tsv`; result commits 14:19, 14:32, 14:42, 14:50):

  | Batch | Range | Findings | Applied | Edits ok / failed | Kept | Tokens | Result commit |
  |---|---|---|---|---|---|---|---|
  | 1 | 1–150 | 130 | 122 | 122 / 0 | 8 | 228k | `ce374228` |
  | 2 | 24–173 | 173 | 167 | 167 / 0 | 6 | 363k | `89e3bf43` |
  | 3 | 29–178 | 170 | 165 | 165 / 0 | 5 | 309k | `45b1fd40` |
  | 4 | 29–133 | 128 | 124 | 124 / 0 | 4 | 335k | `4d07e28f` |
  | total | | 547 | 507 | 578 / 0 | 40 | 1,235k | |

  **What the ranges are.** `STATUS_REPORT.md` calls them "pages" ("Pages read: 178 (1–150, 24–173, 29–178, 29–133)", "per page 6.9k", stage "S2 reading in page batches"). The records say otherwise: the commit messages name them `q1-q150`, `q24-q173`, `q29-q178`, `q29-q133` and the edit files are `m1-150.tsv` etc.; the `basis` column of `findings.tsv` carries `[qN]` ids (checked now: 541 of 547 rows carry one, ids 1–178). The `q` numbers are the numbers in `qmarks.tsv` (the list of remaining marks, renumbered between batches, so the ranges overlap), and `sp_report.py` printed them as page numbers because it reads `first`/`last` of `batches.tsv` as pages. So the status report's "178 pages read" is really 178 mark slots; "per page 6.9k" is per slot. The findings do lie on **279 distinct printed pages** between p. 2 and p. 603 (checked now), because each mark sits on its own page and the reader looked at that page's Kannada. There is **no record of a page-by-page reading of the whole volume**, no S4 coverage record, and no reader tokens beyond these four batches.
  Counts (status report and checked now): kinds Q1 307, Q2 146, S3 94 (Q1 and S3 all applied; Q2: 106 applied, 40 kept); all by reader R1; 0 open questions (`questions.tsv` has a header only). First batch took 555 → 428 marks; the end state is **40 `[?]` left**: 15 rows of `kn_misprints.tsv` (Kannada non-words where the English has the real form, kept) and 25 of `decided_by_default.tsv` (front matter and progress note marks that `sp_apply` cannot address, sūtras the Kannada lacks; English kept) — 15 + 25 = 40 equals the 40 kept findings. Rate (LESSONS): about 2.4k tokens per mark (1,235k over 515 marks settled: 555 − 40).
- **Method rules in force** (brief and CLAUDE.md): numbers from the supplied Kannada always; where a printed `[?]` stands next to a number the Kannada has, the Kannada number replaces the whole doubtful form; a number the print lacks is removed; an impossible printed number is applied as printed and listed in `open.tsv`; no question list for the editor (user, Nov 25); other doubt: English kept, row in `decided_by_default.tsv`; omissions not added; Sanskrit blocks and Devanagari/IAST lines of the English are derived data and not edited; legacy marks `[sic]`, "as read", GLOSS are not findings; every English edit logged in `review/repair_log.md` under "second pass" (checked now: 4 such headings), Kannada edits in `data/source_fixes.tsv`; edits placed by `sp_apply.py` (exact once). Readers did not run `sp_report.py`; the dispatcher did.
- **`open.tsv`** (29 rows, all kind `other`, checked now; the Nov 29 draft of this report said 20): unmarked places where the English disagrees with the Kannada, left, and impossible or odd printed numbers applied as printed (p. 181 `11-25-10` and `1-211-13`; p. 286 Pā. Sū. 9-1-15, 9-2-13, 9-4-48 with no ninth adhyāya; plus sūtra numbers printed oddly on pp. 263, 269, 278, 307, 312, 327, 335, 344 and 510). Further examples: p. 59/60 Ni. 3-9 vs Kannada Ni. 2-19; p. 290 Vaśa sūkta "three Ṛks" vs 33; p. 256/255 "twenty-four" and "sixteen" vs Kannada 46 and 26; p. 246 "nine-hundred-and-ninety" vs 9×90 = 810. None edited.
- 14:50 (`441e869b4`, "S5-S6: records, TODO, STATUS, LESSONS"): TODO marks the second pass of the `[?]` marks "finished"; `STATUS.md` got a "Second pass" section; `LESSONS.md` a "Vol 9 second pass" section; the sieve and `qmarks.tsv` were re-run. The generated status report was not re-made after that, so it still says "S2 reading in page batches" and "Next: the next page batch", which disagrees with TODO ("finished").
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
| 4. Second pass, Nov 27 (`review/second_pass/`) | sieve of all 603 pages (hints); `qmark_strip.py` (scripts); 4 fresh Sonnet readers (R1) following the second-pass brief, edits placed by `sp_apply.py` | sieve: every page; readers: the `[?]` marks (findings on 279 pages), Kannada against English at each mark | 1,921 → 555 by script (BLOCK 765, BARE 2, NUMREAD/NUMOK 599) → 40 by readers; 547 findings, 507 applied, 578 edits (0 failed), 40 kept; 15 Kannada misprints and 25 default decisions recorded; 29 open items; 0 questions |
| 5. Kannada source repairs | `pratipada_apply`, `recheck_numbers` | Kannada words, references | 56 + 68 |

Not done (records): a reading of all 603 pages page by page — the second pass read around the marks only; the status report's "pages read 178" counts mark slots, not pages (section 2.5), and records no S4 coverage check or S5 picture check; the 29 `open.tsv` items; the 626 manual number cases; NOTE conversion (not now); bhāṣya English; remark clean-up (dry run Nov 26: 121 lines); scan check.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 15 15:07 | plain PDF of the complete translation | not recorded |
| Oct 15 15:20 | designed print PDF | not recorded in the commit |
| Nov 28 01:59 | English review PDF (BUILD_STATUS) | 833 |
| Nov 28 01:59 | Kannada review PDF | 525 |

`BUILD_STATUS.md` counts `[?]` 1,973 and "original p. N" 604 for the English PDF; the .md now has 25 lines with `[?]`, so the PDF predates the Nov 27 pass or counts differently (not reconciled). No final copy.

## 6. Where Vol 9 stands (Nov 29 2026)

Checked now: 25 lines with `[?]`, 25 with `[sic]`, 0 GLOSS. `STATUS.md` still says "Numeral pass status: not recorded (`vol9/numerals/` is empty)" and scope "113–121" — the first sentence is stale (the folder has the sheets and logs). The second pass of Nov 27 is recorded as finished in `TODO.md` (A) but the generated status report still reads "S2 reading in page batches"; `STATUS.md` has a "Second pass" section (`[?]` 1,921 → 40) but its "Status" line says only "Translated (complete)". Open: 40 marks (report; checked now: `qmarks.tsv` 40 rows, `sieve.tsv` `q_marks` sum 40, the English file has 25 lines / 29 occurrences of `[?]` — the three counts are of different things and were not reconciled), 29 `open.tsv` items (unmarked disagreements and odd printed numbers applied as printed), 281 DIFFERENT rows and 622 not-found rows on the Nov 18 list, page-by-page reading, `cleanup_remarks.py 9 all`, review PDF with the print rules.

## 7. Lessons specific to Vol 9

1. A whole volume of 603 pages was translated in 10 hours of one day (Oct 15), but numerals were still wrong or unread: the user's numeral sheets later changed 647 tokens.
2. A scope written at set-up ("113–130") was wrong; the contents table gives the sūkta range.
3. The second pass: 1,921 → 40 `[?]` for 1.235 M reader tokens plus scripts (about 2.4k per mark, LESSONS), because `qmark_strip` cleared 1,366 marks by script (BLOCK 765, NUMREAD/NUMOK 599, BARE 2). I did not compare it with other volumes' passes in this report except Vol 7 (12 batches, 3.15M tokens, 1,939 → 341, per LESSONS).
3a. `sp_report.py` labels the first/last columns of `batches.tsv` as pages; for a mark-only batch they are mark numbers (`q1-q150`), so "pages read" and "per page" in the status report are wrong for such batches. A tool fix, not a Vol 9 fix (CLAUDE.md rule 7).
4. Incomplete tokens (`4-?`) are best filled from the user's sheet by ordered alignment.

## 8. Sources used

`vol9/STATUS.md`, `TODO.md`, `numerals/README.md`, `contents_src/NOTES.md`, `review/second_pass/` (`STATUS_REPORT.md`, `batches.tsv`, `findings.tsv`, `edits/`, `kn_misprints.tsv`, `decided_by_default.tsv`, `open.tsv`, `qmarks.tsv`, `sieve.tsv`, `sieve_segments.tsv`, `questions.tsv`), `tools/rv/SECOND_PASS_BRIEF.md`, `review/repair_log.md`; `docs/HISTORY.md` ("Volume 9 (set up Oct 2026)"), `LESSONS.md`, `REQUIREMENTS.md`; `publish/tools/numeral_pass/METHOD.md`, `NUMERAL_FILE_LESSONS.md`, `publish/BUILD_STATUS.md`; git log of `vol9` and old paths.

*Caveats.* The translation phase has no cost record and no page counts for the October PDFs; nothing records when the user's OCR lists were made, only that the commits cite "the reader's OCR"; the second-pass commit bodies hold only attribution lines, so its figures come from the record files (`batches.tsv`, `findings.tsv`, `STATUS_REPORT.md`, TODO, LESSONS) plus counts made today; the earlier draft of this report wrongly said Vol 9 had no second pass and called its pass a `[?]` pass only: it is a second pass whose readers worked around the `[?]` marks. Figures that disagree: the batch ranges (marks, printed as pages), `batches.tsv` edits_ok 578 against 505 rows in the four edit files (checked now: 122 + 145 + 147 + 91), and the status report's "next page batch" against TODO "finished". No PDF was opened.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol9/`, `vol9/review/`, `archive/vol9/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol9/contents_en.json` | 2026-11-28 | Vols 8 and 9: contents from the user's scans (Kannada transcription, English contents, config); contents_kan.py --transcription |
| `vol9/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol9/review/kn_full_notes.md` | 2026-11-27 | Vol 9 second pass S0-S1: supplied text, figures, Kannada book (A5) |
| `vol9/review/pratipada_check_source.tsv` | 2026-11-27 | Vol 9 second pass S2: sieve, qmarks, record files; shared tools from Vol 10 branch (qmark_strip, reader brief); recheck_numbers mkdir fix |
| `vol9/review/preface_kn.md` | 2026-11-28 | Pīṭhike added: English+Kannada for Vols 12, 14, 15 (api_front.py); Kannada for Vols 2, 7, 8, 9, 25 (new tools/rv/kn_front.py) |
| `vol9/review/qmark_strip_removed.tsv` | 2026-11-27 | Vol 9 S3: qmark_strip (BLOCK 765, BARE 2, NUMREAD/NUMOK 599): 1921 -> 555 [?]; qmark_strip accepts Latin as-read and 'as printed [?]' confirmed by the |
| `vol9/review/refs_applied.tsv` | 2026-11-18 | Vol 9: reference names made uniform by the one list (refs_apply: en deva 44, en latin 1809, en latin-twin 44; held ಪಾ.) |
