# Volume 7 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol7/` (STATUS, TODO, `numerals/README.md`, `review/repair_log.md`, `review/second_pass/`, `review/kn_gaps.md`, `parts/batch_costs.md`, `review/preface_cost.md`), `docs/HISTORY.md`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md`, `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol7/`, the old root paths and `publish/*vol7*` (310 commits, Oct 7 – Nov 28). There is no `archive/vol7/` (the volume's scan-period scripts were shared ones). "Checked now" marks a figure I measured today.*

## 0. What Volume 7 is

The seventh volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 81–94, the Sixth Adhyāya of the First Aṣṭaka**, printed pp. 1–567 (Sūkta 94, 16 Ṛks, ends with the line "94ne sūktavu samāptavāgide"; the scan has no adhyāya colophon). Legacy volume, translated from page scans in Oct 2026.

| File | What it is |
|---|---|
| `vol7/Rigveda_Samhita_Vol7_English_Translation.md` | the English (16,477 lines, 2.20 MB, checked now) |
| `vol7/Rigveda_Samhita_Vol7_Kannada_Text.md` | Kannada book made from the supplied text, pp. 2–567 (564 pages made; printed p. 361 has no page of its own) |
| `vol7/html/rig_7_1.md`, `rig_7_2.md`, `html/figures/` | supplied machine-read text (delivered Nov 27) and 27 pictures |
| `vol7/numerals/` | the user's numeral files (xlsx) and the logs of their application (28 files) |
| `vol7/review/vol7_full.pdf`, `vol7_full_Kan.pdf`, `review/second_pass/`, `repair_log.md` | review PDFs (982 and 518 pp.), second-pass records, every repair |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Translation from the scan | Oct 7 15:39 – Oct 8 10:36 | about 195 commits of 3 printed pages; Sūktas 81–94 |
| 2. First builds | Oct 8 | plain .docx/.pdf (587 pp.); designed print PDF (982 pp.) |
| 3. Reference-text pilot | Nov 3–4 | two `[?]` corrected from Müller's edition |
| 4. User's numeral files | Nov 4 | many numeral passes on one day, files version 1 and 2 |
| 5. Accents | Nov 4 | 250 Saṃhitā lines accented from the accented Maṇḍala 1 reference |
| 6. Housekeeping | Nov 8–19 | scans purged, glosses marked, names unified, Nov 18 alignment reports |
| 7. Supplied text and `[?]` pass | Nov 27 | `[?]` 1,939 → 341, 12 reader batches, 3.15 M tokens |
| 8. Print, contents, Preface | Nov 28 | Kannada PDF 518 pp., Preface p. iii added from the user's scan, English contents |

## 2. Chronology

### 2.1 Oct 7–8 — translation from the scan
- Set-up commit `6fcc93805` (Oct 7 15:39): output file, Sūkta 81 opening and Ṛk 81.1 (pp. 1–3); contents read; **printed = PDF − 15** in the scan (`vol7/scans/Rig_Vol7.pdf`, 582 PDF pages). Method as for all legacy volumes: batches of 3 pages, view each page, commit and push each batch, strip only the trailing progress note.
- Pace from `git log`: Sūktas 81–83 by 16:15 on Oct 7; Sūkta 84 complete at 23:53 (pp. 141–143); then a late-night run through Sūkta 85 (23:54–00:07; one batch a minute) and 86 (00:09–00:16); Sūkta 87 complete 00:56, 88 at 03:16, 89 at 04:52, 90 at 04:59, 91 at 05:41, 92 at 06:09, 93 at 10:13, Sūkta 94 from 10:14 to **10:36 Oct 8** ("Vol 7: complete (Sūkta 94 ends p. 567)", `c843a1540`). Branch `claude/modest-ptolemy-9efv8s`; the translation reached `main` from the user's own branch (HISTORY: commit `8faf224`).
- **Gap:** printed p. 413 is missing from the scan; PDF 428 held a stray duplicate of printed p. 513, translated at its place (commit `5fdd940e0`, "incl. printed p. 513 in its place"). A gap note stands in the text. The Pīṭhike was translated before the Sixth Adhyāya (HISTORY).
- A `restore earlier Sūkta 93/92/91 flags in the progress note` commit (10:32) shows the progress note, which carries the open `[?]` list, was rewritten at the end.
- Costs of the translation: not recorded.

### 2.2 Oct 8–17 — first builds
Oct 8 10:39 plain `.docx` and `.pdf` (587 pp.; Devanagari count 216,917 equals the .md; HISTORY); 11:00 designed print PDF with Vol 6 (`build_vol45.py 7 full`, cleaner `publish/vol67_clean.py`, cover from scan p. 1): **982 pp.** The worklist `publish/review/All_volumes_review_worklist.xlsx` listed 3,342 flagged spots for Vol 7 (total 14,578 over all volumes, HISTORY).

