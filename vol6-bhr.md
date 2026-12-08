# Volume 6 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol6/` (STATUS, README, `vol6_state.md`, `vol6_runbook.md`, `parts/`, `review/`, `review/second_pass/`), `archive/vol6/`, `docs/HISTORY.md`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md`, `docs/ERROR_KINDS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol6/`, `archive/vol6/`, the old root paths and `publish/*vol6*` (449 commits, Oct 6 – Nov 28; read with `git log --reverse`). Dates and counts are those of the records; "checked now" marks a figure I measured by a command today. Where a record is missing it says so.*

## 0. What Volume 6 is

The sixth volume of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā (Sāyaṇa's bhāṣya + H. P. Venkata Rao's Kannada commentary): **Maṇḍala 1, Sūktas 62–80, the Fifth Adhyāya of the First Aṣṭaka**, 185 Ṛks (`review/second_pass/ws_coverage.tsv`), printed pp. 1–620. Sūktas 65–70 are *dvaipada* (Ṛks counted by printed units). Legacy volume: translated from page scans in Oct 2026.

| File | What it is |
|---|---|
| `vol6/Rigveda_Samhita_Vol6_English_Translation.md` | the English, main file (14,902 lines, 2.28 MB, checked now) |
| `vol6/Rigveda_Samhita_Vol6_Kannada_Text.md` | the Kannada book made by script from the supplied machine-read text (618 page marks, pp. 2–619) |
| `vol6/html/rig_6_1.md`, `rig_6_1_0.md`, `rig_6_2.md`, `rig_6_3.md`, `html/figures/` | the supplied text (pp. 2–81, 82, 83–382, 383–619) and its 60 pictures |
| `vol6/review/vol6_full.pdf`, `vol6_full_Kan.pdf`, `Vol6_pictures.pdf` | English review PDF (988 pp.), Kannada review PDF (553 pp.), contact sheet |
| `vol6/review/second_pass/`, `review/repair_log.md`, `data/source_fixes.tsv` | second-pass records, every English repair, edits of the supplied Kannada |
| `vol6/scans/` (not in git since Nov 8), `parts/`, `contents*.json`, `frontmatter_en.json`, `pubcfg.json` | scans, worker state files, front-matter data |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Translation from the old scan | Oct 6 10:31 – Oct 7 14:32 | 221 commits of about 3 printed pages each; Sūktas 62–80 |
| 2. First builds | Oct 7–8 | plain .docx/.pdf (576 pp.); designed print PDF (990 pp.) with Vol 7 |
| 3. Review worklist | Oct 17 | `[?]` of the volume enter the one reviewer worklist |
| 4. Numeral / `[?]` / accent pass on the better scan | Oct 30 | 112 commits in one day by workers `w6a`–`w6d`; doubts pages for the user |
| 5. Housekeeping | Nov 3–19 | rebuilt files, scans purged, scripts to `archive/`, glosses marked, reference names unified |
| 6. Supplied machine-read text | Nov 19 | whole volume, pp. 2–619, delivered in four files |
| 7. Second pass | Nov 24 | all 618 pages read against the Kannada: 1,188 findings, 871 applied |
| 8. Print builds, contents, preface | Nov 24–28 | review PDF 988 pp.; Kannada book 553 pp.; English contents and Preface placed |

## 2. Chronology

### 2.1 Before Oct 6 — set-up
The repo's Vol 6 history starts with `d73d54440` (Oct 6 10:31): source, page offset (printed = PDF − 18 in the old scan `Rig_Vol6.pdf`, 638 PDF pages), the contents of Sūktas 62–80 and the abbreviation key. Nothing earlier exists for this volume; who decided what before is not in the record.

