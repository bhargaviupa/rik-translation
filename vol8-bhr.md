# Volume 8 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol8/` (STATUS, TODO, `numerals/README.md`, `contents_src/NOTES.md`, `review/`, `review/second_pass/`, `review/kn_gaps.md`), `docs/HISTORY.md`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md`, `publish/tools/numeral_pass/METHOD.md`, `publish/tools/ref_check/NUMERAL_FILE_LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol8/`, the old root paths and `publish/*vol8*` (386 commits, Oct 8 – Nov 28). There is no `archive/vol8/`. "Checked now" marks a figure I measured today.*

## 0. What Volume 8 is

The eighth volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 95–112, the Seventh Adhyāya of the First Aṣṭaka**, with the editor's Kannada Pīṭhike (pp. i–ix). Printed pp. 1–832; Sūkta 112 has 25 Ṛks (pp. 722–832) and ends with the adhyāya colophon and closing verses. Sūkta starts (HISTORY): 95→1, 96→61, 97→110, 98→134, 99→157, 100→165, 101→265, 102→313, 103→356, 104→394, 105→440, 106→529, 107→561, 108→573, 109→620, 110→657, 111→701, 112→722. Legacy volume, translated from page scans in Oct 2026.

| File | What it is |
|---|---|
| `vol8/Rigveda_Samhita_Vol8_English_Translation.md` | the English (23,158 lines, 3.09 MB, checked now) |
| `vol8/Rigveda_Samhita_Vol8_Kannada_Text.md` | Kannada book made from the supplied text, pp. 2–832 (822 pages made; no page of its own: 161, 335, 361, 415, 416, 435, 507) |
| `vol8/html/rig_8_1.md` (pp. 2–380), `rig_8_2.md` (pp. 381–832), `html/figures/` | supplied machine-read text (delivered Nov 27) and 56 pictures |
| `vol8/numerals/` | the user's numeral file and the logs of its application |
| `vol8/contents_src/` | the user's scan of the printed contents (6 pages), its transcription and English |
| `vol8/review/vol8_full.pdf`, `vol8_full_Kan.pdf`, `second_pass/`, `repair_log.md` | review PDFs (1,365 and 711 pp.), records |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Translation from the scan | Oct 8 13:08 – Oct 9 16:14 | about 220 commits of about 4 printed pages; Pīṭhike and Sūktas 95–112 |
| 2. Designed print PDF | Oct 9 16:40 | cover from scan p. 1 |
| 3. Numeral second pass on the 600-ppi alternate scan | Oct 10–15 | Pīṭhike, Sūktas 95–97 fully; flagged pages of Sūktas 98–105 |
| 4. Accents and the user's numeral file | Nov 4 | accents on Saṃhitā blocks; 819 + 236 tokens set to the file's value |
| 5. Housekeeping | Nov 8–19 | scans purged, glosses, reference names, Nov 18 alignment |
| 6. Supplied text and `[?]` pass | Nov 27 | `[?]` 4,616 → 368, 26 reader batches, 5.04 M tokens |
| 7. Contents from the user's scan, Pīṭhike, Preface | Nov 28 | |

## 2. Chronology

### 2.1 Oct 8–9 — translation from the scan
- Source: `vol8/scans/Rig_Vol8.pdf`, 852 PDF pages; **printed = PDF − 20**. Set-up commit `3bf2fc45f` (Oct 8 13:08: "header and contents table"), then the Pīṭhike folios i–iii, iv–vi, vii–ix (13:10–13:13), then Sūkta 95 from 13:14. Method as for all legacy volumes (batches of 4 pages, view each page, commit and push, strip only the trailing progress note; helper `sec.py` window widened to 20,000 characters because the progress note grew — HISTORY). Branch `claude/modest-ptolemy-9efv8s`.
- Pace from `git log`: Sūktas 95–97 by 13:58 on Oct 8 (printed pp. 1–133; 49 commits that day); on Oct 9 (174 commits) Sūktas 98–112: Sūkta 100 at 03:28–03:48, Sūkta 104 at 05:19, 105 by 08:44, 106–109 by 09:12, 110 from 10:05, Sūkta 112 begun 10:31, and **"Vol 8 complete: Sūkta 112 and the Seventh Adhyāya (printed pp. 809–832, colophon)"** at 16:14 (`eb4e1fd94`).
- **Gap:** printed **p. 323 missing from the scan** (Sūkta 102, Ṛk 102.2/102.3; noted in the commit and in the file). A missing Devanagari layer of the bhāṣya tail of Ṛk 102.2 was added in a fix commit (`f6339c29e`).
- Costs not recorded for this phase.

