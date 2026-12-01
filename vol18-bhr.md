# Volume 18 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol18/` (STATUS.md, `parts/batch_costs.md`, `review/repair_log.md`, `review/qa_sample.md`, `review/*.tsv`), the git history of `vol18/` (about 190 commits, Nov 11–28; read with `git log --reverse -- vol18 archive/vol18`, there is no `archive/vol18`), `docs/LESSONS.md` (entries 55–64), `docs/REQUIREMENTS.md` (Part L row 18, F34, H2.1), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`. Model: `vol1-bhr.md`. Numbers are those of the records; "checked now" marks a command run for this report.*

## 0. What Volume 18 is

Volume 18 of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā (Sāyaṇa's bhāṣya + H. P. Venkata Rao's Kannada commentary): **Maṇḍala 4, Sūktas 19–58 (to the end of Maṇḍala 4) and Maṇḍala 5, Sūktas 1–8**, Third Aṣṭaka, Adhyāyas 6–8; printed pp. 1–851 (colophon of the eighth adhyāya and closing lines at p. 851). The volume's preface (Pīṭhike) is dated 12-11-52 (roman pp. i–xiv). It is a **new-style volume**: made from the user's machine-read text, not from scans, and the **second volume made by the Batch API** (after Vol 17). Files in `vol18/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol18_English_Translation.md` | the English (32,657 lines, 2.96 MB checked now; 333 `**NOTE**`, 0 `**GLOSS**`; 858 `### Printed p.` headings) |
| `Rigveda_Samhita_Vol18_Kannada_Text.md` | the Kannada text made by script from the supplied md (3.37 MB) |
| `html/rig_18.md`, `html/figures/` | the supplied text (two files merged) and its 76 extracted pictures |
| `parts/batch_costs.md`, `volcfg.json`, `pubcfg.json`, `contents*.json`, `frontmatter_en.json`, `own_preface.json` | cost log, configuration, front-matter data |
| `review/` | repair log, notes list (`notes.tsv`), QA reports, accent reports, `vol18_full_Eng.pdf`, `vol18_full_Kan.pdf` |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 11 | scaffold, supplied text merged (pp. 1–851), config with Vol 17's conventions, prompt for the session |
| 2. Translation by the Batch API | Nov 11 | 136 windows in four stages, plus the preface; $8.89 in all, no retries |
| 3. Finishing job, QA rounds, hand repairs | Nov 12 | Kannada headings, accent report, two QA samples by Opus agents, label repairs, front-matter data, review PDFs |
| 4. Decision to stop agent corrections | Nov 12 | the user will scan the Gists herself |
| 5. Shared clean-ups | Nov 18–26 | reference names unified; pictures sheet; word-meaning check report |
| 6. Print front matter | Nov 28 | own-preface skeleton, contents from the user's scan, English contents section in the md, Kannada book rebuilt |
| 7. Review PDFs | Nov 12, Nov 28 | English review PDF 1,428 pp. and Kannada 953 pp. in `publish/BUILD_STATUS.md` (Nov 28) |

## 2. Chronology

### 2.1 Nov 11 — set-up
- 07:52 *scaffold* (commit `4cb97911a`): empty English and Kannada files, config with the conventions that Vol 17 had fixed: Sonnet, 6-page windows, `**NOTE**` marks instead of remarks, no Kannada script in the English, bhāṣya block in Devanagari only with a Gist, Pratipadārtha one word per line, grammar sections (if any) rendered into Sanskrit.
- 07:57 supplied text (`rig_18_1.md`, `rig_18_2.md`, supplied Nov 11) merged by `tools/rv/merge_md.py` (815 page splits identical before and after); the 76 embedded pictures extracted and replaced by `[figure: …]` lines; the converter's `Pages: N/N` and "Indus by Sarvam" lines removed; one `<!-- page 1 -->` line inserted before the body. The page splitter finds 816 of 851 printed pages. Front matter (lines 1–1120: title pages, board of scholars, preface, contents, abbreviations) is not covered by any window.
- 08:21 prompt for a new session (Batch API, "send once").

