# Volume 28 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol28/STATUS.md`, `vol28/review/repair_log.md`, `vol28/review/page_flags.md`, `vol28/review/qa_sample*.md`, `vol28/parts/batch_costs.md`, `PUBLICATION_TODO.md` (T19, T23, T24, T27, entries of Nov 26 and 28), `publish/BUILD_STATUS.md` and the git history of `vol28/` (131 commits, Nov 26 and 28 2026; `git log --reverse` run for this report). Where a record is missing it says so. Re-measured now: file sizes and the `**NOTE**` line count.*

## 0. What Volume 28 is

Part 28 of the 1949–52 Kannada edition: **Maṇḍala 10, Sūktas 41–71** (Seventh Aṣṭaka, adhyāya 8 from Sūkta 41, and the Eighth Aṣṭaka, adhyāyas 1 and 2). Printed pp. 1–674 with the editor's preface before p. 1. Made **from the user's machine-read text** (no scans), entirely by the **Batch API route**, in one batch. Files in `vol28/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol28_English_Translation.md` | the English (2,535,251 bytes, checked now); ends `Done through printed p. 674` |
| `Rigveda_Samhita_Vol28_Kannada_Text.md` | the Kannada book (2,976,458 bytes) |
| `html/rig_28.md`, `html/figures/` (60), `html/appendix_brhaddevata_intro.md` | the merged supplied text, pictures, and the Bṛhaddevatā appendix introduction that follows p. 674 (not part of the volume's pages) |
| `data/source_fixes.tsv` | 36 word-meaning corrections made to the source |
| `review/` | `notes.tsv` (174 rows), `repair_log.md`, `page_flags.md`, `qa_sample.md`, `qa_sample_2.md`, `decided_by_default.tsv`, `kn_misprints.tsv`, accent reports, `vol28_full_Eng.pdf`, `vol28_full_Kan.pdf` |
| `contents_src/`, `contents_en.json`, `frontmatter_en.json`, `pubcfg.json` | the user's contents scan and the print settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 26 13:22 | the user's three files merged losslessly (661 pages), figures, `volcfg`, 36 word-meaning corrections |
| 2. Batch API | Nov 26 13:25–13:51 | preface translated; one batch of 112 windows submitted, collected and repaired window by window |
| 3. Finishing | Nov 26 13:45–16:10 | preface installed, Kannada headings, 174 NOTE rows settled by the default rule, two QA samples |
| 4. English review PDF | Nov 28 05:10 | 1,162 pages, placeholders for press and year |
| 5. English contents from the user's scan | Nov 28 08:24 | PDF 1,168 pages; Kannada book rebuilt with the user's contents transcription |

## 2. Chronology

### 2.1 Nov 26 13:22–13:51 — set-up and the API batch

- **Source** (STATUS): three machine-read files supplied by the user on Nov 26, merged losslessly into `rig_28.md` by `merge_md.py` (661 pages in the inputs, 661 merged, no difference); `Pages: N/N` footers and `Markdown source` lines removed; 60 pictures extracted. Printed p. 1 has no head: `<!-- page 1 -->` inserted; `<!-- page N -->` for the headless pages 89, 93, 445. `html_pages.py` learnt a full stop after the head number and the OCR variants `ಋದಸಂಹಿತಾ` and `ಸಾಯಣಭಾಷ್ಯಸೂಚಾ` (this volume).
- **Missing pages in the supplied text: 162, 604, 605** (the text jumps from p. 161 to 163 and from 603 to 606; the sentence at 606 begins in mid-air). Listed in `review/page_flags.md`; nothing invented.
- **Word-meaning check** (`pratipada_check.py 28 --source`): 56 `fix-certain` rows, **36 applied** (one-letter filter), logged in `data/source_fixes.tsv`.
- **13:25** (`7977b1395`): the preface translated by `api_front.py` and **one batch of 112 windows submitted** (`msgbatch_01WdC3BXLFE5UDpT62cssRhm`; the user had given a budget of $100). Window commits "Vol 28: printed pp. …" run 13:29–13:43 (pp. 1–6 … 596–601, the last ones to p. 674).
- **Repairs during collect** (`repair_log.md`; the dispatcher repaired window by window): p. 101 two stray empty labels in the Kannada file made an italic note; pp. 116–120 Saṃhitā label before the Ṛk heading, so the build produced extra headings (removed by a regex repair; VERIFY FAIL of w0115: 54 labels against 58); w0212 two Cyrillic letters in "nare"; w0446 the window skipped block number 5, later block references lowered by one and the missing bhāṣya block b15 placed; w0518 a picture line that repeated blocks already in `kn.md` removed; plus Pratipadārtha lines quoted as a block, cut-off and empty answers, remarks and doubled Ṛk headings (STATUS "How it was made"). Two windows (pp. 200–205 and 236–241) were re-sent as direct requests ($0.087 and $0.153).
- **Cost** (`parts/batch_costs.md`): batch of 112 windows **$6.91 as collected**; preface $0.072; the two re-sends $0.087 + $0.153; **about $7.2 in all** (window rows of $0.043–$0.143, e.g. w0049 pp. 49–54 $0.143 with 25,134 output tokens).

### 2.2 Nov 26 13:45–16:10 — finishing

- **13:45–13:51:** preface installed in both files with 0 NOTE rows; `kn_headings.py` wrote **31 sūktas and 343 Ṛk headings** into the Kannada file (WARNs: Kannada heads read 72 and others where the English order gives 41…; the heading follows the English order); heading repairs after the last window: `## Sūkta 46` moved from p. 89 (the Eighth-Aṣṭaka title page) to Sāyaṇa's introduction at p. 100; Ṛk 12 of Sūkta 45 (p. 91) had been headed "Ṛk 3"; `## Sūkta 57` stood twice (pp. 350, 355). `check_labels` 1,185 / 1,185 blocks. Ṛk counts agree with the Wikisource index except Sūkta 48 (12 headings: the print has Ṛk 1 twice, NOTE).
- **15:49** (`ff4b98545`): **174 NOTE rows settled by the default rule** with the new shared tool `tools/rv/notes_resolve.py` (English kept): 55 to `kn_misprints.tsv`, 119 to `decided_by_default.tsv`; NOTE marks and text unchanged.
- **16:04 and 16:10:** two QA samples (Opus, read-only): sample 1 = 24 pages, 4 ERRORs, 5 MINORs (p. 61 who is praised of whom, p. 302 a metre sentence reversed, p. 583 a Nirukta quotation restored from the Kannada by script, p. 201 a root, …); sample 2 = 24 pages, 2 ERRORs, 4 MINORs. **Total 48 pages, 6 ERRORs (5 repaired), 9 MINORs (all repaired).** Not repaired: p. 299, Kannada prose that the supplied text quotes as a Sanskrit block (the same fault as pp. 41, 89–99, 271, 320, 629; the translation stands above the block).

### 2.3 Nov 28 — PDF and contents

- **05:10** (`bca0c0daa`): English review PDF of **1,162 pages** (`vol28/pubcfg.json` with placeholders for press, year and imprint; `cleanup_remarks.py 28 all`: 0 removals — its "session" kind would have taken the final `**Progress note:**` line, so the shared tool now leaves it). `pdf_check` passes.
- **08:24** (`5bcd2c633`): **English contents page from the user's scan of the original contents** (`contents_src/`, 4 pages vi–viii and the page before; 31 sūktas, 126 rows; doubtful readings listed in `contents_src/NOTES.md`: incipits of sūktas 44, 48, 51 and pages 583 and 617 `ಇಳಃ`, printed 917 probably an inverted 6); the machine-read contents had been shifted and wrong. Page marks glued to the line before (143, 215, 262, 263, 335, 373, 423–427, 453–457, 576, 595) were separated by a blank line so that the contents links resolve. PDF **1,168 pages**.
- **08:49** (`c54b03498`): Kannada book rebuilt with the user's contents transcription (127 rows, 88 links, 796 pages, all 671 page marks). `BUILD_STATUS.md` (06:37 UTC) lists the English at 1,164 and the Kannada at 790 pages (earlier builds).
- **15:23–16:33:** the English contents written into the md as the standard "Table of Contents" section (119 entries, 31 sūktas, pp. 1–672, user-authorised edit) and placed after the Preface in every volume. Vol 28's English file is on `main` (`c5c6c8dc0`); it was first on `claude/vol28`.

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Source | `merge_md.py`, `extract_figures.py`, `html_pages.py`, `check_page_markers.py` |
| Word meanings | `pratipada_check.py --source`, `pratipada_apply.py` |
| Batch API | `api_front.py`, `api_batch.py plan/submit/status/collect`, `api_window.py`, `fix_split_samhita.py` |
| Checks | `check_labels.py`, `check_inline.py`, `rkheads`, accent tools, `kn_headings.py` |
| NOTE settling | `notes_resolve.py` (new shared tool, this volume) |
| Print | `volbook.py`, `build_all.py`, `cleanup_remarks.py`, `contents_to_md.py`, `publish/tools/frontmatter/make_contents_en.py` |

## 4. Layers of review

| Layer | Who / what | Effect |
|---|---|---|
| 1. Gates of `collect` | script | windows repaired one by one |
| 2. Word-meaning check | script against the Pada | 36 applied, 20 of the 56 rows not applied |
| 3. Two QA samples | Opus agents, 48 pages | 6 ERRORs, 9 MINORs; 14 repaired |
| 4. NOTE rows | default rule | 174 rows decided, none shown to the user |
| 5. The user's contents scan | transcription, English contents | 126 rows, doubtful readings flagged |

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 28 05:10 | English review PDF (no contents page of the original) | 1,162 |
| Nov 28 08:24 | English review PDF with the user's contents | 1,168 (`pdf_check` passes) |
| Nov 28 | Kannada review book (`vol28_full_Kan.pdf`) with contents | 796 (STATUS); 790 in `BUILD_STATUS.md` (earlier build) |

Press, publisher, ISBN, rights and year print as "[… to be supplied]" (PUBLICATION_TODO T27); the present-day page, thank-you page and our preface are placeholders; 168 `**NOTE**` markers still print in the review copy.

## 6. Where Vol 28 stands, and what is open (Nov 29 2026)

- Complete to p. 674; the English file has 164 lines with `**NOTE**` (checked now).
- Open: pages 162, 604 and 605 missing from the supplied text; Kannada prose quoted as Sanskrit blocks (Eighth-Aṣṭaka title page and Pīṭhike pp. 89–99, a few lines on pp. 41, 271, 320, 629); 173 Saṃhitā lines without accents (`accent_report_pages.tsv`, no `--api`); T19 asks for a review of the Kannada bhāṣya "LONG" section (703 lines) before it is left out of a PDF; T24: the contents page ix of the Kannada book awaits its own look; doubtful contents readings (incipits of sūktas 44, 48, 51; pp. 583 and 617).
- The STATUS item "Not done: merge to `main`" is out of date: `git log main` shows the English file changed on `main` by the Nov 28 contents commit.

## 7. Lessons specific to the volume

1. One batch of 112 windows for $6.91 (about $0.06 a window; STATUS), the cheapest route measured; the dispatcher still has to repair stops window by window (heading before label, block numbering off by one, picture lines that repeat blocks).
2. Kannada prose in the supplied text quoted as Sanskrit blocks cannot be told from a verse by a gate (pp. 89–99 and a few more).
3. `cleanup_remarks.py` must not remove the final Progress note (fixed in the shared tool).

## 8. Sources used

`vol28/STATUS.md`, `review/repair_log.md`, `review/page_flags.md`, `review/qa_sample*.md`, `parts/batch_costs.md`, `contents_src/NOTES.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; `docs/LESSONS.md`; git log of `vol28/`.

*Caveats.* The commit times of the collect (13:29–13:43) are the repository's, not the batch's duration. The distinction between 1,162/1,168 (English) and 790/796 (Kannada) pages is between builds; only the latest numbers of STATUS are quoted as final. The branch name `claude/vol28` is from PUBLICATION_TODO.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol28/`, `vol28/review/`, `archive/vol28/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol28/review/accent_flags.tsv` | 2026-11-26 | Vol 28: printed pp. 19-24 |
| `vol28/review/accent_report_cumulative.tsv` | 2026-11-26 | Vol 28: printed pp. 1-6 |
| `vol28/review/inline_readings.tsv` | 2026-11-26 | Vol 28: printed pp. 1-6 |
| `vol28/review/pratipada_check_source.tsv` | 2026-11-26 | Vol 28 set-up: merged supplied text (pp. 1-674), page markers, figures, volcfg, STATUS, word-meaning corrections (36); html_pages head variants |
