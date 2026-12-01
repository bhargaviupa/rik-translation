# Volume 27 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol27/STATUS.md`, `vol27/review/repair_log.md`, `vol27/parts/batch_costs.md`, `vol27/data/source_fixes.tsv`, `docs/LESSONS.md` (Vol 27 entries, lines 209–212), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol27/` (206 commits, Nov 25–28 2026; `git log --reverse` run for this report). Where a record is missing it says so. Re-measured for this report: file sizes and the `**NOTE**` line count.*

## 0. What Volume 27 is

Part 27 of the 1949–52 Kannada edition (Aṣṭaka 7, adhyāyas 5–8): **Maṇḍala 9 Sūktas 101–114 and Maṇḍala 10 Sūktas 1–40** (`"mandalas": [9, 10]`). Printed pp. 1–992; the editor's preface (dated 7-5-1954) and contents stand before p. 1. The whole volume was made **from the user's machine-read text** (no page scans). Files in `vol27/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol27_English_Translation.md` | the English (3,485,809 bytes, checked now); ends `Done through printed p. 992` |
| `Rigveda_Samhita_Vol27_Kannada_Text.md` | the Kannada book (3,990,575 bytes) |
| `html/rig_27.md`, `html/figures/` | the joined supplied text (975 pages for printed 1–992), 79 pictures |
| `data/source_fixes.tsv` | the 60 Pratipadārtha corrections made to the source |
| `review/` | `notes.tsv` (483 rows), `repair_log.md`, `qa_sample.md`, `qa_sample_2.md`, `pratipada_check*.tsv`, accent reports, `inline_mismatch.tsv`, `page_flags.md`, `refs_applied.tsv`, `vol27_full_Kan.pdf` |
| `contents_en.json`, `contents_src/`, `own_preface.json`, `pubcfg.json` | front-matter and print settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 25 03:40 | text merged, 79 pictures, 60 word-meaning corrections, preface translated |
| 2. Batch API, first batch | Nov 25 03:41–04:00 | 120 windows, pp. 1–733, $6.95 |
| 3. Batch API, second batch | Nov 25 04:32–04:36 | 10 windows, pp. 734–794, $0.58 (the last of the budget) |
| 4. Agents | Nov 26 06:28–07:28 | 33 windows (pp. 795–992) by 11 Sonnet agents, after the API budget was spent |
| 5. Finishing checklist | Nov 26 09:30–09:38 | accent report, inline checks, two Opus QA samples, repairs |
| 6. References, front pages, contents | Nov 26–28 | reference names unified; Kannada review PDF; English contents; own preface skeleton |

## 2. Chronology

### 2.1 Nov 25 — set-up and the API batches

- **Source:** the user supplied the text on Nov 25 as three machine-read files (`rig_27_1.md` pp. 1–385, `rig_27_2.md` 386–785, `rig_27_3.md` 786–992); joined into `rig_27.md` (inputs not kept; the user has them). Only five changes to the supplied text (STATUS): converter footers `Pages: N/N` removed, the `Markdown source` line of parts 2–3 removed, 79 pictures moved by `tools/rv/extract_figures.py`, `<!-- page 1 -->` inserted before the body title page (line 354), and **60 Pratipadārtha words corrected from the Wikisource Pada** (one letter, not an ending/voicing/visarga/initial vowel; each a row of `data/source_fixes.tsv`).
- **Word-meaning check** (`pratipada_check.py 27 --source`, REQUIREMENTS C4/D18): before, 96 `fix-certain` rows; 60 applied; after, 3,676 Pratipadārtha words ok and **36 `fix-certain` left for the editor**.
- **Page splitter:** `html_pages.py` got a *structural* head pattern in this set-up (`[ ಮಂ. ೯. ಅ. ೭. ಸೂ. ೧೧೦` on even pages, `ಅ. ೭. ಅ. ೫. ವ. ೧೪ ]` on odd pages) because running heads were garbled beyond a word list: missing numbers fell from 56 to 17 (LESSONS, Nov 26). 975 pages were read for printed 1–992; **17 printed numbers have no page of their own** (137, 148, 177, 241, 242, 281, 312, 349, 518, 549, 624, 625, 639, 773, 835, 843, 903), not checked one by one.
- **Preface:** translated by `api_front.py 27 2 72 preface` ($0.035, checks PASS, 0 NOTE) and installed.
- **Plan** (free): 163 windows, 991 pages, 3,698,515 input tokens; the user's budget was about $8 (Nov 25), so the batch was **cut to the first 120 windows** (pp. 1–733, 2,739,105 input tokens), estimate $6.7–7.1 from Vols 23 and 30.
- **03:41** batch submitted (`0d33a24bc`); window commits "Vol 27: printed pp. …" followed from 03:44. `tools/rv/api_batch.py` collected and committed window by window. Repairs on the way (commits 03:51–03:59): a page mark, a chapter-level "Special Topics" heading removed (w0320), a duplicate Ṛk 3 heading removed (w0399; this led to the new shared tool `tools/rv/fix_split_samhita.py`, "blank line after page heading"). **04:00** (`ce3df9ec5`): translated through p. 733, **$6.95**.
- **04:32** a second batch of **10 windows (pp. 734–794)** with the remaining $0.80, collected at 04:36 (**$0.58**); the volume then stood at 130 of 163 windows through p. 794; a duplicate Ṛk 19 heading (w0740) removed.
- **Stops during collection** (STATUS metrics): 14 windows stopped or failed after the commit — page marks 2, labels/blocks 4, remarks 2, headings 3, inline 1, glued entry 1, Ṛk heading 1; some were found beforehand by a dry-run sweep (w0326 a "(printed p. 330)" written in a heading; w0338 remarks; w0363 a quotation of Maṇḍala 1 verses headed `#### Ṛk 13`, which the Ṛk count against the index (D19) later showed).