### 2.2 Oct 9–15 — print PDF and the numeral second pass
- Oct 9 16:40: designed print PDF (`publish/build_vol45.py 8 full`, `vol67_clean.py` extended for Vol 8, cover from scan p. 1).
- **Why a numeral pass:** small Kannada numerals (Pāṇini, Uṇādi, Nirukta, Ṛk references) were the main error source of the scan period. The user supplied a clean 600-ppi alternate scan of the same edition (branch `alt-scan-vol8`, `Rig_Vol8_alt.pdf`, 853 pp.; alt PDF page = printed + 21).
- **Oct 10 05:00–07:48:** about 40 small commits "per reader" for the Pīṭhike (e.g. Nirukta reference corrected to 6-5, Ṛg reference 1-72-9, 2-27-1 confirmed, pages ii–viii numerals "per the reader's serial log"). The "reader" here is the user's own reading, recorded by the translator session.
- **Oct 10 09:06 and 10:46:** Sūkta 95 (pp. 2–61) and Sūktas 96–97 (pp. 62–133) re-read from the 600-ppi scan and corrected throughout; 11:04 the .docx, plain PDF, designed PDF and worklist rebuilt (METHOD.md: designed PDF 1,367 pp.; worklist: 5,744 flagged spots for Vol 8; Devanagari count 283,676 equals the .md).
- **Oct 10 15:13 – Oct 12 10:22:** flagged pages of Sūktas 98–99 (pp. 134–148), 99–101 (156–274), 101–103 (275–361), 103–105 (363–441), then Sūkta 104–105 (pp. 469–518, readers "W18" and "W20"); Oct 15 rebuild "after numeral wave 3".
- **Method** (`publish/tools/numeral_pass/METHOD.md`): read the page at 200 dpi in three strips, montage of all numerals at 600 dpi, decode each digit by the digit key (flat-footed "2" = 7, curled = 2), produce patches `{page, old, new, confidence}` against exact unique text, apply with `apply_patches.py` (unique per page section, one trailing progress note kept); parallel readers about 8 pages each, about 150k tokens each; where the print gives no sūtra number, remove the number the earlier draft had added from memory. OCR (Tesseract, Google Docs, Vision) was tried and dropped: digits read well, words badly.
- **State at the end:** METHOD.md "Not done: Sūktas 98–112 (printed pp. 134–832)" with "reader decided not to redo them now"; `STATUS.md` says "Numerals of Sūktas 98–112 only partly re-read (~280 flagged pages remain)". The commits show flagged pages up to about p. 518 re-read; the pass beyond p. 518 is not recorded.

### 2.3 Nov 4 — accents and the user's numeral file
- Nov 4 15:15: Vedic accent marks added to the Saṃhitā blocks of Vols 8–11 from the accented Maṇḍala 1 reference (`accent_volume.py`; spelling unchanged; `review/accent_report.tsv`).
- Numeral file `Rigveda_Numerals_Lines_8_6_852.xlsx`: 3,683 rows, pages 7–851, **file page = PDF page** (2,149 exact value overlaps at offset 0 vs ≤ 94 at any other). First alignment (`numeral_align_all.py`): SAME 2,097, SAME-but-md-has-`[?]` 90, DIFFERENT 984, NOT FOUND 512. Applied: `[?]` dropped on 90; then, on the user's word "I checked the different; get the correct value from my file for all": **819 tokens** (Devanagari lines, IAST twins and English within ±8 lines), 64 rows skipped; second apply (user: "all different are ok") **236 more**, 61 skipped. Re-run: SAME 2,993, DIFFERENT 225, NOT FOUND 508 (each round exposes new pairings: 986 → 367 → 225).
- The 508 NOT FOUND rows were analysed (`Vol8_not_found_analysis.xlsx`) and classes B–F extracted for checking (A, G, H skipped "per user").

