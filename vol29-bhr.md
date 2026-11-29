# Volume 29 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol29/STATUS.md`, `vol29/review/repair_log.md`, `vol29/parts/batch_costs.md`, `vol29/review/qa_sample*.md`, `vol29/review/contents_check.md`, `docs/LESSONS.md` (Vol 29 entries, lines 155–156, 190–196), `PUBLICATION_TODO.md` (T23, T24, T27, entries of Nov 26 and 28), `publish/BUILD_STATUS.md` and the git history of `vol29/` (247 commits, Nov 25, 26 and 28 2026; `git log --reverse` run for this report). Where a record is missing it says so. Re-measured now: file sizes and the `**NOTE**` line count.*

## 0. What Volume 29 is

Part 29 of the 1949–52 Kannada edition (Jayachamarajendra Vedaratnamala no. 29, printed Mysore 1954, preface dated 22-12-1954): Aṣṭaka 8 adhyāyas 3–4 = **Maṇḍala 10, Sūktas 72–94** (among them the Viśvakarma and Puruṣa sūktas, as the preface says). Printed pp. 1–1024; title pages, board of scholars, preface, contents and abbreviations stand before p. 1. Made **from the user's machine-read text** (three markdown files; no scans, no numeral file) by **Sonnet agents** (no Batch API). Files in `vol29/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol29_English_Translation.md` | the English (3,566,044 bytes, checked now); ends `Done through printed p. 1024` |
| `Rigveda_Samhita_Vol29_Kannada_Text.md` | the Kannada book (4,662,005 bytes), 1,024 page markers |
| `html/rig_29.md`, `html/figures/` | the joined supplied text (912 pages read by the splitter), 53 pictures |
| `review/` | `notes.tsv` (495 rows), `notes_resolved.tsv`, `decided_by_default.tsv`, `reference_guesses*.md/tsv`, `refs_applied.tsv`, `kn_refs_applied.tsv`, `repair_log.md`, `contents_check.md`, `qa_sample.md` … `qa_sample_4.md`, accent reports, `removed_remarks.tsv`, `open_readings.tsv`, `vol29_full_Eng.pdf`, `vol29_full_Kan.pdf` |
| `parts/` | `batch_costs.md`, `accent_api_costs.jsonl` |
| `contents_src/`, `contents_en.json`, `pubcfg.json` | the user's contents scan and print settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 25 01:56 | the user's three files joined by hand (the merge tool refused), page markers, volume prepared |
| 2. Translation by agents | Nov 25 01:59 – 10:48 | 52 batches, printed pp. 1–1024 |
| 3. Finishing | Nov 25 13:45–13:49 | page markers repaired (all 1,024), preface installed, contents check, Kannada headings |
| 4. QA, references, accents | Nov 26 01:14 – 13:25 | four Opus QA rounds, references settled, accents, NOTE default rule |
| 5. English review PDF | Nov 28 05:20 – 08:24 | build 03 and 04, contents from the user's scan, then the new contents design |
| 6. Kannada book | Nov 28 | rebuilt with the user's contents transcription |

## 2. Chronology

### 2.1 Nov 25 01:56 — set-up

- **Source** (STATUS "Source and inputs"): the user supplied three machine-read markdown files on Nov 25 (`rig_29_1.md` front matter and pp. 1–386, `rig_29_2.md` 387–786, `rig_29_3.md` 787–1024; the files are not kept). Changes to the text, and nothing else: 53 pictures moved by `extract_figures.py` (the first two, title page and inner title, kept for the PDF); converter footers (`Pages: 400/400`, `238/238`) and `Markdown source` lines removed; **`merge_md.py` refused** (the seams at pp. 386/387 and 786/787 read differently from the files alone), so the files were joined by hand, each seam keeping its `---` page separator; `<!-- page 1 -->` inserted before the body title (line 417). `check_page_markers.py 29` (new tool, commit `6c4aa2215`): 1,024 chunks = 1,024 printed pages. The page splitter read 912 pages; 112 printed pages had no readable running head (listed in STATUS).
- **Prompt and conventions:** `docs/prompts/VOL29_AGENT_PROMPT.md`, `volcfg.json` as Vol 24.

