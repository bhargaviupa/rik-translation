# Volume 22 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol22/` (STATUS.md, MISSING_PAGES.md, CONTINUE_PROMPT_HTML.md, parts/batch_costs.md, review/repair_log.md, review/qa_sample*.md, data/*.tsv, contents_src/NOTES.md), `docs/LESSONS.md`, `docs/SCAN_PIPELINE.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol22/` (185 commits, Nov 24–28 2026; counted now with `git log -- vol22 archive/vol22`; there is no `archive/vol22`). Dates and counts are those of the records; times in the log are as committed.*

## 0. What Volume 22 is

Part 22 of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā (Sāyaṇa's bhāṣya with H. P. Venkata Rao's Kannada commentary): **Maṇḍala 7, Sūktas 20–80** (title page; 61 sūktas, 471 Ṛks by the Kannada headings), Aṣṭaka 5, Adhyāyas 3–5 (STATUS first said 2–4(5), settled from the title page on Nov 26). Printed pp. 1–600 (PDF page = printed + 26 in `Rig_Vol22.pdf`, 626 pages); the preface and contents stand before p. 1. Files:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol22_English_Translation.md` | the English (about 2.3 MB), pp. 1–600 plus the preface |
| `Rigveda_Samhita_Vol22_Kannada_Text.md` | the Kannada book, made by `batch.py` from the source text; complete, 600 pages |
| `html/rig_22.md` | the source text (see 2.2): a re-transcription from the scan, not a supplied machine reading |
| `html/rig_22_marked.md`, `rig_22_review.md`, `retranscribed/`, `transcribed/`, `front_transcribed/`, `pages_map.tsv` | the marked master with `[?]` marks, a review copy, the page files and the map of which page comes from where |
| `data/` | 14 tsv logs of the re-transcription (number fixes, Pada word fixes from Wikisource) and `source_fixes.tsv` |
| `review/` | repair log, QA samples 1 and 2, `notes.tsv` (92 rows), `decided_by_default.tsv`, `kn_misprints.tsv`, accent reports, `qmarks/`, `vol22_full_Kan.pdf` |
| `contents_src/`, `contents_en.json`, `pubcfg.json`, `volcfg.json` | contents scan and transcription (Nov 28), publication settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. User's OCR uploads merged | Nov 24 | 20 partial machine-OCR files (Gemini, many authors) merged into one file in scan order; 355 pages missing |
| 2. Ordering by the scan PDF | Nov 25 | all pages matched to `Rig_Vol22.pdf`; 127 printed pages still without text; filled by transcription (Nov 25 10:09: all 600 pages have text) |
| 3. Re-transcription from the scan | Nov 25–26 | Claude agents re-read 473 pages from page images, in waves; numbers and Pada words settled by rule |
| 4. Set-up and first agent batches | Nov 25–27 | volume prepared; pp. 1–120 by agents in 7 batches (batches 1–6 logged, Nov 26–27) |
| 5. Batch API | Nov 27 | pp. 121–600 as one batch of 80 windows, plus the preface by one direct request; about $4.4 |
| 6. Finishing | Nov 27 | label repair, Kannada headings, NOTE rule, two QA samples (48 pages) |
| 7. Publication work | Nov 28 | Kannada review PDF (825 pp.), contents transcribed, English contents into the md |

## 2. Chronology

### 2.1 Nov 24 — the user's OCR files

- The repository got an API prompt for Vol 22 (`docs/prompts/VOL22_API_PROMPT.md`, Nov 24 06:11) for a separate session. The volume was then without a usable text: the user had run page-by-page OCR with several agents/runs and uploaded 20 files.
- Nov 24 08:45–09:11 (5 commits): the first uploads were merged into one file in scan-page order by the new `tools/rv/merge_scanpages.py` (reads `## Page N` OCR files; a third upload had pages 10–15 mislabelled and was trimmed); `MISSING_PAGES.md` listed the 355, later fewer, scan pages with no text.
- Lesson recorded Nov 25 (LESSONS, Vol 22): the labels `## Page N` of the merged OCR are not page numbers (different agents labelled by scan index, by printed number, or wrongly), so pages cannot be trusted by label.