### 2.4 Nov 8–19 — housekeeping
Nov 8 scans removed from the tree and purged from history; Nov 13 built files removed; Nov 17–18 GLOSS markers (143 + 61 + 71 labelled glosses; 214 markers; `glosses_removed.tsv`, `glosses_left.tsv` 22 lines); Nov 18 `refs_apply.py` (en deva 120, en latin 367, twin 79); Nov 18 alignment: nothing applied (of 18 rows of equal part count, 12 paired references of different sūktas); list for the user `Vol8_for_user_Nov18.tsv` (226 DIFFERENT rows not applied, 101 md numerals still `[?]`, 508 not found).

### 2.5 Nov 27 — supplied text and the `[?]` pass (12:41–15:17)
- Supplied text (`f517fc90f`, `94564f034`): two files, pp. 2–832, 56 pictures; complete Kannada book made. The user lifted the old restriction "numerals only" for this pass (Nov 27: resolve `[?]` from the supplied text, words included; STATUS).
- **Stages:** pilot on pp. 550–559 (81 `[?]` seen, 36 corrected, 50 edits; 139k tokens) and eight page batches pp. 2–241 (old brief: pages with marks read with the Kannada page); `qmark_strip.py 8 --write` (BLOCK 1,356 + BARE 53 = 1,409 marks removed from Sanskrit blocks and boilerplate); then 17 mark-only batches (150 marks each) over pp. 242–549 and 560–832.
- **Totals** (`STATUS_REPORT.md`): 26 batches, 831 pages, **3,131 findings, 2,655 applied (2,607 edits, none failed), 476 kept; 5.04 M reader tokens, 6.1k a page**; kinds Q2 1,763, Q1 1,208, S3 149, S2 6, S1 2, S7 2, S13 1; later batches typically saw 150 marks, removed 135–149 and kept 1–15. The first 13 mark batches accepted a match on the same page; tightened from batch 14 (TODO point 7: a sample check of those removals is still to do).
- 21 Pratipadārtha words corrected in the Kannada (`data/source_fixes.tsv`; 20 more candidates not unique); 15 GLOSS markers restored; `qmark_strip` taught to guard GLOSS/`[sic]`.
- **Result:** `[?]` 4,616 → **368** (212 Latin, 154 inside our remarks, 2 number). `kn_misprints.tsv` 106 rows, `decided_by_default.tsv` 111, `open.tsv` impossible printed numbers applied as printed (e.g. Pā. 3-1-0 p. 118; Uṇ. 4-547 p. 470; Ṛ. 0-168-9 p. 694; Pā. 9-1-193 p. 754), `questions.tsv` empty.

### 2.6 Nov 28 — contents, Pīṭhike, Preface
- `contents_src/`: the user's scan of the printed contents (6 pages: x–xv); transcription `contents_kn.md` compared line by line with the supplied text; 11 edits to the machine text read on the scan (e.g. `ಅದಬ್ಬೇಭಿಃ` → `ಅದಬ್ಧೇಭಿಃ`, `ಮುಂದಿನೇ` → `ಮಂದಿನೇ`); Kannada book rebuilt with the contents page; English contents section written into the .md; printed page numbers that go down in the contents are kept (Vol 8: 592 → 569).
- Pīṭhike in Kannada (`kn_front.py`); preface page v scan from the user (`pre-8.pdf`, text present, page mark set; portrait scan kept as `pre-8_portrait.pdf`); Preface placed at the top of the English file.