### 2.2 Nov 25 01:59 – 10:48 — translation by Sonnet agents

- **52 agent batches**, one agent per three windows (sometimes two or four: batch 51 had four windows pp. 982–1009, batch 52 two windows pp. 1010–1024), one at a time, with a cost line committed after each (`Vol 29: batch N cost line`). Window dirs: 152.
- **Pace:** batch 1 (pp. 1–20) committed 02:03; stage checks at p. 193 (03:00), p. 380 (05:36), p. 556 (06:38), p. 774 (07:48), p. 981 (10:37); a gap between 07:48 and 09:42 (batch 41 ends "usage limit at the end"); batch 24 "interrupted by a container restart"; the volume was finished at **10:48** (`41aaf6178`).
- **Tokens** (`parts/batch_costs.md`, `STATUS.md`): **10,284,913 agent tokens in the 50 batches with a figure** (batches 24 and 41 lost theirs), about 10k a page; per batch 139k–227k (e.g. batch 1: 192,517 tokens, 13 tool uses, 5.8 min; batch 51: 227,184). The preface agent used 76k tokens (LESSONS).
- **Problems met** (LESSONS lines 155–156; `repair_log.md`):
  - **Displaced page p. 321**: it holds verse 10.85.35 (Sūryā hymn) inside Sūkta 83; Sūkta 83 Ṛk 1 has no Pratipadārtha/Bhāvārtha/English in the supplied text. The gate "Ṛk headings out of order: 1, 35, 2, 3" stopped w0317; **user decision (Nov 25)**: the verse is headed as a bold `**Verse 35**` line and `batch.py` was changed to add no Ṛk heading under such a line (commit `dfa0b30ae`, 05:36); a spurious Ṛk 2 was removed.
  - `batch.py fix` now appends a page it marks to `pages.json` (agents had edited `pages.json` by hand, unlogged, in more than ten windows because garbled running heads such as `534`, `542`, `ಋಗೇದ… 643` are not recognised).
  - Repairs by the dispatcher: a sentence that had lost words (p. 417, Ṛk 30 Special Topics); a Pratipadārtha entry split by a page break (pp. 520/521); the Ṛk 9 heading/marker order on p. 553 (the build had added a second heading `Ṛk 10` for the verse block); a stray heading.
  - p. 588 repeats p. 586 in the supplied text.
- **Result:** 1,018 English blocks = 1,018 Kannada blocks (`check_labels.py 29`), Sūktas 72–94 all present, Ṛk headings 1…n without a gap (two displaced verses are bold `**Verse N**` lines); **930 `**NOTE**` and 144 `**GLOSS**` marks** at the end of the run.

### 2.3 Nov 25 13:45–13:49 — finishing checklist