### 2.2 Oct 6–7 — translation from scans
- **Method** (`docs/LEGACY_SCAN_WORKFLOW.md`, `docs/HISTORY.md`): one session viewed the rendered scan page by page and appended English + three-layer Sanskrit to the append-only output file with a single trailing progress note; "batches of 3 pages, view each page, commit and push each batch, strip only the trailing progress note". Each commit message names the Ṛk and the printed pages ("Rik 66.3 close, Rik 66.4 begun (printed pp. 191–193)").
- **Pace** (counted from `git log`): 74 commits on Oct 6 (10:31–15:49: Sūktas 62–66 complete, printed pp. 1–203) and 147 on Oct 7 (06:44–14:32: Sūktas 67–80). Sūkta 73 was finished by 09:14 and Sūkta 80 and the Fifth Adhyāya colophon by 14:32 (`73471597c`, "Vol 6 complete … pp. 617–620").
- **Costs:** not recorded for this phase (no `parts/batch_costs.md` entry; the only line in that file is a $0.164 front-matter request of later date).
- **Lesson noted in HISTORY:** a Special Topics passage that runs across a page break is split where the print splits it.

### 2.3 Oct 7–17 — first builds (the worklist date is inferred)
- Oct 7 14:42: plain `.docx` and `.pdf` built at the repo root (576 pp.; Devanagari count 206,558, matching the .md — HISTORY).
- Oct 8: designed print PDF with Vol 7 (`publish/build_vol45.py 6 full`, cleaner `publish/vol67_clean.py`, cover from scan p. 1, `publish/voice.py` for first-person remarks): **990 pp.** (HISTORY); Rik counts verified per Sūkta.
- The reviewer worklist `publish/review/All_volumes_review_worklist.xlsx` (every `[?]` of every volume, made by `publish/review_all.py`) includes Vol 6 (HISTORY; the date is not stated, the Vol 1 report puts the worklist on Oct 17). No Vol 6 row of an outside reviewer is recorded.

### 2.4 Oct 30 — the numeral / `[?]` / accent pass on the better scan
- The user uploaded a better scan in six parts (639 PDF pages; printed = PDF − 19). `vol6_state.md` (Oct 30) set up the folder as a copy of the Vol 5 layout; the draft `vol6_runbook.md` (not "agreed" in the file) says: fix numerals, `[?]` words and clear errors only, add Saṃhitā accents "as printed" for every Ṛk, view only flagged lines, no OCR for readings, build **doubts pages** (crops) for what a worker cannot settle.
- **Workers** (branches `claude/pass2-vol6-a`, `-b`, state files `parts/w6a…w6d_state.md`): `w6a` printed pp. 1–281 (Sūktas 62–70), `w6b` pp. 282–620 (Sūktas 71–80), run in parallel on one day (commits 05:07–12:35). Both marked "RANGE DONE". The accent step was partial: for `w6b`, only Ṛk 80.1 was re-checked at 450 dpi; Ṛks 79.3, 79.5, 79.6, 80.2 stayed `[accent ?]`.
- **Edits logged** in `archive/vol6/review/edits_w6a.txt` (380 lines), `edits_w6b.txt` (746 lines); running-head Varga numbers, Nirukta/Uṇādi/Pāṇini numerals, bhāṣya re-reads (e.g. a dropped clause restored at p. 329).
- **User's readings:** doubts pages were consolidated (`consolidate_doubts_v6.py`) and the user's 20 readings recorded (`e48ddec64`, `archive/vol6/review/user_readings_all_doubts.txt`); `w6c` applied 18 of 19 rows (not applied: `618_d35`, TS list mismatch; `0ba7635d8`).
- **`w6d`:** a master list of **186 numeral marks** on 97 pages (`numerals_todo_w6d.json`) with crop bands for the user to read. No record shows that the user's answers to this list were applied (the user's later numeral lists for Vols 7–10 start Nov 4; none exists for Vol 6).
- Oct 30 16:00: .docx, plain pdf and print pdf rebuilt.