### 2.2 Nov 26 — the last 33 windows by agents

- **06:28** (`86f5f174f`): "continue by agents, the API budget is spent" (`vol27/CONTINUE_PROMPT_HTML.md`). The same morning `main` received "References unified in all volumes" (`6cf119bfc`, 06:15) and the follow-up (06:20).
- **06:34–07:28:** 11 agent batches of three windows (pp. 795–812, 813–830, …, 978–992), each agent 13–23 tool uses and **157k–192k tokens** (`parts/batch_costs.md`; last batch 160,001; about 1.9M in all), one at a time, commit and cost line after each. Fixes by the agents/dispatcher: the Pada label of p. 853 garbled in the source (restored in both files), "Viśpalā" → "Viśvalā" (p. 949), a doubled phrase on p. 989 and a Pratipadārtha entry cut by the window end (pp. 983/984) joined.
- **07:28** (`e0da88886`): translated through p. 992 (colophon and benediction), `kn_headings.py 27 --write` run (54 sūktas, 578 Ṛk headings). Merged into `main` at 08:58 (`617bed853`: pp. 1–794 by the API, pp. 795–992 by agents).
- **09:09:** HANDBOOK §6a (the Batch API route and its repairs), REQUIREMENTS D19–D21, LESSONS from this volume documented (`adc0fdf2d`), and 19 leftover "continues on the next page" remarks cleared.

### 2.3 Nov 26 09:30–09:38 — finishing checklist (HANDBOOK §11)

`check_labels`: 1,947 English / 1,947 Kannada blocks, 0 not matched, 0 under another section's label; `check_inline`: 0 mismatches; `rkheads --dry-run`: nothing to change; accent report **without** `--api` because the API budget was spent (258 lines not matched, 13 compared). **QA by two Opus agents** (read-only, not told what to expect): sample 1 = 24 pages, 10 ERRORs, 20 MINORs; sample 2 = 27 pages, 5 ERRORs, 13 MINORs; **51 pages, 15 ERRORs, 33 MINORs = 0.29 ERRORs a page**. Clear findings repaired by logged edits (introductions headed "Special Topics" now **Pīṭhike** on pp. 319, 407, 783, the Anuvāda of p. 59, a stray heading); the rest listed at the end of `review/repair_log.md`. One Ṛk is missing by the source: **10.10 Ṛk 4** has no Saṃhitā and Pada in the supplied text (13 headings for 14 Ṛks; NOTE and `notes.tsv` row).

### 2.4 Nov 26 – 28 — references, front pages, PDFs