### 2.3 Nov 3–4 — reference-text pilot and the user's numeral files
- **Müller pilot** (Nov 4 05:15, `4f2ce2069`): `publish/tools/ref_check/ref_check.py` against `muller-655-900.pdf`; two `[?]` fixed (pp. 196, 204); later `ātmīyai(ḥ)` at pp. 243 and 292 (`fa3f84355`), Nirukta 12-41 → 12-39 in five places (the numeral file and Müller agree).
- **The user's numeral file** (`numerals/Rigveda_Clean_Numerals_17_582.xlsx`, 1,845 rows: page, line, Kannada digits, English digits, noisy OCR line context; only references with separators). A second file `…_7_7_582.xlsx` (pages 7–582, file page = PDF page) arrived the same morning. In one day (Nov 4 06:37–16:20) the passes were, in order, as `vol7/numerals/README.md` and the commits record:
  1. context matcher (report only): of 399 numeral `[?]` examined, 55 agree, 92 differ, 252 have no candidate;
  2. `[?]` dropped on **35** numerals the file agrees with; 29 differing values not applied;
  3. exact digit match on a page window: **128**; Nirukta fix; 13 replacements ("my numerals are always correct", user);
  4. page-set comparison, 15 look-alike swaps, then 66 exact + 11 pairings, 28 one-digit pairings (33 distance-2 pairings and 8 malformed ones were **reverted** as junk, `f3ad0dca6`);
  5. new file: 34 exact, 8 same-shape; English-only sweep (174 occurrences); user-confirmed items (Ai. Ā. 5-3-3 → 5-2-2, 3-33 → 3-313, 3-3 → 3-13, 4-1-31 → 4-1-01; six items from the user's filled sheet);
  6. nearest unused entry: 115 + 46 twins, 55 stay `[?]`;
  7. check of unflagged numerals: 676 confirmed, 445 unconfirmed; row-by-row alignment `numeral_align_all.py` (SAME / SAME-but-md-has-[?] / DIFFERENT / NOT FOUND); `[?]` dropped on **291** numerals (305 tokens, user checked the list: all OK); file value applied to DIFFERENT rows of equal part count: **403** tokens (127 skipped); with part-count change after the user's confirmation: **229** more (12 skipped).
- **Accents** (Nov 4 14:43, `7fc2f87a1`): `accent_volume.py` added Vedic accent marks to 250 Saṃhitā lines from the accented Maṇḍala 1 reference (spelling unchanged; `review/accent_report.tsv`).
- Lessons from this day became `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md` ("match every numeral with context and position, never only the `[?]` ones"; a pairing by digits alone produced `6-4-24` → `6-4-24-4`). The numeral work of Vols 8 and 9 reused these tools.

### 2.4 Nov 8–19 — housekeeping
Nov 8: state moved to `STATUS.md`; scan PDFs removed from the tree and purged from history. Nov 13: built files removed from the volume folder. Nov 17–18: **GLOSS** markers (209 + 39 labelled glosses; 248 markers; `glosses_removed.tsv` 249 rows). Nov 18: `refs_apply.py` (en deva 122, en latin 720, twin 28); the Nov 18 alignment (`Vols 7–10: numeral_align_all`): 7 `[?]` dropped, 2 numbers set to the file's value (1-113-11 → 1-113-3, 1-113-8 → 1-113-11); a list for the user `Vol7_for_user_Nov18.tsv` (192 DIFFERENT rows not applied, 261 numerals still `[?]`, 413 file rows not found in the md).

### 2.5 Nov 27 — supplied text and the `[?]` pass
- Supplied text in two files (pp. 2–567) and 27 pictures; Kannada book made (`9658cf178`, 15:20); the second pass for Vol 7 was limited by the user to the **`[?]` marks** (not a page-by-page reading).
- **S2 inventory:** 1,939 `[?]` (`qmarks.tsv`). `qmark_strip.py 7 --write`: BLOCK 163 marks removed from 96 Sanskrit-block lines (derived data) and BARE 13 (176 in total).
- **12 mark-only reader batches** (150 marks each, 15:31–17:15; `batches.tsv`): 1,628 findings, **1,312 applied (1,321 edits, none failed)**, 316 kept; 3,146k reader tokens (5.6k per page); classes Q1 637, Q2 790 (474 applied, 316 kept), S3 201. Batch 12 (pp. 563–567) saw 91 marks, removed 20, kept 71 (51 are in the closing progress note, never edited by hand).
- 20 Pratipadārtha words corrected in the Kannada (`data/source_fixes.tsv`); 3 GLOSS markers restored. Result: **341 marks left** (282 Latin, 40 in our remarks, 18 number, 1 Devanagari).
- Records: `kn_misprints.tsv` (71 lines), `decided_by_default.tsv` (251), `open.tsv` (7: Pā. 3-685, 6-1-49; Ṛ. 5-45-55, 18-39-12, 6-103 as printed), `questions.tsv` empty. Preface cost `review/preface_cost.md`: front matter $0.118; p. iii from scan $0.013.

### 2.6 Nov 28 — print line and front matter
Kannada review PDF with the printed contents page; Pīṭhike in Kannada (`kn_front.py`); the user's preface scans (`7d1996c5b`): printed p. iii was found missing in the supplied text and added in Kannada and English from the scan (two agreeing readings, `tools/rv/en_page.py`), page mark v set; English contents section written and Preface placed at the top.

## 3. The tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading the scan (Oct) | the shared page viewers of the legacy workflow (no `archive/vol7` exists) |
| Reference check against a printed edition | `publish/tools/ref_check/ref_check.py` (Müller) |
| User numeral files | `numeral_match.py`, `numeral_apply.py`, `numeral_exact.py`, `numeral_pageset.py`, `numeral_pairs`, `numeral_align_all.py`, `numeral_apply_different.py`, `numeral_drop_q_same.py`, `numeral_sweep_english.py` (`publish/tools/ref_check/`) |
| Accents | `accent_volume.py` |
| `[?]` pass | `tools/rv/qmark_strip.py`, `tools/rv/SECOND_PASS_BRIEF.md`-based readers, `sp_apply.py`, `sp_report.py` |
| Others | `refs_apply.py`, `gloss_marker.py`, `recheck.py`, `recheck_numbers.py` (39 unambiguous reference corrections listed, **not applied**), `pratipada_check.py` |
| Print | `publish/build_vol45.py`, `vol67_clean.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | model viewing scan pages | whole volume | `[?]` on 1,939 places later |
| 2. Reference text | Müller's edition | references | 2 `[?]` fixed, Ni. 12-39 |
| 3. User's numeral files | alignment + user's rulings, Nov 4 | all references, not only `[?]` | roughly 1,200 tokens set or confirmed (403 + 229 + 291 dropped + exact matches) |
| 4. Accents | accented Maṇḍala 1 reference | 250 Saṃhitā lines | spelling unchanged |
| 5. `[?]` second pass | Sonnet readers, supplied Kannada | marks only | 1,939 → 341 |
| 6. Print rule reviews | user, Nov 25–29 | layout | shared step |

Not done: page-by-page reading for unmarked wrong numbers; `recheck_numbers.py 7 --write`; sample check of the Q2 removals (the readers also changed some unmarked numerals of the same citation); NOTE conversion (skipped by the user); bhāṣya English; remark clean-up (dry run of Nov 26: 88 lines); scan check.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 8 | plain .docx/.pdf | 587 |
| Oct 8 | designed print PDF | 982 |
| Nov 28 06:30 | English review PDF (BUILD_STATUS) | 982 |
| Nov 28 06:30 | Kannada review PDF | 518 |

`BUILD_STATUS.md` records for the English PDF `[?]` 3,090, "original p. N" 567 and no REVIEW COPY footer; the figure 3,090 does not match the 251 lines with `[?]` in the .md now, so the PDF row seems to predate the Nov 27 pass or counts differently — not reconciled.

## 6. Where Vol 7 stands (Nov 29 2026)

Checked now: English has 251 lines with `[?]`, 51 with `[sic]`, 248 with GLOSS. Open: p. 198 `व्यत्ययेन मध्यमः [?]`; p. 413 missing from the scan; the 341 marks; 39 unambiguous reference corrections unapplied; 192 DIFFERENT file rows and 261 doubtful numerals on the Nov 18 list; no `volcfg.json` (so `batch.py audit 7` does not run); no final copy while GLOSS markers remain.

## 7. Lessons specific to Vol 7

1. The user's numeral file is machine OCR that the user treats as correct; it loses separators (`7-4-79` → `7-479`): pair by reading order + context + digits, review a preview before applying (NUMERAL_FILE_LESSONS).
2. Pairing by the page pool alone created junk (33 + 8 pairings reverted).
3. A `[?]` on a value that already equals the file stays forever unless every numeral is compared.
4. Mark-only reading is cheap (5.6k tokens a page) but leaves unmarked errors.

## 8. Sources used

`vol7/STATUS.md`, `TODO.md`, `numerals/README.md`, `review/repair_log.md` (1,404 lines), `review/second_pass/*`, `review/kn_gaps.md`, `review/preface_cost.md`; `docs/HISTORY.md`, `LESSONS.md`, `REQUIREMENTS.md`; `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md`, `publish/BUILD_STATUS.md`; git log of `vol7` and old paths.

*Caveats.* The translation's cost and number of sessions are not recorded; commit counts are from `git log` (approximate for the translation phase); the 982-page figure of Oct 8 is from HISTORY. No PDF was opened or rebuilt.