### 2.5 Nov 3–19 — housekeeping and the supplied text
- Nov 3: files moved into `vol6/`; Nov 8: scan PDFs removed from the tree and purged from history (originals held by the user); Nov 13: built Word/HTML/PDF files removed from the volume folders and the scan-period scripts and edit lists moved to `archive/vol6/` (27 scripts: `view.py`, `apply.py`, `doubts_v6.py`, `lines_w6a/b.py`, `build_verify_v6.py`, `make_artifact_v6.py` …).
- Nov 17–18: **glosses** of quoted Ṛks replaced by the marker `**GLOSS**` (48 + 65 + 67 labelled glosses by `tools/rv/gloss_marker.py 6`; 115 markers, removed text in `review/glosses_removed.tsv` (116 rows), 17 left in `glosses_left.tsv`). Nov 18: `tools/rv/refs_apply.py` made reference names uniform (en deva 112, en latin 474, twin 55; 883 rows in `review/refs_applied.tsv`).
- **Nov 19:** the user supplied the machine-read text. Files 2–3 (pp. 83–619), then file 1 (pp. 2–81); p. 82 was in none and came as its own file (`rig_6_1_0.md`); the text of the volume is complete, pp. 2–619; 60 pictures moved to `html/figures/` by `tools/rv/extract_figures.py`.

### 2.6 Nov 24 — the second pass (the whole day)
Prompt `docs/prompts/second_pass/VOL6.md`, method `tools/rv/SECOND_PASS_BRIEF.md`; report `review/second_pass/STATUS_REPORT.md`.
- **S0 sieve** (`sieve.md`, scripts only): 609 supplied pages found, nine without their own running head (8, 66, 216, 374, 396, 458, 476, 559, 571); `recheck.py 6`: `[?]` 565 on 251 pages, 191 differing Devanagari quotations, 1,102 references only in the English; `recheck_numbers.py 6`: 32 proposals, 1,070 manual; one Devanagari letter inside a Latin word (p. 342) to repair. Inventory of marks: `[?]` 568, `[sic]` 49, GLOSS 115, "as read" 738, "as printed" 640.
- **S1:** the Kannada book made from the supplied text (`prose_kn.py … --rk-from 2 --vol 6`; the tool was given the `--vol` option because its header said "Volume 1").
- **S2 reading:** a pilot on pp. 300–309 (248k tokens), then 21 batches of about 30 pages by fresh Sonnet readers, one at a time (09:33–15:49). Totals from the report: **618 pages, 1,188 findings, 871 applied (878 edits, none failed), 317 kept/not applied; 5.30 M reader tokens, 8.6k per page.** Per batch 35–100 findings; largest class S2 (sūtra numbers the English had and the print lacks: 305), H29 (Kannada misprints silently corrected by the English: 280), S1 (177), S7 (Sanskrit quotations: 158), S14 (sense: 93).
- **Rules that changed during the day** (user): numbers always from the supplied Kannada ("its numerals are correct"; about 300 sūtra numbers removed; impossible numbers such as p. 370 `18-18-8`, p. 451 Pā. 9-2-2 applied as printed and listed in `open.tsv`, 28 rows); the question list (314 rows, 260 of them "Kannada misprint, English right") could not be reviewed by the user and led on Nov 25 to the rule "no question lists" — afterwards the rows were classed by rule into `kn_misprints.tsv` (261 lines) and `decided_by_default.tsv` (55 lines), `questions.tsv` empty (`a0add3c67`, LESSONS 182). Readers also hand-edited derived Sanskrit (dozens of edits); the rule "Sanskrit lines are derived data" came afterwards (LESSONS 183).
- **S3–S6:** before/after table; Wikisource coverage 185 Ṛks, none missing or twice; contact sheet of the 60 pictures (56 verse/quotation pictures, 4 others; picture 2 a person in royal dress with a sword; picture 60, p. 619, the goddess Durgā). Reference names re-applied (`refs_apply 6`: 52 places).
- **Open items recorded** (STATUS_REPORT part 4): English page boundaries shifted by about a paragraph against the Kannada at pp. 72/73, 141/142, 232–235, 256/257, 315/316, 324/325, 471/472, 480/481, 570/571; no `### Page 259` in the English (p. 258 covers 258–259); blocks not read with `[?]` numerals on pp. 268, 280, 284, 293; a stale note about "volume 2" on p. 458; p. 8 and 66 absent from the supplied page list.
- One edit in the Kannada source: p. 300 (`data/source_fixes.tsv`).

