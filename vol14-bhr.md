# Volume 14 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol14/` (STATUS.md, README.md, vol14_state.md, vol14_runbook.md, CONTINUE_PROMPT_HTML.md, parts/, review/), `archive/vol14/`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md` (Part L row, U13), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol14`, `archive/vol14` and the "Vol 98" slot (`git log` run now). Dates and counts are those of the records; "checked now" marks what was measured again today. Where a record is missing it says so.*

## 0. What Volume 14 is

Maṇḍala 1 from Sūkta 185 to Maṇḍala 2 Sūkta 23 (Second Aṣṭaka, Adhyāyas 5–6) of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā with Sāyaṇa's bhāṣya and H. P. Venkata Rao's Kannada commentary; printed pp. 1–954. Maṇḍala 1 ends on p. 374 (Sūkta 191 and the Khila verses), Maṇḍala 2 begins on p. 377. Vol 15 starts at Sūkta 24 of Maṇḍala 2.

This is the only volume of the first twenty with **two complete English translations** of (almost) the same pages. Files in `vol14/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol14_English_Translation.md` | the key English file (about 3.75 MB, 29,358 lines checked now): html-based, printed pp. 2–954 |
| `Rigveda_Samhita_Vol14_Kannada_Text.md` | the Kannada book made by script from the supplied text, pp. 2–954 (about 4.28 MB) |
| `Rigveda_Samhita_Vol14_scan_English_Translation.md` | the older scan-based translation of pp. 1–954 (about 3.99 MB), kept for comparison |
| `html/` | the supplied machine-read text: `rig_14_1.md` (pp. 2–498; two md files merged) and `rig_14_2.html` (pp. 501–954), pictures in `figures_p1/`, `figures/` |
| `numerals/` | the user's three numeral spreadsheets (file pages 1–350, 351–500, 507–750) |
| `review/` | doubt lists, accent reports, repair log, comparison workbooks (`html501-766/`), dispatcher notes (`html2-498/`) |
| `parts/` | `batch_costs*.md`, `api_costs.jsonl`, `session_state.md` |

