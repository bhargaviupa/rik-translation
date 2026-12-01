# Volume 30 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol30/STATUS.md`, `vol30/review/repair_log.md`, `vol30/parts/batch_costs.md`, `vol30/review/qa_sample*.md`, `vol30/contents_src/`, `docs/LESSONS.md` (Vol 30 entries, lines 158–162), `PUBLICATION_TODO.md` (T19, T24, T27, entries of Nov 25 and 28), `publish/BUILD_STATUS.md` and the git history of `vol30/` (239 commits, Nov 25, 26 and 28 2026; `git log --reverse` run for this report). Where a record is missing it says so. Re-measured now: file sizes and the `**NOTE**` line count.*

## 0. What Volume 30 is

Part 30, **the last part of the edition**: Aṣṭaka 8, adhyāyas 5–8 = **Maṇḍala 10, Sūktas 95–191**; the text ends with the colophon "ಋಗ್ವೇದಸಂಹಿತೆಯು ಸಮಾಪ್ತವು" and the benediction. Printed pp. 1–1288 (preface roman i–vii, contents viii–xii before p. 1); editor-translator H. P. Venkata Rao; preface dated 30-9-1955. The largest volume of the series in the records. Made **from the user's machine-read text** (no scans) by the **Batch API route**, as **one batch of 212 windows**. Files in `vol30/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol30_English_Translation.md` | the English (4,655,376 bytes, checked now); ends `Done through printed p. 1288` |
| `Rigveda_Samhita_Vol30_Kannada_Text.md` | the Kannada book (5,350,337 bytes) |
| `html/rig_30.md`, `html/figures/` (132) | the joined supplied text (1,271 pages for printed 1–1288), pictures |
| `data/source_fixes.tsv` | 83 word-meaning corrections made to the source |
| `review/` | `notes.tsv` (321 rows), `repair_log.md`, `qa_sample.md`, `qa_sample_2.md`, `page_flags.md`, `inline_mismatch.tsv`, accent reports, `removed_remarks.tsv`, `open_readings.tsv`, `vol30_full_Eng.pdf`, `vol30_full_Kan.pdf` |
| `parts/` | `batch_costs.md` (every window's tokens and cost), `accent_api_costs.jsonl` |
| `contents_src/`, `contents_en.json`, `contents.json`, `frontmatter_en.json`, `own_preface.json`, `pubcfg.json` | the user's contents scan and the print settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Supplied text and set-up | Nov 25 01:28–01:34 | three files joined, 132 pictures, 83 word-meaning corrections, preface translated |
| 2. Batch API | Nov 25 01:35–02:15 | one batch of 212 windows submitted, collected, repaired (17 stops) |
| 3. Finishing checklist | Nov 25 02:35–02:41 | accent report with `--api`, inline checks, two Opus QA samples, repairs |
| 4. Clean-up and preface pages | Nov 26 and 28 | remark removal, preface page marks checked on the user's scan |
| 5. English review PDF | Nov 28 05:25 – 08:24 | 2,147 then 2,163 pages; contents from the user's scan |
| 6. Kannada book | Nov 28 | built, rebuilt with the user's contents transcription |

## 2. Chronology

### 2.1 Nov 25 01:28–01:35 — source and set-up

- **Source** (STATUS): the user supplied three machine-read files on Nov 25 (`rig_30_1.md` pp. 1–475, `rig_30_2.md` 476–975, `rig_30_3.md` 976–1288). The first part was committed alone at 01:28 ("part 2 still to come"); at 01:34 (`b76e05a29`) the volume was set up: files concatenated into `rig_30.md` (inputs not kept; the user has them). Changes to the supplied text, and nothing else: converter footers and `Markdown source` lines removed; **132 pictures** moved to `html/figures/` by `extract_figures.py` (line replaced by `[figure: …]`); `<!-- page 1 -->` inserted before the body title (line 667); **83 Pratipadārtha words corrected** from the Wikisource Pada. The seams (pp. 475/476, 975/976) carry running heads, nothing lost.
- **Page splitter:** `html_pages.py` read 1,271 pages for printed 1–1288; 17 printed numbers have no page of their own (27, 148, 207, 237, 242, 243, 344, 598, 599, 941, 1059, 1081, 1129, 1130, 1207, 1241, 1271). `html_pages.py` also got a head-variant pattern in this set-up (`ಸಾಯಣಭಾವ್ಯ`, `ಭಾಷ್ಪ`, `ಭಾಜ್ಯಸಹಿತಾ`, `ಋಗ್ವೇದಸಹಿತಾ`…): LESSONS records the missing head numbers falling from 43 to 10 in Vol 30.
- **Word-meaning check** (`pratipada_check.py 30 --source`): 143 `fix-certain` rows before; **83 applied** by `pratipada_apply.py` (which got `--only` and the initial-vowel rule here); after, 5,239 Pratipadārtha words ok and **60 `fix-certain` left for the editor**.
- **Preface** (roman i–vii): translated by `api_front.py 30 3 253 preface` (one request, **$0.119**, checks PASS, 0 NOTE) and installed.
- **Plan** (free): `api_batch.py plan 30 --windows 260`: 212 windows, about 1,285 pages, 4,855,941 input tokens, estimate input $4.86 + output $12.14–29.14 (total $17.0–34.0). The user's yes and a **ceiling of $20** were given Nov 25.

### 2.2 Nov 25 01:35–02:15 — the batch

- **01:35** (`79a1e0e2d`): "body submitted as one batch (212 windows)". Window commits "Vol 30: printed pp. …" run from about 01:53 (pp. 140–145) to 02:11 (pp. 1203–1209); **02:15** (`5dc4f5988`): translated through p. 1288, headings repaired, `kn_headings` run. LESSONS: "A 1,288-page volume sent as ONE batch finished in under two hours."
- **Cost** (`parts/batch_costs.md`, STATUS): **batch $11.81 + preface $0.12 + w0712 direct $0.10 = about $12.03** of the $20 ceiling (**45% of the low estimate**: measured output about 0.3 × input is now the planning figure); window rows range e.g. $0.038 (w0044) to $0.081 (w0001); accent API pass $0.30; **$12.33 in all**. QA agents are not counted.
- **Dry-run sweep before `collect`** (`batch.py done N WIN --dry-run`, about 3 minutes): found 7 of the 14 stops in advance; the other half showed only after the commit (heading counts, Ṛk heading order), since `collect` commits before verifying.
- **17 windows stopped or failed after the commit** (STATUS metrics: missing heading 3, blocks counted one off by garbled labels 4, Saṃhitā split at a window break 2, Ṛk/sūkta headings 3, remarks 3, cut-off answer 1, picture ornament 1, Cyrillic letter 1). Repair log highlights: w0025 `### Printed p. 28` left out and inserted; w0239 a garbled Pada label inside a Saṃhitā block; w0506 (10.114 Ṛk 9) false labels removed so the Saṃhitā is one block; w0652 a bhāṣya continuation moved up; w0398 a Cyrillic `Л` in a reference; w1001 the model glued a page heading to a quotation and typed a Nirukta quotation in Latin letters (the quotation given in italic transliteration only, with its NOTE); w1149 a "figure" that was a printed ornament; w1228 Ṛk headings out of order; two `## Sūkta` headings the model had put inside a sūkta (`Sūkta 183 (Maṇḍala 1)` at p. 1240, `Sūkta 189 (Maṇḍala 8)` at p. 1265; `Sūkta 163` corrected to Maṇḍala 10).
- **w0712 cut off:** the model's answer ended in Ṛk 1 of 10.127 with Devanagari typed and no p. 717; the window was re-prepared and re-sent by `api_window.py 30 …` (≈ $0.10).
- **New shared tools/changes from this volume** (STATUS): `tools/rv/fix_split_samhita.py` (removes a heading and sub-heading given to the second line of a Saṃhitā at a window top: w0560, w0953), head-variant recognition in `html_pages.py`, more remark patterns in `api_batch.py` (e.g. "the Kannada text breaks off here"), `--only` and the initial-vowel rule in `pratipada_apply.py`.
- `kn_headings.py 30 --write`: **97 sūktas and 680 Ṛk headings** (Sūktas 95–191, all in order); the first run needed two heading names changed (`#### Ṛk 18 (continued)` in Sūkta 95's introduction, `Ṛk 8 (continued)` in 110). It warned that the Kannada heads read 109, 128 and 122 where the order gives 119, 129 and 172 (printed misprints; heading follows the English order).

### 2.3 Nov 25 02:35–02:41 — finishing checklist

`check_labels.py 30`: 2,358 English blocks, 2,361 Kannada, 0 not matched, 0 under another section's label; `check_inline`: 0 mismatches; `repair_inline`: 0 quotations left; `refs_fix`: 1 line left to the reference-corrector. **Accent report with `--api` ($0.30)**: 210 lines unmatched before, 55 accepted (report only, not applied; 155 left). **QA by Opus agents** (read-only): sample 1 = 24 pages, 6 ERRORs, 18 MINORs; sample 2 (taken at once because the first showed errors) = 24 pages, 4 ERRORs, 24 MINORs; **48 pages, 10 ERRORs, 42 MINORs**. Repairs by logged edits: four sūkta introductions headed "Special Topics" (pp. 193, 287, 845, 954) now headed **Pīṭhike**; three window-break remarks removed (pp. 757, 863); a Gist on p. 1087 reworded (the log line is cut in the file I read). Left for the editor (last line of `repair_log.md`): a Telugu Pada of Ṛk 4 on p. 651, Kannada prose in the bhāṣya blocks (pp. 173, 851, 857, 859), the short-e sign, IAST-only headwords.

### 2.4 Nov 26 and 28 — clean-up, PDFs, contents

- **Nov 26:** nine translator remarks of the form "(… continues on the next page)" that the gates had not caught (capitalised/sentence forms) removed from the English file.
- **Nov 28 02:04–06:31:** Kannada review PDFs for all volumes; Vol 30's first built without the contents page, then with it from the user's transcription.
- **05:25** (`cedb6981b`): English review PDF, **2,147 pages** (pdf_check passes; NOTE 311); `cleanup_remarks.py 30 all` removed only three window-break remarks (pp. 265, 670, 856) and one "session" row, the closing Progress note on p. 1288, which was restored; `pubcfg` trimmed; no contents page (`no_index`).
- **06:23** (`a6b671254`): **English contents page from the scan of the original contents** (`contents_src/`: 97 sūktas, 290 rows, then 281 entries when written into the md; later STATUS: 185 topic rows and 8 headings), PDF **2,163 pages**. **08:10** rebuilt with the new contents design (borderless table, back-links): `BUILD_STATUS.md` (08:24 UTC) gives **2,165 pages** English and **1,514 pages** Kannada (`826771c19`, rebuilt with the user's contents transcription).
- **Nov 28 16:16:** the user's preface scans (`pre-30.pdf`) checked: the page of the Pīṭhike is present in the text, only the page mark was wrong or missing; roman marks set in the Kannada file and `### Printed p. …` in the English (16 = ix, 18 = viii (was vii twice), 30 = v; the break falls mid-sentence); no text changed.
- **15:23–16:33:** English contents written into the md as the "Table of Contents" section (281 entries, 97 sūktas, pp. 1–1286) and placed after the Preface.

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Source | `extract_figures.py`, `html_pages.py`, `check_page_markers.py` |
| Word meanings | `pratipada_check.py --source`, `pratipada_apply.py` |
| Batch API | `api_front.py`, `api_batch.py plan/submit/status/collect`, `api_window.py`, `fix_split_samhita.py`, `batch.py done --dry-run` |
| Checks | `check_labels.py`, `check_inline.py`, `repair_inline.py`, `refs_fix.py`, accent tools (`--api`), `kn_headings.py` |
| Print | `volbook.py` (`no_index`, contents source), `cleanup_remarks.py`, `make_contents_en.py`, `contents_to_md.py`, `build_all.py` |

## 4. Layers of review

| Layer | Who / what | Effect |
|---|---|---|
| 1. Gates of `collect` | script, plus a dry-run sweep | 17 windows repaired |
| 2. Word-meaning check | script against the Pada | 83 applied, 60 left for the editor |
| 3. QA samples | Opus agents, 48 pages | 10 ERRORs, 42 MINORs; clear ones repaired |
| 4. Remark clean-up | `cleanup_remarks.py`, hand | 9 + 3 remarks removed |
| 5. The user's scans | contents and preface pages | contents 281 entries; page marks of the Pīṭhike set |

No default-rule round for the NOTE rows is recorded for this volume; the 305 NOTE questions are open.

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 28 05:25 | English review PDF, no contents | 2,147 |
| Nov 28 06:23 | with the user's contents | 2,163 |
| Nov 28 08:24 | new contents design (`BUILD_STATUS.md`) | 2,165 |
| Nov 28 08:24 | Kannada review book | 1,514 |

Press, publisher, ISBN, rights and year print as "[… to be supplied]" (Vol 30's `pubcfg.json` has year `1953?`, its preface is dated 30-9-1955); blank p. 20 read as a blank recto, not confirmed; first text page "Śrī 9. Salutation …" not compared; the preface signature runs onto the next page (T27).

## 6. Where Vol 30 stands, and what is open (Nov 29 2026)

- Complete to p. 1288 (the end of the edition). The English file has 306 lines with `**NOTE**` (checked now; STATUS gave 305 marks and 320 rows).
- Open: 305 NOTE questions; 60 `fix-certain` word-meaning rows (`pratipada_check_source.tsv`) and the `near`/`absent` rows; Kannada sūkta numbers misprinted 109, 128, 122 for 119, 129, 172; 17 printed numbers without a page of their own (neither file carries a page mark for them); QA findings for the editor (Telugu Pada p. 651, Kannada prose in the bhāṣya blocks); 155 accent lines unmatched; front-matter pages (title, our preface, present day, thank-you) are placeholders.

## 7. Lessons specific to the volume

1. The Batch API route for a 1,288-page volume: under two hours, $12.03 for the batch with the preface, real cost 45% of the low estimate (planning figure: output ≈ 0.3 × input).
2. Dry-run every window before `collect`; `collect` commits first and verifies after.
3. The model's answer can be cut off (w0712) and may write a sūkta heading inside a sūkta; list the `## Sūkta` numbers after collect.
4. OCR variants of the running heads must be recognised by pattern (43 missing head numbers fell to 10).

## 8. Sources used

`vol30/STATUS.md`, `review/repair_log.md`, `parts/batch_costs.md`, `review/qa_sample*.md`, `contents_src/NOTES.md`; `docs/LESSONS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; git log of `vol30/`.

*Caveats.* The batch's submit-to-collect times are read from commit times only. The statement "the largest volume in the records" rests on the page counts of the volumes' STATUS files, not a full count. The text of the user's yes and ceiling is quoted from STATUS ("waiting for the user's yes (ceiling $20, user, Nov 25)").

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol30/`, `vol30/review/`, `archive/vol30/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol30/volcfg.json` | 2026-11-18 | Vol 20: prepare supplied text, volcfg, STATUS (audit at p. 0) |
| `vol30/review/accent_flags.tsv` | 2026-11-25 | Vol 30: printed pp. 25-31 |
| `vol30/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol30/review/accent_report_cumulative.tsv` | 2026-11-25 | Vol 30: printed pp. 1-6 |
| `vol30/review/accent_report_pages.tsv` | 2026-11-25 | Vol 30 finishing checklist (part 1): accent report (+ --api), page flags, inline check, lessons |
| `vol30/review/inline_readings.tsv` | 2026-11-25 | Vol 30: printed pp. 1-6 |
