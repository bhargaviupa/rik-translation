# Volume 23 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol23/STATUS.md`, `review/` (repair_log.md, qa_sample.md, qa_sample_2.md, notes.tsv, accent reports), `parts/`, `data/source_fixes.tsv`, `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol23/` (159 commits, 145 of them on Nov 24; counted now with `git log -- vol23 archive/vol23`; there is no `archive/vol23`). Times in the log are as committed.*

## 0. What Volume 23 is

Part 23 of the 1949–52 Kannada edition (Jayachamarajendra Vedaratnamala no. 23; Sāyaṇa's bhāṣya with H. P. Venkata Rao's Kannada commentary; preface dated 21-8-1953): Aṣṭaka 5 adhyāyas 6–8 and Aṣṭaka 6 adhyāya 1 = **Maṇḍala 7 Sūktas 81–104 and Maṇḍala 8 Sūktas 1–20** (44 sūktas, 699 Ṛk headings by `kn_headings.py`). Printed pp. 1–856; the preface and contents stand before p. 1. The volume was made from the user's **machine-read text** (no scan reading).

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol23_English_Translation.md` | the English (about 2.9 MB), through p. 856 |
| `Rigveda_Samhita_Vol23_Kannada_Text.md` | the Kannada book made by `batch.py` |
| `html/rig_23.md`, `html/figures/` | the supplied text (two files joined) and 72 pictures taken out of it |
| `data/source_fixes.tsv`, `parts/`, `work/` | corrections of the source, cost log, window work |
| `review/` | repair log, notes (175 rows), accent reports, QA samples, `vol23_full_Kan.pdf` |
| `frontmatter_en.json`, `own_preface.json`, `contents_en.json`, `contents_src/`, `pubcfg.json` | publication data (added Nov 28) |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 24 09:15 | supplied text merged, 72 figures extracted, word-meaning report, API plan (free) |
| 2. Word-meaning corrections | Nov 24 09:17, 10:39, 10:49 | 66, then 10 + 20/23 more Pratipadārtha corrections |
| 3. Preface | Nov 24 09:18 | one request, $0.040 |
| 4. Body by the Batch API | Nov 24 09:21–09:57 | one batch of 129 windows, collected the same morning |
| 5. Repairs | Nov 24 09:34–09:57 | 17 windows stopped by gates repaired; pp. 372–373 recovered |
| 6. Finishing checklist | Nov 24 11:02–11:13 | accent report, inline check, two QA samples (48 pages) |
| 7. References, publication data | Nov 26–28 | uniform reference names; Kannada PDF; own preface; English contents |

The whole translation and its checklist took one morning (Nov 24, about 09:15–11:13 by the commit times).

## 2. Chronology

### 2.1 Nov 24 — set-up (09:15)

- The user supplied the text on Nov 24 as two machine-read markdown files, `rig_23_1.md` (to p. 388) and `rig_23_2.md` (from p. 389); they were concatenated into `html/rig_23.md` (the inputs are not kept). Changes to the supplied text, and nothing else: converter footer lines `Pages: 395/395`, `Pages: 468/468` and a `Markdown source` first line removed; 72 embedded pictures moved by `tools/rv/extract_figures.py` into `html/figures/`; `<!-- page 1 -->` inserted before the body title page (line 305). `merge_md.py` refused its check (the OCR heads of printed pp. 386–388 were misread); the merge is a plain concatenation.
- `html_pages.py`: 770 pages for printed pp. 1–856; 86 printed numbers have no page of their own (mostly pages without a running head; the first count in STATUS is 86, later text says 84 after fixes). Scope read from the contents page and heads (`"mandalas": [7, 8]`).
- `pratipada_check.py 23 --source` (word meanings against the reference Pada): 3,624 ok, 101 "fix-certain", 253 Ṛks not matched for the Pratipadārtha and 624 for the Pada words (layout fine).
- The Batch API route (HANDBOOK §6a, `docs/prompts/VOL23_API_PROMPT.md`, added Nov 24 08:52 on the Vol 22 branch): `api_batch.py plan 23 --windows 150` estimated 129 windows, about 849 pages, 2,774,590 input tokens, **$9.7–19.4**; the plan was free and shown first.

### 2.2 Nov 24 09:17–09:57 — corrections, preface, batch

- 09:17: **66 certain Pratipadārtha corrections** applied (one letter, from the Pada reference; `data/source_fixes.tsv`; check afterwards 3,690 ok, no new mismatch). Later the same morning: 10 more reviewed corrections (supplied text; 130 in the Kannada text file) and, "on the user's instruction", the remaining fix-certain rows (supplied text 20, Kannada text 23), leaving 5 rows for the editor.
- 09:18: the preface translated by `api_front.py 23 2 94 preface` (one request, $0.040, checks PASS, 0 NOTE) and installed (logged).
- 09:21: "body submitted as one batch (129 windows)". The results were collected within minutes: 40 window commits 09:24–09:33 and the rest by 09:57. Real cost (usage reported): **$7.17** for the batch, $0.04 preface, direct requests $0.092 + $0.024, accent API $0.27: about **$7.60** of a $25 budget (STATUS metrics; QA agents not counted).
- Gates stopped **17 windows**, repaired (repair log): w0008, w0016, w0045, w0067, w0140, w0206, w0264, w0337, w0389, w0396, w0524, w0588, w0631, w0740, w0802, w0835 (and w0841). Kinds: Sanskrit typed in Latin letters inside quotes (6), translator remarks about window breaks (5), a second Saṃhitā heading for the second line of a verse (2), blocks counted one off because of a stray label or a Kannada line set as a block (4), a page mark missing (1). The first two kinds were turned into automatic repairs in `tools/rv/api_batch.py` during the run ("api_batch auto-repairs", 09:34 and 09:43).
- **Pages 372–373** (Maṇḍala 8 Sūkta 2, Ṛks 36–38): running heads read 572/573 in the supplied text; corrected in the source (a `source_fixes.tsv` row), translated by a direct request (`tools/rv/api_window.py`, written for this) and **inserted before p. 374**, a logged exception to the append-only rule; w0569 was re-translated the same way. Page mark 843 was inserted by hand in the Kannada file (no running head).
- 09:57: translated through p. 856, `kn_headings.py 23 --write` (44 sūktas, 699 Ṛk headings; one WARN: the Kannada says Sūkta 18 where the English order has 17 in Maṇḍala 8; heading follows the English order).

### 2.3 Nov 24 11:02–11:13 — finishing checklist

`check_labels.py`: 2,316 English blocks vs 2,319 Kannada, 0 wrong; `refs_fix.py` 0 changes; `repair_inline.py` 0 left; `check_inline` 0 mismatches; 44 `## Sūkta` headings = the contents' 24 + 20. Accent report (`accent_volume.py 23`): 171 lines unmatched before, 40 accepted by the `--api` run, 131 left (`review/accent_report*.tsv`, 353 rows). **QA samples** (Opus, read-only, not told what to expect): sample 1, 24 pages: 4 ERRORs, 10 MINORs; because ERRORs were found the sample was doubled, sample 2, 24 other pages: 4 ERRORs, 11 MINORs. Together **48 pages, 8 ERRORs, 21 MINORs**; no wrong reference number and no reversed negation or attribution on the sampled pages. Repairs by logged edits: 11 translator remarks about page breaks, 3 running heads inside bhāṣya blocks, 2 split word-list entries, headwords p. 401 and others, the Gist of p. 379 (it had reversed the meaning), all Telugu letters from the supplied text (English 3 lines, Kannada 6, by script).