## 3. The tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading scans and numerals | `publish/tools/numeral_pass/` (`pg.py`, `mont.py`, `apply_patches.py`, `BRIEF.md`, `METHOD.md`); `publish/tools/ocr/` (kept, unused) |
| User numeral file | `publish/tools/ref_check/` (`numeral_align_all.py`, `numeral_apply_different.py`, `numeral_drop_q_same.py`) |
| Accents | `accent_volume.py` |
| Supplied text, `[?]` pass | `html_pages.py`, `prose_kn.py`, `qmark_strip.py`, `sp_apply.py`, `sp_report.py`, `refs_apply.py`, `gloss_marker.py`, `kn_front.py`, `contents_kan.py --transcription` |
| Print | `publish/build_vol45.py`, `vol67_clean.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | model viewing scan pages | whole volume | 5,744 flagged spots on the Oct worklist |
| 2. Numeral pass, 600-ppi scan | the user's reading + model readers | Pīṭhike, Sūktas 95–97, flagged pages to about p. 518 | corrections logged in commits |
| 3. User's numeral file | alignment + rulings | all references | 90 dropped, 819 + 236 set |
| 4. `[?]` second pass | Sonnet readers vs supplied Kannada | marks only, pp. 2–832 | 4,616 → 368 |
| 5. Contents scan | user's scan | contents text | 11 Kannada edits |

Not done: page-by-page reading of pp. 242–832 for unmarked errors (about 8k tokens a page); `recheck_numbers.py 8 --write` (93 unambiguous corrections listed); NOTE conversion (skipped); bhāṣya English; remark clean-up (dry run Nov 26: 125 lines); scan check; `batch.py audit 8` (no `volcfg.json`).

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 9 | first designed print PDF | not stated in the commit |
| Oct 10 | after the numeral pass (METHOD.md) | 1,367 |
| Nov 28 01:59 | English review PDF (BUILD_STATUS) | 1,365 |
| Nov 28 01:59 | Kannada review PDF | 711 |

The PDF row of `BUILD_STATUS.md` reports `[?]` 4,845 and "session words" 25: it was built at 01:59 on Nov 28 and does not match the 336 lines with `[?]` in the .md now (not reconciled; the same discrepancy as for Vol 7). No final copy.

## 6. Where Vol 8 stands (Nov 29 2026)

Checked now: 336 lines with `[?]`, 50 with `[sic]`, 210 with GLOSS. Open: 368 marks (misprints, undecided places, marks in our remarks); numerals of Sūktas 98–112 beyond the flagged pages re-read in October (settled only from the supplied text now); 14 first-person phrases for `voice.EXACT`; 7 page gaps in the Kannada book; p. 323 missing from the scan; 93 reference corrections unapplied.

## 7. Lessons specific to Vol 8

1. Numerals first-pass wrong cost a second pass: "read numerals correctly in the FIRST pass" (METHOD.md; digit key).
2. The user's file with `--parts-ok` ruled 819 + 236 tokens; every round exposed new pairings (986 → 367 → 225).
3. Mark-only reading at 150 marks a batch removed 135–149 marks per batch; mark removal by "the Kannada agrees" on the same page was too loose in the first 13 batches.
4. A machine-read text lets a volume that took 3+ numeral rounds be settled in 2.5 hours (Nov 27).

## 8. Sources used

`vol8/STATUS.md`, `TODO.md`, `numerals/README.md`, `contents_src/NOTES.md`, `review/second_pass/STATUS_REPORT.md`, `batches.tsv`, `review/kn_gaps.md`; `docs/HISTORY.md` ("Vol 8 numeral second pass"), `LESSONS.md`; `publish/tools/numeral_pass/METHOD.md`, `NUMERAL_FILE_LESSONS.md`, `publish/BUILD_STATUS.md`; git log of `vol8` and old paths.

*Caveats.* Costs and session counts of the translation and the Oct numeral waves are not recorded; commit counts are from `git log`; the Oct 10–15 "reader" is identified from the commit texts as the user's readings (the Oct 12 readers "W18", "W20" are not described further); no PDF was opened.