### 2.2 Nov 11 — translation (Batch API route, `tools/rv/api_batch.py plan|submit|status|collect`)
- No agents; the windows were sent as batches and `collect` appended them (commits `Vol 18: printed pp. …`, 09:29–14:42). Model `claude-sonnet-5-5`, effort medium; cost per window $0.03–$0.12 (`parts/batch_costs.md`, 136 window rows + preface + front matter).
- Costs recorded (STATUS, LESSONS 55–58): preface $0.224 (45,444 tokens in, 13,339 out, direct request); windows **$8.66** (stage 1 pp. 1–246 $2.50; stage 2 pp. 247–493 $2.33; stage 3 pp. 494–754 $2.85; stage 4 pp. 755–851 $0.98); **total $8.89**, about $0.010 per page, first pass only, no retries. Front matter later: $0.376 (3 direct requests: board, abbreviations, contents).
- Stops of `collect` (LESSONS 55–58): 5 of 40 windows in stage 1, then a handful per stage; 14 of 136 windows in all, each once, all for a structural fault or a tool gap: figure lines (4 windows), a verse written without `#### Ṛk N` and labels (w0156, w0235, w0821), a Ṛk continued across a window (2), gate bugs (2: the `as supplied` gate matched "has supplied"; the hand-IAST gate matched `(**NOTE**…)`), a spurious Saṃhitā label (w0623), a missing page heading (w0560), the `## Maṇḍala 5` heading (w0667). Hand repairs are in `review/repair_log.md`.
- Result: "Translation complete: printed pp. 1–851"; `audit 18` passes; 329 rows in `review/notes.tsv` (328 NOTE marks, 12 from the preface). Page markers missing for **510, 534, 648, 668, 669** (and the 10 restored by a local repair on Nov 11: 138, 208, 293, 454, 514, 525, 644, 674, 738, 740; markers 513 and 739 relabelled). **User's decision (Nov 11): keep page markers; do not chase the five.**
- Tool changes made on the way and logged in LESSONS 59–60: `html_to_kn.py drop_dup_figures` (a picture line followed directly by the same verse block or label is dropped and logged; 13 of 13 figures of Vol 18 were of that kind, each compared by eye), `rk_headings` over the whole file at append, a Kannada check before the English is written, `convert.expand` placing the labels `Saṃhitā-pāṭha`/`Pada-pāṭha`/`Sāyaṇa-bhāṣya`.
- Heading of the printed English: the "(H. H. Wilson)" label that Vol 17 had was **removed again** at the user's word (461 headings; the old `Printed English` kept).