### 2.7 Nov 24–28 — print build and front matter
- Nov 24 16:05: `build_vol45.py 6 full` rebuilt the print PDF from the second-pass English: **988 pages** (`b742f4c74`).
- Nov 25–28: review PDFs moved to `vol6/review/`; Nov 28: Kannada review PDF with the printed contents page (553 pp.); English+Kannada Pīṭhike (`tools/rv/en_front.py`); page mark ii restored in the Pīṭhike; English contents section written into the .md; Preface moved to the top (no text changed; contents re-placed after it, checked against the data).

## 3. The tooling, by purpose

| Purpose | Tools (where) |
|---|---|
| Reading the scans (Oct 30) | `archive/vol6/tools/view.py`, `lines_w6a.py`, `lines_w6b.py`, `pcrop_w6a.py`, `crop_w6b.py`, `stack_w6b.py`, `heads_w6b.py`, `thumb_w6a.py`, `cfg.py` (page map) |
| Applying readings | `apply.py` (exact-unique, all-or-nothing), `apply_edits_v6.py`, `apply_w6b.py`, `ledit_w6a.py`, `multi_w6a.py`, `qctx.py`, `pass_log.py` |
| Doubts pages for the user | `doubts_v6.py`, `tb2page_w6b.py`, `consolidate_doubts_v6.py`, `build_verify_v6.py`, `make_artifact_v6.py` (check pages dropped on Oct 30) |
| Accents | `acc69_w6a.py`, `setverse_w6b.py`; accents of Ṛks as printed |
| Supplied text and Kannada book | `tools/rv/html_pages.py`, `prose_kn.py`, `extract_figures.py`, `figures_sheet.py` |
| Second pass | `recheck.py`, `recheck_numbers.py`, `sp_apply.py`, `sp_report.py`, `sp_sanskrit.py`, `refs_apply.py`, `gloss_marker.py` |
| Print | `publish/build_vol45.py`, `publish/vol67_clean.py`, `publish/voice.py`, `publish/build_all.py`, `printfix.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | a model viewing each scan page, `[?]` for doubt | whole volume | the draft with 568 `[?]` before the second pass |
| 2. Numeral/accent pass | workers on the better scan + user's doubts-page readings | numerals, words, Saṃhitā accents | edit logs 1,126 lines; 18 user readings applied |
| 3. Reference names | `refs_apply.py` (Nov 18, Nov 24) | names before numbers | 641 + 52 places |
| 4. Second pass | Sonnet readers R1/R3/R6, Kannada vs English, 618 pages | prose, numbers, names, sense | 871 findings applied |
| 5. The user's reading of review PDFs | print-rule reviews Nov 25–29 | layout | rules A4 (see `PUBLICATION_TODO.md`) |

Not done for Vol 6: the user's reading of the 186 numeral marks (no applied record), a check against the print (scans are not in the repo, rule R7), the bhāṣya English, `[?]` → NOTE conversion, accents beyond what the Oct 30 pass did.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 7 | plain .docx/.pdf | 576 |
| Oct 8 | first designed print PDF (HISTORY) | 990 |
| Oct 30, Nov 3 | rebuilt after the numeral pass / repo rebuild | page counts not in the commit messages |
| Nov 24 | rebuilt from the second-pass English | 988 |
| Nov 28 06:30 | `publish/BUILD_STATUS.md` rows: English 988 pp.; Kannada 553 pp. | 988 / 553 |

The `BUILD_STATUS.md` row for the English PDF reports `[?]` 472, `[sic]` 77, GLOSS 132, "original p. N" 631 and `REVIEW COPY` on 0 pages: the PDF predates the clean-up that removed remarks and added the footer (`cleanup_remarks.py 6`: dry-run of Nov 26 = 467 remark lines, not written). No final copy exists.

## 6. Where Vol 6 stands (Nov 29 2026)

- `STATUS.md` still says "Translated; file closed". Checked now: the English has 368 lines with `[?]`, 38 with `[sic]`, 115 with `GLOSS` (marker kept: no final copy while a marker remains, D9).
- Open: nine page-boundary shifts and the stale p. 458 note; blocks with `[?]` numerals on pp. 268, 280, 284, 293; the `open.tsv` impossible numbers; 55 + 261 rows of default/misprint decisions for a later scholar sample; page marks for pp. 559 and 571 (real gaps in the supplied text) and 2 stale marks (T26 in `PUBLICATION_TODO.md`); bhāṣya English (K4.3/F49) needs the user's decision.
- Not done: remark clean-up (`cleanup_remarks.py 6 all --write`), Sanskrit layers from Wikisource, the user's 186 numeral marks.

## 7. Lessons specific to Vol 6

1. A question list of 314 rows, 260 of them "English right, Kannada misprint", cost a reading round and the user's patience; settle by rule (LESSONS 182).
2. Readers must not hand-edit derived Sanskrit (LESSONS 183).
3. "Take the Kannada as true" produced impossible numbers (`18-18-8`, Pā. 9-2-2): apply and list (LESSONS 186).
4. Measured cost of the second pass: 8.6k tokens a page for Vol 6 (Vol 1: 9.5k; REQUIREMENTS L7).
5. The old Oct 30 doubts-page method (crops for the user) did not scale: the user's replies were 20 readings; the supplied text of Nov 19 later settled the numerals.

## 8. Sources used

`vol6/STATUS.md`, `README.md`, `vol6_state.md`, `vol6_runbook.md`, `vol6_pass_log.md`, `parts/*.md`, `review/second_pass/STATUS_REPORT.md`, `sieve.md`, `review/repair_log.md`, `archive/vol6/*`; `docs/HISTORY.md`, `LESSONS.md`, `REQUIREMENTS.md` (L, M5a), `ERROR_KINDS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; the git log of `vol6`, `archive/vol6`, `publish` (hashes quoted).

*Caveats.* Nothing exists for the time before Oct 6 10:31; token costs of the translation phase are not recorded; the first designed PDF page count (990) comes from HISTORY, not from a commit message. The Nov 28 BUILD_STATUS counts are quoted as recorded; I did not rebuild or open any PDF.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol6/`, `vol6/review/`, `archive/vol6/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol6/contents_en.json` | 2026-11-28 | Contents scans for Vols 21–25, 27; contents data in progress (Vols 5–7 English drafts) |
| `vol6/review/doubts_p240-261.json` | 2026-10-30 | w6a: Sūkta 69 and Ṛk 70.1 (pp. 240–261): Saṃhitā accents, numerals from the print, doubts page |
| `vol6/review/doubts_p262-281.json` | 2026-10-30 | w6a: Sūkta 70 (pp. 262–281): Saṃhitā accents, numerals from the print, doubts page |
| `vol6/review/doubts_w6a_p1-12.json` | 2026-10-30 | w6a: Sūkta 62 pp. 1–12 (Ṛks 62.1–62.2, 62.3 Saṃhitā) from the print |
| `vol6/review/doubts_w6a_p122-153.json` | 2026-10-30 | w6a: Sūkta 64 Ṛks 8–15 (pp. 122–153) from the print |
| `vol6/review/doubts_w6a_p13-20.json` | 2026-10-30 | w6a: Sūkta 62 pp. 13–20 (Ṛk 62.3) from the print |
| `vol6/review/doubts_w6a_p154-179.json` | 2026-10-30 | w6a: Sūkta 65 Ṛks 65.1–65.5 (pp. 154–179) from the print |
| `vol6/review/doubts_w6a_p179-203.json` | 2026-10-30 | w6a: Sūkta 66 Ṛks 66.1–66.5 (pp. 179–203) from the print |
| `vol6/review/doubts_w6a_p203-221.json` | 2026-10-30 | w6a: Sūkta 67 Ṛks 1–5 (pp. 203–221) from the print |
| `vol6/review/doubts_w6a_p21-30.json` | 2026-10-30 | w6a: Sūkta 62 pp. 21–30 (Ṛks 62.4–62.5) from the print |
| `vol6/review/doubts_w6a_p222-239.json` | 2026-10-30 | w6a: Sūkta 68 Ṛks 1–5 (pp. 222–239) from the print |
| `vol6/review/doubts_w6a_p31-60.json` | 2026-10-30 | w6a: Sūkta 62 Ṛks 62.6–62.13 (pp. 31–60) from the print |
| `vol6/review/doubts_w6a_p61-90.json` | 2026-10-30 | w6a: Sūkta 63 Ṛks 63.1–63.8 (pp. 61–90) from the print |
| `vol6/review/doubts_w6a_p91-122.json` | 2026-10-30 | w6a: Sūkta 63 Ṛk 9 and Sūkta 64 Ṛks 1–7 (pp. 91–122) from the print |
| `vol6/review/doubts_w6b_p282-297.json` | 2026-10-30 | w6b: Sūkta 71 pp. 282–297 from the print; check page and doubts page |
| `vol6/review/doubts_w6b_p297-308.json` | 2026-10-30 | w6b: Sūkta 71 pp. 297–308 from the print (Ṛks 71.4–71.5); check page and doubts page |
| `vol6/review/doubts_w6b_p309-313.json` | 2026-10-30 | w6b: Sūkta 71 pp. 309–313 from the print (Rik 71.6); check page and doubts page |
| `vol6/review/doubts_w6b_p314-332.json` | 2026-10-30 | w6b: Sūkta 71 Ṛks 71.7–71.10 (pp. 314–332) from the print; check page and doubts page |
| `vol6/review/doubts_w6b_p333-351.json` | 2026-10-30 | w6b: Sūkta 72 Ṛks 72.1–72.4 (pp. 333–351) from the print; check page and doubts page |
| `vol6/review/doubts_w6b_p352-381.json` | 2026-10-30 | w6b: Sūkta 72 Ṛks 72.5–72.10 (pp. 352–381) from the print; check and doubts pages |
| `vol6/review/doubts_w6b_p382-395.json` | 2026-10-30 | w6b: Sūkta 73 Ṛks 1–3 (pp. 382–395) from the print; doubts page p382-395 |
| `vol6/review/doubts_w6b_p396-425.json` | 2026-10-30 | w6b: Sūkta 73 Ṛks 9–10 (pp. 418–425) from the print; doubts page p396-425 |
| `vol6/review/doubts_w6b_p426-454.json` | 2026-10-30 | w6b: Sūkta 74 (pp. 426–454) from the print; doubts page p426-454 |
| `vol6/review/doubts_w6b_p454-486.json` | 2026-10-30 | w6b: Sūkta 76 (pp. 467–486) from the print; doubts page p454-486 |
| `vol6/review/doubts_w6b_p487-507.json` | 2026-10-30 | w6b: Sūkta 77 (pp. 487–507) from the print; doubts page p487-507 |
| `vol6/review/doubts_w6b_p507-521.json` | 2026-10-30 | w6b: Sūkta 78 (pp. 507–521): accents, references, heads from the print; doubts page |
| `vol6/review/doubts_w6b_p522-570.json` | 2026-10-30 | Vol6 w6b: p.555 Un. number, doubts json, state |
| `vol6/review/doubts_w6b_p571-620.json` | 2026-10-30 | Vol6 w6b: 80.1 accent re-check, doubts json p571-620 |
| `vol6/review/extra_verify_w6b_p352-381.json` | 2026-10-30 | w6b: supplementary check page for the 19 unplaced edits of pp. 352–381 |
| `vol6/review/numerals_w6d_p277-510.json` | 2026-10-30 | Vol 6 w6d: bands for all 186 numeral marks (user reads the digits) |
| `vol6/review/numerals_w6d_p5-277.json` | 2026-10-30 | Vol 6 w6d: bands for all 186 numeral marks (user reads the digits) |
| `vol6/review/numerals_w6d_p510-537.json` | 2026-10-30 | Vol 6 w6d: bands for all 186 numeral marks (user reads the digits) |
| `vol6/review/numerals_w6d_p537-618.json` | 2026-10-30 | Vol 6 w6d: bands for all 186 numeral marks (user reads the digits) |
| `vol6/review/preface_cost.md` | 2026-11-28 | Pīṭhike: English+Kannada for Vols 3-6 (new tools/rv/en_front.py), Kannada for Vol 10, Vol 1 heading; PUBLICATION_TODO |