### 2.4 Nov 26–28 — shared work that touched the volume

Nov 26 06:15–06:20: reference names unified in all volumes (`refs_apply.py`: Ath. Saṃ., Pa. Brā., Īśa U.; numbers proven unchanged). Nov 28: Kannada review PDF (all 30 volumes, `build_all.py --kan`; Vol 23 rebuilt separately on Nov 28 02:10 and 06:31 with contents page); `own_preface.json` and the front-matter order (`publish/frontmatter/embed.py`); English contents section written into the md (`66d9f79de`, then placed right after the Preface by commit `c5c6c8dc0`).

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Source preparation | `merge_md.py` (refused), `extract_figures.py`, `html_pages.py` |
| Word meanings | `pratipada_check.py`, `pratipada_apply.py` |
| Translation | `api_batch.py plan/submit/collect` (HANDBOOK §6a), `api_front.py` (preface), `api_window.py` (single windows), `batch.py audit` |
| Checks | `check_labels.py`, `refs_fix.py`, `repair_inline.py`, `check_inline.py`, `kn_headings.py`, `accent_volume.py` |
| Print | `publish/build_all.py --kan`, `contents_to_md.py`, `own_preface.py`, `frontmatter/embed.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Gates on every window | 129 windows | 17 stopped and repaired |
| Word-meaning check against the Pada | whole text | about 130 corrections in the source (66 + 10 + 20 + others), 5 rows left |
| QA samples 1 and 2 | 48 pages | 8 ERRORs, 21 MINORs, repaired as above |
| Accent report | all Saṃhitā lines | 131 lines unmatched; nothing written |

Not done: the editor's reading of the 173 NOTE questions; the page list of the 84 pages without head checked one by one; the accent lines.

## 5. The publication line

Kannada review book only: `vol23/review/vol23_full_Kan.pdf`, **1,003 pages**, built Nov 28 (`publish/BUILD_STATUS.md`: passes; no lost page marks). No English print build exists (`pubcfg.json` is `kannada_only`). `frontmatter_en.json` and `contents_en.json` were added Nov 28; STATUS (Nov 24) still says they do not exist. The front-matter scan PDF the checklist asked for was not in the records; press and year missing (PUBLICATION_TODO T23).

## 6. Where Vol 23 stands (Nov 29 2026)

Translation complete (pp. 1–856, preface installed); 173 NOTE marks (175 rows in `notes.tsv`), 0 GLOSS, 0 `[?]`; the volume is merged to `main` "up to the word-meaning corrections" and the checklist files are not (STATUS). Open: the NOTE questions, the Sūkta 18/17 number, the 35 unfilled word-meaning rows, the Āśvalāyana quotation of p. 452 and other items left for the editor (qa files), front matter and the English PDF.

## 7. Lessons specific to the volume

1. A half-day: the Batch API plus script gates is the cheapest route measured (about $0.058 per window, about $7.6 for 856 pages).
2. A misread running head can hide a whole stretch (pp. 372–373): check "missing numbers" of `html_pages.py` against neighbours.
3. Two repair kinds became script (Latin-letter quotations; window-break remarks).
4. QA samples must be doubled when ERRORs appear.

## 8. Sources used

`vol23/STATUS.md`, `review/repair_log.md`, `review/qa_sample*.md`, `data/source_fixes.tsv`; `docs/LESSONS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; the git log of `vol23/`.

