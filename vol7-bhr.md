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
| 7. Supplied text and second pass | Nov 27 15:20 – 17:16 | Kannada book from the supplied text; sieve of all 567 pages; `[?]` inventory (1,939) and strip (176); 12 reader batches over pp. 1–567 (564 pages read): 1,628 findings, 1,312 applied (1,321 edits, 0 failed), 316 kept; 3,146k reader tokens (5.6k per page); `[?]` 1,939 → 341 |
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

### 2.5 Nov 27 — supplied text and the second pass (all in one afternoon: 15:20 – 17:16, 38 commits touching `vol7/review/second_pass`)
Vol 7 did get a second pass, run on Nov 27 under the shared second-pass method (`tools/rv/SECOND_PASS_BRIEF.md`, status report `review/second_pass/STATUS_REPORT.md`, format `docs/SECOND_PASS_REPORT.md`). It is a staged pass in which the readers were sent to the pages through the `[?]` marks and the sieve, in page batches.
- **Input:** supplied text in two files (pp. 2–567) and 27 pictures; Kannada book made (`9658cf178`, 15:20, 564 pages).
- **Sieve (S0–S1, commit `4fd9beba8`, 15:20):** `sieve.tsv` has one row per page (567 rows: pages 0 and 551 are the two header/overflow rows; the columns are in_kannada, ref_en_only, num_en_only, quote_not_found, q_marks, sic, remarks, gloss, other_script_en, other_script_kn_page) and `sieve_segments.tsv` (570 rows) with the reference and number lists per segment. Column totals checked now: ref_en_only 587, num_en_only 316, quote_not_found 232, q_marks 341, sic 75, remarks 377, gloss 245, other_script_en 438, other_script_kn_page 111; 2 pages are marked "NO" in the Kannada (page 0 and page 1).
- **`[?]` inventory and strip (S2/S3, same commit):** 1,939 `[?]` in `qmarks.tsv` (before the strip). `qmark_strip.py 7 --write`: BLOCK 163 marks removed from 96 Sanskrit-block lines (derived data) and BARE 13 (176 in total). The same session also ran the `recheck_numbers.py 7` dry run (39 unambiguous reference corrections in `review/recheck/numbers_candidates.tsv`, **not applied**) and a `refs_apply.py 7` preview (TODO.md).
- **Mark-only (qmarks) reading, 12 reader batches, 15:31–17:15** (`batches.tsv`, one reader R1 per batch, edits files in `review/second_pass/edits/`, 30 files; each batch commit followed by a "batch record" commit and a Vol 8 `qmarks.tsv` regeneration):

| Batch | Pages | Marks (seen / removed / kept) | Findings | Applied | Kept | Tokens |
|---|---|---|---|---|---|---|
| 1 | 1–75 | 150 / 98 / 52 | 146 | 94 | 52 | 243k |
| 2 | 76–145 | 150 / 102 / 48 | 142 | 94 | 48 | 239k |
| 3 | 145–213 | 150 / 139 / 11 | 155 | 147 | 8 | 270k |
| 4 | 215–291 | 150 / 114 / 36 | 193 | 157 | 36 | 357k |
| 5 | 292–342 | 150 / 132 / 18–21 | 164 | 145 | 19 | 325k |
| 6 | 343–385 | 150 / 134 / 16 | 123 | 107 | 16 | 262k |
| 7 | 387–430 | 150 / 126 / 24 | 129 | 105 | 24 | 265k |
| 8 | 431–463 | 150 / 137 / 13 | 112 | 99 | 13 | 250k |
| 9 | 464–503 | 150 / 135 / 15 | 135 | 120 | 15 | 310k |
| 10 | 505–537 | 150 / 140 / 11 | 100 | 90 | 10 | 241k |
| 11 | 538–562 | 150 / 145 / 5 | 143 | 139 | 4 | 248k |
| 12 | 563–567 | 91 / 20 / 71 | 80 | 20 | 60 | 136k |

  Totals: pages read 564; findings 1,628 (checked now: 1,628 rows in `findings.tsv`), **applied 1,312, kept/not applied 316; edits ok 1,321, failed 0**; reader tokens 3,146k (sum checked now), **5.6k per page**. Findings by kind: Q1 637 (all applied), Q2 790 (474 applied, 316 kept), S3 201 (all applied). Batch 12 (pp. 563–567) saw 91 marks, removed 20, kept 71 (51 are in the closing progress note, never edited by hand). Removed marks add up to 1,422 (checked now), which with the 176 stripped and the 341 left accounts for 1,939.