Not in the supplied text: printed p. 1 (title page) and **pp. 499–500** (Sūkta 5 Ṛk 5 of Maṇḍala 2 and its layers), see 6.

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Scan pilot, Opus/Sonnet translators | Oct 30–31 | pp. 2–313 translated from page strips of the scan, 6-page batches |
| 2. Sonnet pilot with the user's numeral files | Nov 2–3 | pp. 314–413, 3-page batches; numeral files checked against the page |
| 3. API runner (user's Mac), scans | Nov 3–5 | pp. 414–767 by the Message API, 97 commits (3 pages each) |
| 4. Switch to the supplied text, pp. 767–954 | Nov 5 | 63 windows in 2.5 hours; 21 embedded pictures read |
| 5. Experiment: pp. 501–766 again from the supplied text | Nov 5–9 | 89 windows, branch `claude/vol14-exp`; word-level comparison with the scan-based text |
| 6. pp. 2–498 from the supplied text ("Vol 98" slot) | Nov 9 | 159 window commits between 04:43 and 11:13; key files now cover pp. 2–954 |
| 7. Doubt triage | Nov 12 | `[?]` in pp. 2–498: English 431 → 22, Kannada 211 → 15 |
| 8. Shared clean-ups | Nov 13–28 | built files and scan scripts moved out; glosses; reference names; Pīṭhike; contents; Kannada book PDF |

## 2. Chronology

### 2.1 Oct 30–31 — set-up and the first 313 pages (scan-based)

- **Oct 30 (14:58–15:22):** folder `vol14/` created on the layout of Vol 13: `README.md`, `vol14_state.md`, a draft runbook, start and continue prompts, and the Vol 13 tools (`numsheets.py` header strips, `view.py`, `stack.py`, `findhead.py`, `append_en.py`, `doubt.py`). The scan was nine PDF parts of 979 pages (about 660 ppi) in `vol14/scans/`; `Rig_Vol14(1/2).pdf` was an old scan and ignored. "Lean mode": no contents/start-page prep, no orientation checks.
- **Oct 31 04:26–05:38 (pilot):** `page.py` made trimmed full-width strips at about 360 dpi; one translator agent read the strips and wrote English with three-layer Sanskrit; `doubt.py` logged every zoomed or undecided place for the user's review. Batches of 6 printed pp. (batches 1–5 pp. 2–31, then Sonnet batches 6–8 pp. 32–49, `vol14_runbook.md`). The runbook's measurement: one 6-page Opus batch took 74 turns and about 150k tokens and about 6 minutes; Sonnet batches 6–8 needed similar tokens but left 5–20 `[?]` places per batch against 2–7 for Opus and mis-aimed more zooms, so the runbook says "use Opus".
- **Oct 31 05:38–13:41:** pp. 50–313 in 44 more commits of 6 pages each (about every 10 minutes). Page offsets were handled on the way: printed = PDF − 18, then PDF 223 is a pixel-identical duplicate of 222 (offset 19), PDF 335 duplicates 334 (offset 20). Output file append-only with one progress note; older flags archived in `review/flags_archive_pp*.md` (six files). `review/doubts_v14.json` collected about 1,300 zoomed/undecided places (`vol14_state.md`).
- **Oct 31 14:17:** direction change recorded: translators from here Sonnet; numerals from user-supplied files; no resuming until numeral files for the next pages exist.

### 2.2 Nov 2–3 — numeral files and the Sonnet pilot

- **Nov 2:** the user's first numeral spreadsheet (file pp. 1–350) arrived; `numerals_for.py` mapped file pages to PDF pages (file page = printed + 18). A disagreement worklist was made for the already translated pages (73 rows on 49 pages, `review/numeral_file_disagreements_pdf1-332.tsv/.xlsx`). The user confirmed the file was right; corrections were applied (`numeral_corrections_applied_Nov2.tsv`, a column-E pass with 6 more). A second file (pp. 351–500) followed the same day. Rule: numeral files are verified against the page, not used blindly.
- **Nov 2 (04:53–07:04):** token-reduction plan and "turn economy" rules (parallel tool calls, 3-page batches, one append per page; cost log `parts/batch_costs.md`).
- **Nov 2 16:03 – Nov 3 06:29:** Sonnet pilot: pp. 314–410 in 3-page batches, 33 commits (`parts/batch_costs.md` rows record 96k–136k agent tokens and 1.3–4.2 minutes per batch for pp. 372–407). Maṇḍala 1 complete on p. 374 (Nov 3 05:13).

### 2.3 Nov 3–5 — the API runner on the user's Mac

- **Nov 3 (user decision):** about $100 of API credit; plan in `vol14_state.md`: one runner `vol14/tools/api_batch.py` rendering strips, adding the numeral rows, calling the Messages API, writing the chunk, running `add_iast.py`, `append_en.py`, committing. Test batch pp. 411–413 (06:43); then 97 commits "Vol 14 (API): printed pp. …" from pp. 414–416 (Nov 3 12:50) to pp. 765–767 (Nov 5 11:12), roughly one batch every two minutes. Duplicate PDF pages were met and handled in the runner and the numeral mapping (PDF 447, 559, 671, 783 are duplicates, offsets −21, −22, −23, −24); the runner got retry-with-waiting, push-error display and a branch guard (Nov 4).
- **Cost:** `parts/api_costs.jsonl` holds 128 batch rows with page lists from 431 to 790 (PDF pages); summed now: **$46.17**, 7.3 million tokens including cache. The log starts at p. 431; earlier API batches (pp. 414–430) have no row in it.
- **Accents:** after merges of "Mac batches" (pp. 538–550, 551–604) the accent script was run (`accents.py`, later `publish/tools/accents/`): Maṇḍala 2 Saṃhitā lines accented through p. 737 (287 lines, Nov 5), 311 lines verified Nov 5 09:21.
- Nov 4: numeral checks (Ṛk sequence, Varga, Ṛk citations against the reference verses; `numeral_file_vs_translation_pdf20-572.tsv`) and an Excel export of open `[?]` places (`export_open_xlsx.py`).

### 2.4 Nov 5 — pp. 767–954 from the user's supplied text

- Nov 5 09:59–10:26: the user supplied the machine-read text for pp. 767–954 (`rig_14_2.html`); the Vol 15 workflow (`tools/rv/batch.py`, `html_to_kn.py`) was attached to Vol 14 (`volcfg.json`, dispatcher prompt `CONTINUE_PROMPT_HTML.md`, branch `claude/vol14-html`). The volume's end was fixed at p. 954. Numbers 790, 791, 870, 876 are absent from the text because those pages print no number.
- Nov 5 10:28–12:58: 63 windows (3 pages each) by fresh Sonnet agents, about one window per 2.3 minutes. Cost lines: pp. 767–769 90,944 tokens, 770–772 98,974 tokens; all later rows read "n/a" (the dispatcher did not record them). A splitter fix produced the redo of pp. 788–790 (a 5-page window was reverted).
- Nov 5 14:13–14:29: the supplied file embeds pictures for blocks its reader could not read; Sūkta 18 Ṛk 4 was read from a picture and, later, all 20 remaining pictures; 35 Saṃhitā/Pada blocks of Sūktas 15.10–20.9 were rewritten from them (`review/todo_missing.md`).

### 2.5 Nov 5–9 — experiment: pp. 501–766 a second time

On branch `claude/vol14-exp` (its commits are not in the `vol14/` path history on main) pp. 501–766 were translated again from the supplied text (`vol14/html/rig_14_2_figs.html`) by 89 fresh Sonnet windows without sight of the scan-based text. On Nov 9 04:38 the html-based text replaced the scan-based text in the key file, the scan-based file was kept as `Rigveda_Samhita_Vol14_scan_English_Translation.md`. Comparison (README of `review/html501-766/`, a run of Nov 7): Devanagari words 19,085 (scan) against 17,173 (html), differing 6,564 (34.4 %); `[?]` marks 860 against 21; reference numerals differing on 408 pages. Who is right is not decided: the verdict columns of `compare_501-766.xlsx` are empty. The experiment's notes (colon-joined references, figure readings, added Ṛk numbers) are in `dispatcher_notes.md`.

### 2.6 Nov 9 — pp. 2–498 from the supplied text

- **Nov 9 04:40:** the user's two md files (`rig_14_1_2.md` pp. 2–232, `rig_14_1_1.md` pp. 233–500; base64 images stripped, pictures extracted to `figures_p1/` and marked `[figure: …]`) were committed and merged into `rig_14_1.md` (pp. 2–498).
- **Nov 9 04:43–11:13:** 159 commits "Vol 98: printed pp. …" — a scratch volume slot ("vol98"; the records do not say why a separate slot was used); a standing Sonnet agent did a 3-page window at a time (about 20–44k tokens per window; the log `parts/batch_costs_html2-498.md` has only the first rows, cumulative 537k after pp. 44–46). At 11:13 the slot was folded into `vol14/` (review files to `review/html2-498/`) and the key files now covered pp. 2–954. The deviations found while dispatching (a Nirukta reference printed in Telugu letters, a supplied gap in Sūkta 187, a Saṃhitā/Pada disagreement in Maṇḍala 2 Sūkta 3) are listed in `dispatcher_notes.md`.
- Known gaps by decision: printed p. 1 and pp. 499–500 are not in the supplied text; a bracketed note marks the gap before p. 501.

### 2.7 Nov 12–28 — clean-up, shared steps

- **Nov 12 (triage):** the user found the 431 `[?]` marks of pp. 2–498 far too many (the supplied text has none: agents added them where a letter looked odd). A logged triage on the English file only removed marks on Saṃhitā/Pada lines for accent, danda, stray-vowel or spelling slips: **431 → 22** (249 changed lines, `doubt_triage_changes.tsv`; original kept as `.bak.gz`); the Kannada file the same way, **211 → 15**. pp. 501–954 not touched (35 marks). Audit failures (page markers, a duplicate sūkta heading, empty `⟦⟧`) fixed the same day.
- **Nov 13:** built Word/HTML/PDF files removed from the volume; scan-period scripts (`api_batch.py`, `page.py`, `numerals_for.py`, `numeral_checks.py`, …) moved to `archive/vol14/tools/`.
- **Nov 18:** 3 labelled glosses replaced by the marker `**GLOSS**` (gloss session); reference names made uniform by `rv/references.tsv` (`refs_apply.py`: en deva 177, en kannada 1, en latin 100, en latin-twin 163, kn kannada 312; every change a row in `review/refs_applied.tsv`).
- **Nov 24:** the word-meaning (Pratipadārtha) check against the reference Pada text was run for Vols 12, 14–21: `review/pratipada_check_source.tsv` (1,476 lines checked now).
- **Nov 26:** the shared reference list unified further names in all volumes.
- **Nov 28:** the volume's Pīṭhike (the edition's own preface) added in English and Kannada (`api_front.py`); English contents section written into the md; the Preface moved to the top of the English file; Kannada review PDF built with the printed contents page.

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading the scan (phases 1–3) | `archive/vol14/tools/page.py` (strips, zoom boxes), `numsheets.py`, `cfg.py` (page offsets, duplicates), `doubt.py`, `append_en.py` (append-only with progress note) |
| Numerals | `numerals_for.py`, `numeral_checks.py`, `labels.py` |
| API route | `archive/vol14/tools/api_batch.py`; cost log `parts/api_costs.jsonl` |
| Supplied text | `tools/rv/batch.py`, `html_pages.py`, `html_to_kn.py`, `merge_md.py`, `convert.py`, `check_inline.py`; accents by `publish/tools/accents/` |
| Comparison of the two translations | `tools/rv/compare_words_xlsx.py`, `compare_translations.py` |
| Clean-up | `gloss_marker.py`, `refs_apply.py`, `pratipada_check.py`, `api_front.py`, `contents_to_md.py` |
| Print | `publish/volbook.py` with `vol14/pubcfg.json`, `build_all.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Translator's care and `[?]` | whole volume | about 1,300 logged doubts (scan phase); 451 rows in `html2-498/doubts.tsv`, 29 in `html501-766/doubts.tsv` (checked now) |
| User's numeral spreadsheets | file pp. 1–750 | disagreement lists, corrections applied Nov 2 |
| Numeral and Ṛk-sequence checks | pp. 20–572 | lists in `review/` |
| Word-level comparison scan-based / html-based | pp. 501–766 | 2,653 Sanskrit difference events listed, verdicts open |
| Doubt triage | pp. 2–498 | 431 → 22 and 211 → 15 `[?]` |
| Reference-name and gloss passes | whole volume | see 2.7 |

No second-pass reading by Sonnet readers (the second pass is for Vols 1–10), no QA sample (Vol 15 had one) and no join pass is recorded for Vol 14.

## 5. The publication line

Only a **Kannada review PDF** is listed: `vol14/review/vol14_full_Kan.pdf`, 954 pages (BUILD_STATUS, built Nov 28 06:32 UTC; `[?]` 34; "paragraphs joined over a page turn" 204). No English PDF of Vol 14 is listed in `publish/BUILD_STATUS.md`; STATUS.md says "not built yet; use `publish/volbook.py` after normalising the file format". Front matter (cover, portraits) not built.

## 6. Where Vol 14 stands, and what is open (Nov 29 2026)

- **Text complete** for pp. 2–954 except: p. 1 and pp. 499–500 missing from the supplied text (REQUIREMENTS L row; PUBLICATION_TODO U13 asks for them); the Ṛk numbers missing from many supplied Saṃhitā lines were not added; several sūkta/Ṛk headings missing (L row).
- Gaps in the supplied text kept as supplied (`dispatcher_notes.md`, Sūkta 187 Ṛks 8–9 Pada/Saṃhitā; Maṇḍala 2 Sūkta 3 Ṛk 1 `ಪ್ರದಿನಃ` vs `ಪ್ರದಿವಃ`).
- Remarks of the older form are still in the English text (the NOTE style started with Vol 17); 2 labelled glosses left (`glosses_left.tsv`); unlabelled glosses not yet looked for; one `**GLOSS**` marker rule: no final copy while a marker stays.
- The `[?]` of both html passes await the user (`doubts.tsv` files); the 408 pages with differing reference numerals between the two translations of pp. 501–766 are unresolved; the scan-based file also needs a re-scan of its p. 288.
- No print-rule clean-up (remark removal, join pass) has been run on this volume beyond the shared print step.

## 7. Lessons specific to Vol 14

1. A volume translated from scans and then again from the supplied text gives a measurable difference (34 % of Sanskrit words differ in a 266-page sample; `[?]` 860 against 21): the supplied text is the better base (decision of Nov 5–9).
2. Agents add `[?]` where a letter looks odd; the machine text has none (Nov 12 triage; LESSONS 63: a raw `[?]` count is not a count of doubtful places, Vol 14 466 matches ≈ 230–260 places).
3. Duplicate pages in the scan (PDF 223, 335, 447, 559, 671, 783) broke the offset five times; the runner learned to skip them.
4. The numeral spreadsheets of the user were right where they disagreed with the model's reading (checked on PDF 188).
5. Only one process may write the English file (Mac API runner and agents ran in the same period).

## 8. Sources used

`vol14/STATUS.md`, `README.md`, `vol14_state.md`, `vol14_runbook.md`, `CONTINUE_PROMPT_HTML.md`, `parts/*`, `review/repair_log.md`, `review/html2-498/*`, `review/html501-766/README.md`, `review/todo_missing.md`, `numerals/README.md`; `archive/vol14/*`; `docs/LESSONS.md`, `docs/REQUIREMENTS.md` (L), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; `git log` of `vol14`, `archive/vol14` and `--grep '^Vol 98'` (counts above were run now).

*Caveats.* The translation of pp. 2–313 (Oct 30–31) rests on commit messages and `session_state.md`; token costs of those batches are mostly not recorded. The API runner's log starts at p. 431. The 89 experiment windows of pp. 501–766 and part of the Vol 98 window records are on side branches or in "n/a" cost rows; their counts come from STATUS/README files, not from commits of `vol14/` on main. Commit timestamps of the Vol 98 slot (Nov 9) are the repository's; the real work time may have been longer. Only the line count and byte sizes of the two main files and the `api_costs.jsonl` sum were measured now.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol14/`, `vol14/review/`, `archive/vol14/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol14/API_PROMPT.md` | 2026-11-03 | Vol 14: API runner + test batch printed pp. 411–413 |
| `vol14/START_PROMPT.md` | 2026-10-30 | vol13: standalone start prompt for an independent session |
| `vol14/TRANSLATOR_PROMPT.md` | 2026-11-03 | Vol 14: shared translator instructions file |
| `vol14/contents_en.json` | 2026-11-28 | English contents section of Vol 18 rewritten from the scan transcription |
| `vol14/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol14/review/Vol14_open_questions.xlsx` | 2026-11-04 | Vol 14: Excel export of open [?] places and review lists |
| `vol14/review/accent_ref_differences.tsv` | 2026-11-03 | Vol 14: accent marks on Maṇḍala 2 Saṃhitā lines (Sūktas 1-8) from the reference text; accents.py; runner applies it |
| `vol14/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol14/review/api_doubts.tsv` | 2026-11-03 | Vol 14: API runner + test batch printed pp. 411–413 |
| `vol14/review/colE_unplaced_worklist.tsv` | 2026-11-02 | Vol 14: worklist of unplaced column-E numerals (checkpoint, check in progress) |
| `vol14/review/flags_archive_pp1-150.md` | 2026-10-31 | Vol 14: checkpoint (batch pp. 194–199 in progress) |
| `vol14/review/flags_archive_pp151-205.md` | 2026-10-31 | Vol 14: checkpoint (batch pp. 224–229 in progress; archive file) |
| `vol14/review/flags_archive_pp206-250.md` | 2026-10-31 | Vol 14: printed pp. 260–265 |
| `vol14/review/flags_archive_pp252-285.md` | 2026-10-31 | Vol 14: printed pp. 290–295 |
| `vol14/review/flags_archive_pp286-322.md` | 2026-11-03 | Vol 14: checkpoint (batch pp. 342-344 in progress) |
| `vol14/review/flags_archive_pp323-347.md` | 2026-11-03 | Vol 14: printed pp. 348-350 (Sonnet pilot) |
| `vol14/review/glosses_removed.tsv` | 2026-11-18 | Glosses, Vols 10, 14, 16: 14 labelled glosses replaced by the marker GLOSS (5 by script, 9 by hand list); logged per volume |
| `vol14/review/numeral_file_unmatched_Nov2.tsv` | 2026-11-02 | Vol 14: apply numeral-file corrections (user confirmed file is correct); logs of applied and unmatched |
| `vol14/review/numeral_proposals_from_columnE.xlsx` | 2026-11-02 | Vol 14: fix 1-117-1 / 1-117-20 on p.170 (checked on image); proposals list from numeral file column E |
| `vol14/review/numerals_in_columnE_not_in_translation.xlsx` | 2026-11-02 | Vol 14: column-E numeral pass: 6 more corrections; list of file numerals not found in translation |