### 2.2 Nov 25–26 — a text made from the scan

- Nov 25 03:42–07:15: the new uploads were merged (19 files, with Gemini pp. 1–60 and chunk files); each page was matched to its PDF page by character n-gram similarity (cosine, threshold 0.30) with Tesseract OCR as the key (`tools/rv/pdf_order/`, draft; see `MISSING_PAGES.md`). Result: **473 printed pages had text, 127 had none**.
- Nov 25 10:06–10:09: the 127 pages were transcribed from the PDF by agents (112, 118, 123, 125 files committed in turn) and inserted: all 600 printed pages had text.
- Set-up on Nov 25 13:12 (agent route as Vols 19–21, branch `claude/hopeful-fermi-kypcts`): `html_pages.py` made to honour explicit `<!-- page N -->` markers; `html_to_kn.py` made to strip Vedic accent signs (U+0951/0952) from Kannada letters (the gate rejects Devanagari-range characters; logged lesson).
- **Decision (user, recorded in STATUS):** the Gemini OCR had too many errors, so the supplied text was **re-transcribed page by page from `Rig_Vol22.pdf`** by Claude agents reading high-resolution strips. Waves are in the commits: wave 1 96 pages (141 `[?]`), waves 1–2 192 pages, wave 3 to 276 (stopped by the user on Nov 25 13:50), resumed Nov 26 01:01, wave 4 to 372, last wave to **473 pages** (Nov 26 01:22). The 127 earlier pages stay "transcribed", 473 "re-transcribed" (`html/pages_map.tsv`).
- Settling by rules instead of marks: printed page = PDF − 26; verse numbers from the Wikisource Ṛk (`tools/rv/ref_verify.py`; 103 rows in `review/ref_verify_retranscribed.tsv`) and in sequence; head numbers by sequence and the image (`tools/rv/numbers_check.py`, clean on all 600 pages); 93 `[?]` marks on numbers were removed with a log (`data/retranscription_number_fixes*.tsv`, `…_numbers_unmarked*.tsv`). **Pada words were settled from Wikisource by the user's decision ("use Wikisource", Nov 25)** with `tools/rv/ref_settle.py` (first 105 changes, then more waves: `retranscription_word_fixes_wikisource*.tsv`). Saṃhitā blocks were not changed (print spelling conventions). 218 corrections in all are rows of `data/source_fixes.tsv` (repair log).
- Nov 26 06:32: `tools/rv/assemble_pages.py` rebuilt `rig_22.md` (600 pages: 473 + 127); avagraha ऽ (91 times) written as Kannada ಽ and 219 stray accent signs on 12 pages removed (logged). 06:36: `rig_22_review.md` with visible page headings for the user's review. 06:48: `tools/rv/qmarks_report.py` listed the **166 `[?]` marks on 93 pages** with scan strips (`review/qmarks/`). 06:51: front matter (PDF 1–26) transcribed and installed; scope settled as Sūktas 20–80 from the title page.
- Open at the end of this phase: the 127 transcribed pages need the user's proofreading against the scan (STATUS).

### 2.3 Nov 26–27 — translation by agents (pp. 1–120)