- **Method rules in force that day:** the numbers come from the supplied Kannada (its numerals are correct; a number the English has and the print has not is removed); an impossible printed number is applied as printed and listed in `open.tsv`; **no question lists for the editor** (`questions.tsv` stays empty; a Kannada misprint where the English has the real form: English kept, row in `kn_misprints.tsv`; any other doubt: English kept, row in `decided_by_default.tsv`; omissions not added); the **Sanskrit lines (Saṃhitā, Pada, Sāyaṇa blocks) are derived data and were not hand-edited**, readers never type Devanagari or IAST, only the exact-once `sp_apply.py` edits were used; Wikisource text never edited. Tools: `qmark_strip.py`, `sp_apply.py` (batch edits, exact-once, logged), `sp_report.py` (status report), `sp_sanskrit.py`, readers following `SECOND_PASS_BRIEF.md`; every English repair is logged under "second pass" in `review/repair_log.md` (15 batch headings, e.g. `m12-161` … `m1-11_282-361`, 1,404 lines in the log).
- 20 Pratipadārtha words corrected in the Kannada (`data/source_fixes.tsv`, 20 rows checked now); 3 GLOSS markers restored (commit `2ab0f8df0`, 17:16). Result: **341 marks left** (282 Latin, 40 in our remarks, 18 number, 1 Devanagari); checked now, the English has 340 `[?]` tokens on 251 lines.
- Records (checked now): `kn_misprints.tsv` 70 rows (71 lines with the header), `decided_by_default.tsv` 250 rows (251 lines), `open.tsv` 6 rows (7 lines with the header), `questions.tsv` empty (header only), `qmarks.tsv` 341 rows. The 6 open rows, all "applied as printed": p. 232 Pā. 3-685; p. 257 Pā. Sū. 6-1-49; p. 447 Ṛ. Saṃ. 5-45-55 (sūkta 5-45 has 11 Ṛks); p. 465 Ṛ. Saṃ. 18-39-12 (no Maṇḍala 18); p. 549 Pā. Sū. 8-2-72 and p. 547 8-2-27; p. 558 Ṛ. Saṃ. 6-103 (not of the form M-S-R).
- The STATUS_REPORT still says "Stage: S2 reading in page batches" and "Next: the next page batch; then S3 totals, S4 coverage, S5 pictures, S6 records": those later stages were not recorded as run.
- Preface cost `review/preface_cost.md`: front matter $0.118; p. iii from scan $0.013 (Nov 28).

### 2.6 Nov 28 — print line and front matter
Kannada review PDF with the printed contents page; Pīṭhike in Kannada (`kn_front.py`); the user's preface scans (`7d1996c5b`): printed p. iii was found missing in the supplied text and added in Kannada and English from the scan (two agreeing readings, `tools/rv/en_page.py`), page mark v set; English contents section written and Preface placed at the top.