`check_page_markers.py`: before, 1,018 markers, **missing 167, 311, 447, 987, 1019, 1020**; marker 238 moved from the footnote of p. 237 to the real start of p. 238; all 1,024 present afterwards. **Preface** (ಪೀಠಿಕೆ, source lines 104–133) translated by one agent and installed. `refs_fix.py`: one English line (Si. → Ni.). `kn_headings.py` changed in the shared tool (a Ṛk heading carrying NOTE counts; a `**Verse N**` line counts as a label only when its Saṃhitā block follows; first run refused with 309 labels against 304 headings): **23 sūktas and 309 Ṛk headings** written into the Kannada file. Contents check (`contents_check.md`): 21 of 23 pages equal, sūktas 77 and 84 one page earlier (Sāyaṇa's introduction ends the previous page; not a fault). Accent report in report mode only (OK 1, OK_PART 3, NOMATCH 147).

### 2.4 Nov 26 — QA, references, accents

- **QA, four rounds of 24 pages by Opus agents** (`qa_sample.md` … `qa_sample_4.md`; 96 pages): 1 + 1 + 1 + 1 = **4 ERRORs, 17 MINORs**, all repaired and logged. The ERRORs were again numbers and attribution (p. 573 speakers reversed; a printed "೨ನೇ" given as "12" on p. 585; p. 900 a Śatapatha quotation stopped too early, completed by script; p. 745 a reference guessed as Pa. Brā. 3-8-11 that is Bṛ. U. 3-8-11 — a guess the user had confirmed in a list, proved wrong by QA).
- **References:** `refs_apply.py 29 --write` (05:19) and the NOTE settling. 39 NOTE marks whose only question was an abbreviation now in `rv/references.tsv` removed (→ `notes_resolved.tsv`); a **guess list** `reference_guesses.md` made (05:28) and, on the user's "All are correct", **148** reference NOTEs settled in the English (numbers unchanged); later High/Medium lines applied: 22 more in the English and 95 in the Kannada file; reference forms unified (A. Ve. → Ath. Saṃ. 38, Tā. Brā. → Pa. Brā. 4, Īśa. → Īśa U. 2, Cha. U. → Chā. U. 4, …); the repo-wide unification at 06:15 (`6cf119bfc`) used the same list (runs: en Devanagari 14, Latin 173, Kannada 168; Kannada 23).
- **06:45:** user: "apply the default to the misprint NOTEs": **230** marks removed, rows to `decided_by_default.tsv` (English kept).
- **06:46–06:48:** accents ("do it"): `accent_volume.py 29 --write` 4 lines (11 marks, U+0951/0952 only), then `--api --write --budget 1` for the 147 lines the script could not match: 6 requests to claude-sonnet-5-5, **$0.24**, 67 of 147 lines (99 marks); letters unchanged; 80 lines stay without accents.

### 2.5 Nov 28 — PDFs and contents

- **05:20** (`90e9441f3`): English review PDF, build 03, `pubcfg.json` minimal; three sūkta headings (74–76) glued under a text line (no blank line before them) separated, so the book had lacked three headings and their contents anchors.
- **06:19** (`9bc4dc90d`): English contents from the user's scan (`contents_src/cont-29.pdf`, pp. iv–viii and xi; Kannada transcription `contents_kn.md` corrected on the image; `make_contents_en.py` → `contents_en.json`; 182 entries, 23 sūktas), build 04, **1,528 pages**. The printed contents numbers 882 and 986 (page numbers that go down) were read on the scan and kept as printed; the press of the original — "Printed by K. Venkatasubbiah at Sree Vinayak Printing Works, 550 Old Agrahar, Mysore" — was found in the colophon of the contents scan (year 1954 from the preface), not yet put into `pubcfg.json` by this session.
- **08:10 / 08:24:** English rebuilt with the new contents design (borderless table, back-links) → `BUILD_STATUS.md`: **1,530 pages** (08:24 UTC), Kannada book (`vol29_full_Kan.pdf`) **1,047 pages**, rebuilt with the user's contents transcription (`826771c19`).
- **15:23–16:33:** the English contents written into the md as the standard "Table of Contents" section (177 entries, 23 sūktas, pp. 1–1007), then moved after the Preface in every volume. The `cleanup_remarks.py` removal of the closing Progress note (p. 1024) was restored by hand (shared-tool fault reported).

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Source and markers | `extract_figures.py`, `merge_md.py` (refused), `check_page_markers.py` (new), `html_pages.py` |
| Translation loop | `batch.py next/done/fix/audit` (changed for displaced verses and `pages.json`), `VOL29_AGENT_PROMPT.md` |
| Checks | `check_labels.py`, `check_inline.py`, `repair_inline.py`, `refs_fix.py`, `kn_headings.py` (changed) |
| References | `refs_apply.py`, `rv/references.tsv`, guess lists |
| Accents | `accent_volume.py` (script + `--api`) |
| Print | `volbook.py` (`no_index`, contents source), `contents_parse.py` (4-digit pages), `make_contents_en.py`, `contents_to_md.py`, `build_all.py` |

## 4. Layers of review

| Layer | Who / what | Effect |
|---|---|---|
| 1. Gates of `done` | script | VERIFIED before each commit |
| 2. Stage checks | dispatcher, every 10 batches | five STATUS entries |
| 3. QA samples | Opus agents, 4 × 24 pages | 4 ERRORs, 17 MINORs, all repaired |
| 4. User's decisions | displaced verse; "All are correct" on the reference guesses; default rule for misprint NOTEs; accents | 148 + 22 reference NOTEs, 230 misprint NOTEs, 4 + 67 accent lines |
| 5. Contents | the user's scan | 21 of 23 pages equal, rest explained |

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 28 05:20 | English review PDF, build 03 | — |
| Nov 28 06:19 | build 04 with the user's contents | 1,528 |
| Nov 28 08:24 | English review PDF, new contents design (`BUILD_STATUS.md`) | 1,530 |
| Nov 28 08:24 | Kannada review book | 1,047 |

Press, publisher, ISBN, rights and year print as "[… to be supplied]"; the preface signature runs onto the next page; 32 printed pages lose their page anchor in the built HTML (shared `printfix`, e.g. 61, 80–83, 85, 94, 115, 389, 1021) (PUBLICATION_TODO T27).

## 6. Where Vol 29 stands, and what is open (Nov 29 2026)

- Translation complete to p. 1024; 484 lines with `**NOTE**` in the English file (checked now; STATUS: 495 rows before the NOTE settling; `BUILD_STATUS` counts 492 NOTE and 144 GLOSS in the PDF).
- Open (STATUS): source defects for the user's better copy (p. 321, p. 588, the Sūkta 78 Ṛk 3 Bhāvārtha and English cut off in the print, pp. 144–146; a stray Tamil line on many pages; garbled references and Sanskrit in many places); **144 GLOSS markers** (quotations without a Kannada meaning, to be filled from our own edition); the cause of 12 broken `( (*…‖ (*)` brackets (repaired by regex; the cause in `tools/rv/` not found, LESSONS); inline Sanskrit written in Latin letters in w1010, w1017 and others; Ṛks headed by order with a NOTE where the print gives no number; two QA notes for the editor (p. 188 `ಅಶಿಥಿಲ`, p. 95 `ಇರುಚಿ`); front pages and press/year placeholders.

## 7. Lessons specific to the volume

1. A displaced printed page needs a rule, not a patch (bold `**Verse N**` and no Ṛk heading), and the gate must know it.
2. Agents wrote `pages.json` by hand in ten windows; the fix tool must do it.
3. QA still finds numbers and attribution; a gate cannot (sample size 24 + 24 finds them).
4. A reference guess confirmed wholesale can still hide one wrong (p. 745).
5. Agent route: about 10k tokens a page (Vol 26: about 9.5k), 52 batches in about nine hours of commits.

## 8. Sources used

`vol29/STATUS.md`, `review/repair_log.md`, `parts/batch_costs.md`, `review/qa_sample*.md`, `review/contents_check.md`, `contents_src/NOTES.md`; `docs/LESSONS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; git log of `vol29/`.

*Caveats.* The record gives batch tokens for 50 of 52 batches; the sum is STATUS's. The text of the user's confirmations ("All are correct", "Unify where you can", "Accents: do it") is quoted from the repair log. The English PDF page counts differ by build (1,528 / 1,530); the later is from `BUILD_STATUS.md`.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol29/`, `vol29/review/`, `archive/vol29/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol29/review/accent_flags.tsv` | 2026-11-25 | Vol 29: accent report files left by the stopped w0317 done (window not yet committed) |
| `vol29/review/accent_report.tsv` | 2026-11-25 | Vol 29: printed pp. 1-6 |
| `vol29/review/accent_report_cumulative.tsv` | 2026-11-25 | Vol 29: printed pp. 1-6 |
| `vol29/review/accent_report_pages.tsv` | 2026-11-25 | Vol 29: finishing checklist — contents check, accent report, kn headings (kn_headings.py handles NOTE headings/displaced verse), logs |
| `vol29/review/inline_mismatch.tsv` | 2026-11-24 | Vol 23 finishing checklist (part 1): accent report (+ --api), page flags, inline check, lessons |
| `vol29/review/qa_sample_2.md` | 2026-11-26 | Vol 29: QA round 2 repairs, STATUS metrics, publication list, lessons |
| `vol29/review/qa_sample_3.md` | 2026-11-26 | Vol 29: QA round 3 report (in progress, written by the Opus agent) |
| `vol29/review/reference_guesses_full.md` | 2026-11-26 | Vol 29: reference guesses with complete names and Kannada as printed |