### 2.3 Nov 12 — the finishing job
- Kannada headings (48 sūktas, 455 Ṛks), `refs_fix`, `repair_inline` (0 changes), accent report (`review/accent_report.tsv`, `accent_report_pages.tsv`: 183 lines without a match in the reference, left unaccented), review PDFs with `publish/volbook.py 18`.
- **QA round 1** (`review/qa_sample.md`): 24 pages (12 general, 12 with long Special Topics) read against the Kannada by three fresh Opus agents: **4 ERROR, 30 MINOR, 8 pages clean**. The main finding was systematic: in **6 windows** (pp. 162–167, 223–228, 316–321, 445–450, 729–734, and a Pada label on p. 373) the model had counted the `[[bN]]` blocks one off, so Saṃhitā/Pada/bhāṣya blocks stood under the label of another section; every window gate had passed because every block was used once (LESSONS 61).
- Same day: `tools/rv/check_labels.py` written (blocks under the label of another section; reports 0 after the repair), a gate in `batch.py check`, the six windows repaired by hand (commit `bcf980779`), ERRORs on pp. 736 and 783 repaired, p. 177's Gist reworded with a NOTE (the Kannada Pratipadārtha itself reads "O Maruts"), the MINOR items partly repaired (remarks removed, NOTEs added; Kannada prose out of 19 Sanskrit blocks; the converter no longer doubles the daṇḍa).
- **QA round 2** (30 pages, three Opus agents): **8 ERROR, 47 MINOR**; 2 ERROR on the 24 new pages (p. s86 Gist "bring" for "reach"; p. 580 the nighāta rule stated backwards) and 6 on the 6 repaired pages (the hand repair had moved two blocks wrong and put a Kannada prose line into a Sanskrit block; LESSONS 64). All 8 repaired; the MINOR list was not repaired.
- **Decision (user, Nov 12): no further corrections and no second read by agents; the user will scan the Gists of the bhāṣya herself** (where nearly all ERRORs of both rounds were). Later REQUIREMENTS F34 keeps this as an open item.
- Front matter for the print build (no scan PDF): `tools/rv/api_frontmatter.py` translated board, abbreviations and contents (draft for the editor's reading); `contents_parse.py` fixes for HTML tables and misread heading words; cover and title pictures copied from the md to `publish/assets/vol18/`. English review PDF with cover, title, credits, board, Guruji portrait, "Present Day" placeholders, contents, abbreviations and preface. Lesson 63: OCR drops digits in contents pages (p. 389 for 589).

### 2.4 Nov 18–26 — shared work that touched the volume
- Nov 18: `refs_apply.py` made reference names uniform by `rv/references.tsv` (English Devanagari 36, Latin 53, twin 3, Kannada 61 places; `ಸಂ.` held), logged in `review/refs_applied.tsv`.
- Nov 21: pictures sheet (`review/Vol18_pictures.pdf`, 76 pictures).
- Nov 24: the word-meaning check (Pratipadārtha against the reference Pada) was run and its report written for Vols 12, 14–20 (`review/pratipada_check_source.tsv`, 1,007 rows for Vol 18); **it was not applied** to Vol 18 (it was applied only to Vol 21 that day).
- Nov 25–26: review PDFs moved into `vol18/review/`; the A. Ve./Tā. Brā./Īśa. reference names unified in all volumes.

### 2.5 Nov 28 — front pages and the English contents
Own-preface skeleton (`own_preface.json`), contents scan transcribed (commits `d293d9c17`, `ee4b9cda4`), English contents written into the md as a standard section after the preface by `contents_to_md.py`; preface scans checked (page marks set in Vols 16, 18, 30); the Kannada book rebuilt with contents links to the nearest page mark (`59389454c`); branch merges.

## 3. Tooling, by purpose

| Purpose | Tools | Used |
|---|---|---|
| Prepare the supplied text | `tools/rv/merge_md.py`, `extract_figures.py`, `html_pages.py`, `html_to_kn.py` | Nov 11 |
| Translate | `api_batch.py` (plan/submit/status/collect), `api_window.py`, `batch.py` (next/done/audit/check/fix), `tools/rv/BRIEF.md` | Nov 11 |
| Checks | `check_labels.py` (new Nov 12), `rk_headings`, `check_inline.py`, `pratipada_check.py`, accent report | Nov 11–24 |
| Front matter | `api_frontmatter.py`, `contents_parse.py`, `contents_to_md.py`, `own_preface.py` | Nov 12, 28 |
| Print | `publish/volbook.py 18`, `printfix.py`, `build_all.py` | Nov 12, 28 |

## 4. The layers of review

| Layer | Who | Scope | Effect |
|---|---|---|---|
| 1. Window gates | script (`batch.py check`, `audit`) | every window | passed, with 14 stops |
| 2. QA round 1 | 3 Opus agents | 24 pages | 4 ERROR, 30 MINOR; label shift found in 6 windows |
| 3. QA round 2 | 3 Opus agents | 30 pages | 8 ERROR, 47 MINOR; ERRORs repaired |
| 4. Label check | `check_labels.py 18` | whole volume | 0 misplaced after repair |
| 5. Word-meaning check | `pratipada_check.py` | Pratipadārtha vs Pada | report only (1,007 rows), not applied |

**Not done for Vol 18:** a second reading of the whole volume; the user's own scan of the Gists (decided, no record of it); the MINOR items of the QA rounds; the doubled sample the checklist asks for after round 2 (REQUIREMENTS J3.5).

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Nov 12 | review PDFs (English and Kannada) with front matter from the md | not recorded here |
| Nov 28 01:59 | `vol18_full_Eng.pdf` through `build_all.py` | **1,428** |
| Nov 28 01:59 | `vol18_full_Kan.pdf` | **953** |

`BUILD_STATUS.md` (Nov 28): check "passes" for the Kannada book; for the English book it shows NOTE 325, "as printed 3", "as supplied 1" still printed, and the footer marks missing (0 of 1,428 pages). `vol18/STATUS.md` still says "Publication: Not built" (not updated after Nov 12).

## 6. Where Vol 18 stands and what is open (Nov 29 2026)

- Translation: complete, pp. 1–851; 333 `**NOTE**` marks (checked now), none decided; PUBLICATION_TODO U10 and REQUIREMENTS H2.1 count 333 open questions, none may be printed.
- Page markers 510, 534, 648, 668, 669 are missing by decision (REQUIREMENTS H2.6 counts "Vol 18 five").
- PUBLICATION_TODO notes "Vol 18 has 3 entries without a page" (contents entries; its list of printed pages that go down).
- Front matter: the Maharaja portrait and the permission page are not in the md; publisher/ISBN/rights go to `publish/release.json` later.
- The 183 unmatched accent lines and the 30 MINOR items of the QA samples are not repaired; the syringe and logo pictures (pp. 136, 247) are to be looked at (REQUIREMENTS F38).
- The Sanskrit layers are not replaced from Wikisource (K9) for this volume.

## 7. Lessons specific to Vol 18

1. A Batch-API run can be cheap and almost clean at the gate level (about $0.010 a page) and still carry a systematic fault that only a QA sample finds (label shift in 6 windows; LESSONS 61). Gates must check what a block stands under, not only that it is used once.
2. A fault that occurs three times (verse written without heading and labels) is a script change, not a hand repair (LESSONS 58).
3. Hand repairs need the same QA as translation (LESSONS 64).
4. Picture lines duplicating a verse block can be dropped by script (13 of 13; LESSONS 59).
5. A check written for one layout must say so on another (`check_labels.py` printed "0 misplaced" on Vols 12–16 because it did not recognise their labels).

## 8. Sources used

`vol18/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/qa_sample.md`, `review/notes.tsv`, `review/refs_applied.tsv`, `review/contents_check.md`, `volcfg.json`, `pubcfg.json`; `docs/LESSONS.md` 55–64, `docs/REQUIREMENTS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; git log of `vol18/`.

*Caveats.* STATUS.md of the volume was last rewritten on Nov 12; later events are taken from commit messages. Page counts of the Nov 12 PDFs are not recorded in the files read. No token totals exist for the API route except dollars. The statement that the user would scan the Gists is a recorded decision; no record shows it was done.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol18/`, `vol18/review/`, `archive/vol18/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol18/CONTINUE_PROMPT_HTML.md` | 2026-11-11 | Vol 18: prompt for a new session (Batch API route, send-once approach) |
| `vol18/contents_en.json` | 2026-11-12 | Vol 18 front matter for the print build (cover/title from the md pictures, board, abbreviations, contents translated), api_frontmatter.py, contents pa |
| `vol18/contents_fixes.json` | 2026-11-12 | Vol 18: QA round 2 repairs (p. 734 story, p. 165-166 intro blocks, p. 580, p. 86, remarks removed, p. 30 Pada label); contents parser handles HTML tab |
| `vol18/contents_src/` | 2026-11-28 | English contents section of Vol 18 rewritten from the scan transcription |
| `vol18/review/accent_flags.tsv` | 2026-11-11 | Vol 18: printed pp. 25-30 |
| `vol18/review/accent_report_cumulative.tsv` | 2026-11-11 | Vol 18: printed pp. 1-6 |
| `vol18/review/inline_readings.tsv` | 2026-11-11 | Vol 18: printed pp. 1-6 |