## 3. The tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading the scan (Oct) | the shared page viewers of the legacy workflow (no `archive/vol7` exists) |
| Reference check against a printed edition | `publish/tools/ref_check/ref_check.py` (Müller) |
| User numeral files | `numeral_match.py`, `numeral_apply.py`, `numeral_exact.py`, `numeral_pageset.py`, `numeral_pairs`, `numeral_align_all.py`, `numeral_apply_different.py`, `numeral_drop_q_same.py`, `numeral_sweep_english.py` (`publish/tools/ref_check/`) |
| Accents | `accent_volume.py` |
| Second pass (Nov 27) | `tools/rv/qmark_strip.py`, sieve scripts (`sieve.tsv`, `sieve_segments.tsv`), readers following `tools/rv/SECOND_PASS_BRIEF.md`, `sp_apply.py`, `sp_report.py`, `sp_sanskrit.py` |
| Others | `refs_apply.py`, `gloss_marker.py`, `recheck.py`, `recheck_numbers.py` (39 unambiguous reference corrections listed, **not applied**), `pratipada_check.py` |
| Print | `publish/build_vol45.py`, `vol67_clean.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | model viewing scan pages | whole volume | `[?]` on 1,939 places later |
| 2. Reference text | Müller's edition | references | 2 `[?]` fixed, Ni. 12-39 |
| 3. User's numeral files | alignment + user's rulings, Nov 4 | all references, not only `[?]` | roughly 1,200 tokens set or confirmed (403 + 229 + 291 dropped + exact matches) |
| 4. Accents | accented Maṇḍala 1 reference | 250 Saṃhitā lines | spelling unchanged |
| 5. Second pass, Nov 27 (sieve of 567 pages, `[?]` strip, 12 reader batches) | Sonnet readers (R1), supplied Kannada as base | pp. 1–567, 564 pages read, driven by the `[?]` marks and the sieve counts (the records do not say that every line of every page was compared) | 1,628 findings, 1,312 applied (Q1 637, Q2 474, S3 201), 316 kept; `[?]` 1,939 → 341; 70 Kannada misprints and 250 settled-by-default places listed; 6 open rows |
| 6. Print rule reviews | user, Nov 25–29 | layout | shared step |

Not recorded as run (STATUS_REPORT part 7): S3 totals, S4 coverage, S5 pictures, S6 records of the second pass. Not done: a reading proved to cover unmarked wrong numbers on every page; `recheck_numbers.py 7 --write`; sample check of the Q2 removals (the readers also changed some unmarked numerals of the same citation); NOTE conversion (skipped by the user); bhāṣya English; remark clean-up (dry run of Nov 26: 88 lines); scan check.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 8 | plain .docx/.pdf | 587 |
| Oct 8 | designed print PDF | 982 |
| Nov 28 06:30 | English review PDF (BUILD_STATUS) | 982 |
| Nov 28 06:30 | Kannada review PDF | 518 |

`BUILD_STATUS.md` records for the English PDF `[?]` 3,090, "original p. N" 567 and no REVIEW COPY footer; the figure 3,090 does not match the 251 lines with `[?]` in the .md now, so the PDF row seems to predate the Nov 27 pass or counts differently — not reconciled.

## 6. Where Vol 7 stands (Nov 29 2026)

Checked now: English has 251 lines with `[?]`, 51 with `[sic]`, 248 with GLOSS. Second-pass records (Nov 27, checked now): `open.tsv` 6 rows applied as printed (pp. 232, 257, 447, 465, 547/549, 558; section 2.5); `kn_misprints.tsv` 70 rows and `decided_by_default.tsv` 250 rows, English kept in both (no list is handed to the user); `questions.tsv` empty; 341 marks left, 340 `[?]` tokens in the English now. Open: p. 198 `व्यत्ययेन मध्यमः [?]`; p. 413 missing from the scan; 39 unambiguous reference corrections unapplied; 192 DIFFERENT file rows and 261 doubtful numerals on the Nov 18 list; no `volcfg.json` (so `batch.py audit 7` does not run); no final copy while GLOSS markers remain.

## 7. Lessons specific to Vol 7

1. The user's numeral file is machine OCR that the user treats as correct; it loses separators (`7-4-79` → `7-479`): pair by reading order + context + digits, review a preview before applying (NUMERAL_FILE_LESSONS).
2. Pairing by the page pool alone created junk (33 + 8 pairings reverted).
3. A `[?]` on a value that already equals the file stays forever unless every numeral is compared.
4. The Nov 27 second pass was cheap (5.6k tokens a page, 3,146k in all, one afternoon) and cleared 1,422 of the 1,763 marks left after the strip; what it cannot show is how many unmarked wrong numbers remain (the sieve lists 316 numbers and 587 references present only in the English; their fate is not recorded).
5. A second pass needs its own records to be found later: this report first denied the pass because STATUS.md and TODO.md still described the volume as "reopened for pilots" while the pass lay in `review/second_pass/`; read that folder first.

## 8. Sources used

`vol7/STATUS.md`, `TODO.md`, `numerals/README.md`, `review/repair_log.md` (1,404 lines), `review/second_pass/*`, `review/kn_gaps.md`, `review/preface_cost.md`; `docs/HISTORY.md`, `LESSONS.md`, `REQUIREMENTS.md`; `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md`, `publish/BUILD_STATUS.md`; git log of `vol7` and old paths.

*Caveats.* STATUS.md and TODO.md of Vol 7 still describe the volume mainly as reopened for pilots; the second pass is documented in `review/second_pass/` (STATUS_REPORT.md of Nov 27, stage line "S2 reading in page batches"). Disagreements among the records: STATUS_REPORT says 70 misprints and 250 places, my first count of lines gave 71 and 251 (header lines); batch 3 shows 147 applied but 141 edits ok, batch 7 shows 105 applied but 116 edits ok; batch 5 note says "18-21 kept", the table 19; kept marks by batch notes sum to 320 against 316 kept findings; marks seen in the batch notes (1,741) differ from the 1,763 left after the strip. The translation's cost and number of sessions are not recorded; commit counts are from `git log` (approximate for the translation phase); the 982-page figure of Oct 8 is from HISTORY. No PDF was opened or rebuilt.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol7/`, `vol7/review/`, `archive/vol7/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol7/contents_en.json` | 2026-11-28 | Contents scans for Vols 21–25, 27; contents data in progress (Vols 5–7 English drafts) |
| `vol7/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol7/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol7/review/glosses_left.tsv` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol7/review/kn_full_notes.md` | 2026-11-27 | Vol 7: supplied text (2 files), figures, Kannada book pp. 2-567 (S0-S1) |
| `vol7/review/page_iii/` | 2026-11-28 | Preface pages from the user's scans: Vol 17 p. ii and Vol 7 p. iii added in Kannada and English (two agreeing readings; tools/rv/en_page.py) |
| `vol7/review/pratipada_check_source.tsv` | 2026-11-27 | Vol 7 second pass S2-S3: sieve, qmarks (1,939), strip (BLOCK 163, BARE 13), record files |
| `vol7/review/preface_kn.md` | 2026-11-28 | Pīṭhike added: English+Kannada for Vols 12, 14, 15 (api_front.py); Kannada for Vols 2, 7, 8, 9, 25 (new tools/rv/kn_front.py) |
| `vol7/review/qmark_strip_removed.tsv` | 2026-11-27 | Vol 7 second pass S2-S3: sieve, qmarks (1,939), strip (BLOCK 163, BARE 13), record files |
| `vol7/review/refs_applied.tsv` | 2026-11-18 | Vol 7: reference names made uniform by the one list (refs_apply: en deva 122, en latin 720, en latin-twin 28) |