*Caveats.* Batch and collection times are inferred from commit times; the batch id is not in the STATUS. Counts of pages without head differ between STATUS lines (86 and 84). QA agents' tokens are not recorded. English PDF: none.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol23/`, `vol23/review/`, `archive/vol23/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol23/volcfg.json` | 2026-11-18 | Vol 20: prepare supplied text, volcfg, STATUS (audit at p. 0) |
| `vol23/review/accent_flags.tsv` | 2026-11-24 | Vol 23: printed pp. 16-23 |
| `vol23/review/accent_report_cumulative.tsv` | 2026-11-24 | Vol 23: printed pp. 1-6 |
| `vol23/review/accent_report_pages.tsv` | 2026-11-24 | Vol 23 finishing checklist (part 1): accent report (+ --api), page flags, inline check, lessons |
| `vol23/review/inline_mismatch.tsv` | 2026-11-24 | Vol 23 finishing checklist (part 1): accent report (+ --api), page flags, inline check, lessons |
| `vol23/review/inline_readings.tsv` | 2026-11-24 | Vol 23: printed pp. 1-6 |
| `vol23/review/page_flags.md` | 2026-11-24 | Vol 23 finishing checklist (part 1): accent report (+ --api), page flags, inline check, lessons |
| `vol23/review/pratipada_check_source.tsv` | 2026-11-24 | Vol 23: set-up (merged supplied text, 72 figures, volcfg, pubcfg, STATUS, word-meaning report); plan estimate $9.7-19.4, not submitted |
| `vol23/review/refs_applied.tsv` | 2026-11-26 | References unified in all volumes: A. Ve.→Ath. Saṃ., Tā. Brā.→Pa. Brā., Īśa.→Īśa U. (rv/references.tsv updated; refs_apply.py with only these three de |