- Nov 26 09:09: window w0001, already translated from the old Gemini text on Nov 25, was **reset** and translation restarted from p. 1 on the scan text (repair log). One batch stopped on a `[?]` count mismatch (7 English vs 10 Kannada): the BRIEF forbids `[?]` in the English while the gate wants equal counts. Decision: the pipeline reads `rig_22.md` = the marked master without the marks (`assemble_pages.py --no-marks`); the marked master stays as `rig_22_marked.md`.
- The loop of CLAUDE.md: one Sonnet agent per batch of three windows (`CONTINUE_PROMPT_HTML.md`), `batch.py next/done`. `parts/batch_costs.md` records window w0001 alone (110,396 tokens, 12 tool uses, 2 min; stopped at a gate and repaired by the dispatcher) and batches 1–6 (pp. 1–108): **156,009–176,362 tokens a batch, 3.6–5.4 minutes, 13–19 tool uses** (sum of the six batches about 0.98 M tokens). pp. 109–120 were committed on Nov 27 08:39–08:40 (no cost line for them; the volume's work stopped between 15:59 Nov 26 and 08:37 Nov 27). Commits of the agent route: 20 "printed pp." commits on Nov 26.

### 2.4 Nov 27 — pp. 121–600 by the Batch API, the preface, the finishing

- 08:46: the word-meaning check against the reference Pada (`pratipada_check.py`) was run on the new source text (981 rows in `review/pratipada_check_source.tsv`); **36 certain Pratipadārtha corrections** were applied to pp. 121–600 only (`pratipada_apply.py --from-page`; one letter each, confirmed by the supplied Pada and Wikisource; rows of `source_fixes.tsv`).
- 08:51–09:00: pp. 121–600 arrived in about 80 window commits as **one Batch API batch of 80 windows** (`msgbatch_0174Ko2fGaNmcwmkSnvHs3jY`, model claude-sonnet-5-5, effort medium; per-window cost lines in `batch_costs.md`, typically $0.036–$0.092, never above $0.092). The preface (source lines 76–521) went by one direct request (`api_front.py`): in 48,505 tokens, out 18,206, $0.279. STATUS: cost of the API part and preface about **$4.4**. (A single request, w0337, returned only 124 output tokens at $0.029 — the cost log shows it; the record does not say how it was repaired.)
- Repairs by the dispatcher (repair log, all dated Nov 27): doubled Ṛk headings and an empty Saṃhitā heading (VERIFY FAIL after w0211), the Ṛk 2 heading at the foot of p. 187, the Ṛk 3 Pada line at p. 514/515, a quotation typed in Latin letters at w0403. `tools/rv/kn_headings.py` added the headings to the Kannada file: **61 sūktas and 471 Ṛks** (every sūkta's Ṛk count equals the Wikisource index; the English file has 472 Ṛk headings, one to look at, PUBLICATION_TODO).
- 09:49 `tools/rv/notes_resolve.py`: 91 NOTE rows settled by the default rule (English kept): 23 to `kn_misprints.tsv`, 68 to `decided_by_default.tsv`. 09:54 and 10:00 the two QA samples (below).
- 09:04 STATUS / PUBLICATION_TODO: "Vol 22 translated"; on a branch, not merged.

### 2.5 Nov 28 — what the others did to the volume

Records written or corrected by sessions of other tasks: the Kannada Text file on `main` is the complete 600-page file (an earlier partial 221-page file made by `kn_full.py` on Nov 26 was replaced; lesson "check main before calling a volume partial", user, Nov 28); `kn_gaps.md`/`kn_full_notes.md` removed; `pubcfg.json` remade from `publish/kan_titles.tsv` (Kannada-only configuration); contents pages (scan `contents_scan.pdf`, 5 pages xvii–xxi) transcribed into `contents_src/` and `contents_en.tsv` (109 entries, 61 sūktas, pp. 1–596); the English contents written into the md as the standard "Table of Contents" section after the Preface (`publish/tools/frontmatter/contents_to_md.py`, "user-authorised edit").

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Merging and ordering the OCR | `tools/rv/merge_scanpages.py`, `tools/rv/pdf_order/` (draft), `assemble_pages.py` (page files → `rig_22.md`, `--no-marks`) |
| Settling numbers and words | `ref_verify.py`, `numbers_check.py`, `ref_settle.py`, `qmarks_report.py` |
| Pipeline | `html_pages.py` (explicit page markers), `html_to_kn.py` (accent signs), `batch.py next/done/audit/fix`, `check_labels.py`, `kn_headings.py` |
| Translation | agents (`CONTINUE_PROMPT_HTML.md`), `api_batch.py` (HANDBOOK §6a), `api_front.py` (preface), `pratipada_check.py`/`pratipada_apply.py` |
| After translation | `notes_resolve.py`, accent report (`review/accent_report*.tsv`), QA samples |
| Print | `publish/volbook.py`, `build_all.py --kan`, `pubcfg_kan.py`, `contents_to_md.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Scripts on the transcription | numbers, Ṛk numbers, Pada words | 93 `[?]` on numbers removed; 105+ Pada words settled; 218 logged corrections |
| `[?]` marks | 166 marks, 93 pages, list with scan strips | not yet checked by the user; windows translated rest on best readings |
| Word-meaning check | pp. 121–600 | 36 corrections |
| QA sample 1 (independent read-only agent, Nov 27) | 24 pages (12 spread, 12 Special Topics) | 3 ERRORs, 7 MINORs; repaired: a Pratipadārtha item "नः—" lost at p. 162/163, a Gist at p. 273, the closing verse/colophon of p. 600 in Devanagari+IAST by script |
| QA sample 2 (24 other pages) | | 3 ERRORs, 6 MINORs; repaired: the particulars line was missing for Sūktas 22–28 and 54 (the reader found two, a count of all sūktas found eight), p. 275 |
| Total | 48 pages | 6 ERRORs (all repaired), 13 MINORs (10 repaired) |

Not done: the user's proofreading of the 127 transcribed pages; the `[?]` strip check; the editor's look at the 82–87 NOTE marks (91 settled by default rule, none by a person); accent report not written to the text.

## 5. The publication line

Only a **Kannada review book** exists: `vol22/review/vol22_full_Kan.pdf`, **825 pages**, built Nov 28 06:30 UTC by `build_all.py --kan` (`publish/BUILD_STATUS.md`; check "passes"). Press and year of the title page are missing in the records (PUBLICATION_TODO T23). No English print build was made for this volume (`pubcfg.json` is `kannada_only`).

## 6. Where Vol 22 stands (Nov 29 2026) and what is open

- English complete through p. 600, preface installed, Kannada headings written; audit PASS (STATUS); on branch `claude/hopeful-fermi-kypcts`, **not merged to `main`** according to STATUS and PUBLICATION_TODO (the Kannada file is on main).
- Open: 82 NOTE marks in the English file (STATUS says 87, 4 GLOSS), the finishing checklist (HANDBOOK §11) not formally closed (QA done, front matter and English PDF not), proofreading of 127 transcribed pages, 166 `[?]` marks, one extra Ṛk heading in the English file, stray accent marks at pp. 221 and 381 and Kannada-vowel headwords at pp. 242 and 382 (derived Sanskrit, left), the p. 20 page-boundary fault.

## 7. Lessons specific to Vol 22

1. OCR labels of a merged file are not page numbers; match by content and the PDF (LESSONS).
2. Accent signs on Kannada letters break the Devanagari gate; the shared tool now strips them.
3. A volume whose text is rebuilt must restart windows translated from the old text (w0001).
4. `[?]` marks and the NOTE gates conflict: the pipeline reads the unmarked master.
5. Check `main` before calling a volume partial (Nov 28).
6. A QA sample finds structural faults a gate misses (particulars of eight sūktas missing).

## 8. Sources used

`vol22/STATUS.md`, `MISSING_PAGES.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/qa_sample.md`, `qa_sample_2.md`, `review/qmarks/qmarks_to_verify.md`, `contents_src/NOTES.md`, `html/pages_map.tsv`; `docs/LESSONS.md`, `docs/SCAN_PIPELINE.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; commit messages of `vol22/`.

*Caveats.* No record says who ran the first OCR (the user's 20 uploads, tool unnamed besides "Gemini"); the number of re-transcription agents and their tokens are not recorded; batches 7 (pp. 109–120) lacks a cost line; the batch ID is quoted from STATUS and the submission itself is not a commit; STATUS's "87 NOTE" and the count of 82 NOTE lines now in the English file differ (the second was counted now with grep). Times in the git log are as committed and the session clocks differ.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol22/`, `vol22/review/`, `archive/vol22/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol22/review/accent_flags.tsv` | 2026-11-26 | Vol 22: printed pp. 13-18 |
| `vol22/review/accent_report_cumulative.tsv` | 2026-11-26 | Vol 22: printed pp. 1-6 |
| `vol22/review/inline_readings.tsv` | 2026-11-27 | Vol 22: printed pp. 121-126 |