- **Nov 26:** `refs_apply.py` made the reference names uniform by `rv/references.tsv` (a first run with the three unifying decisions: English 34, Kannada 42; the run by the full list: English Devanagari 51, Latin 67, twin 3, Kannada 69; numbers proven unchanged; `review/refs_applied.tsv`).
- **Nov 28:** own-preface skeleton per volume (`own_preface.json`); Kannada review PDFs for all volumes (`10458af11`, `d1dd9d1f1`: Vol 27 first built without the contents page, then with it, `d6abeaa6b`); English contents of Vol 27 from the user's contents scan (`contents_src/`, 187 entries, 54 sūktas, pp. 1–989) written into the md (`196c834e2`, then placed after the Preface in `c5c6c8dc0`).

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Source and layout | `merge_md.py`, `extract_figures.py`, `html_pages.py` (head variants, structural head pattern), `check_page_markers.py` |
| Word meanings | `pratipada_check.py`, `pratipada_apply.py` |
| Batch API | `api_front.py` (preface), `api_batch.py plan/submit/status/collect`, `api_window.py`, `fix_split_samhita.py`, `batch.py done --dry-run` sweeps |
| Agent route | `batch.py next/done`, `CONTINUE_PROMPT_HTML.md` |
| Checks | `check_labels.py`, `check_inline.py`, `repair_inline.py`, `refs_fix.py`, accent tools (`accent_volume.py`), `kn_headings.py` |
| References | `refs_apply.py`, `rv/references.tsv` |
| Print | `volbook.py`, `pubcfg_kan.py`, `contents_kan.py`, `contents_to_md.py`, `build_all.py` |

## 4. Layers of review

| Layer | Who / what | Effect |
|---|---|---|
| 1. Gates of `done`/`collect` | script | 14 stops repaired |
| 2. Word-meaning check | script against the Pada | 60 applied, 36 left |
| 3. Two QA samples | Opus agents, 51 pages | 15 ERRORs, 33 MINORs; clear ones repaired |
| 4. Reference names | `refs_apply.py` | two runs on Nov 26 (repair log): 155 places in the English, 111 in the Kannada |

Not done: any reading by the user of the 483 NOTE questions (no default-rule round was run for this volume in the records); no second reading.

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 28 | `vol27_full_Kan.pdf` (Kannada review book with contents page) | 1,136 (BUILD_STATUS, 06:30 UTC) |
| — | English review PDF | not built (no English row in `BUILD_STATUS.md`) |

Needs the user's front-matter scan for the title pages (STATUS item 4); press and year not given (T23 lists Vol 27 only by the Kannada books where the colophon has it).

## 6. Where Vol 27 stands, and what is open (Nov 29 2026)

- Translation complete to p. 992. The English file has 399 lines with `**NOTE**` (checked now); STATUS records 481 NOTE and 9 GLOSS marks at the end of the run and 483 rows in `notes.tsv`.
- Open: the NOTE questions; 36 `fix-certain` word-meaning rows plus `near`/`absent` rows (`pratipada_check_source.tsv`); the missing Saṃhitā and Pada of 10.10.4; the 17 printed numbers without a page of their own; QA findings left for the editor; print PDFs of the English.

## 7. Lessons specific to the volume

1. **The API budget ran out at 80%** ($6.95 of $8 for 120 windows = $2.54 per million input tokens); the plan cut the batch to the first 120 windows and the rest went to agents (LESSONS Nov 26).
2. Running heads garbled beyond a word list: recognise a head by its structure.
3. A quoted verse can look like a Ṛk of the sūkta; the Ṛk count against the index finds it.
4. Agents cost 157–192k tokens per three windows, i.e. about 9–10k a page, against about $0.06 a window by the API route (Vol 28 records $6.91 for 112 windows).

## 8. Sources used

`vol27/STATUS.md`, `review/repair_log.md`, `parts/batch_costs.md`, `data/source_fixes.tsv`, `review/qa_sample*.md`; `docs/LESSONS.md`, `docs/HANDBOOK.md` §6a, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; git log of `vol27/`.

*Caveats.* Commit times are the repository's; the Batch API collect runs as many commits within minutes. The agents' token counts are the harness figures in `batch_costs.md`; the sum "about 1.9M" is STATUS's. The user's confirmation of the $8 budget and of the plan is recorded only in STATUS and LESSONS.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol27/`, `vol27/review/`, `archive/vol27/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol27/volcfg.json` | 2026-11-18 | Vol 20: prepare supplied text, volcfg, STATUS (audit at p. 0) |
| `vol27/review/accent_flags.tsv` | 2026-11-25 | Vol 27: printed pp. 1-6 |
| `vol27/review/accent_report.tsv` | 2026-11-25 | Vol 27: printed pp. 1-6 |
| `vol27/review/accent_report_cumulative.tsv` | 2026-11-25 | Vol 27: printed pp. 1-6 |
| `vol27/review/accent_report_pages.tsv` | 2026-11-26 | Vol 27 finishing checklist (part 1): accent report, inline check, page flags |
| `vol27/review/inline_readings.tsv` | 2026-11-25 | Vol 27: printed pp. 1-6 |
