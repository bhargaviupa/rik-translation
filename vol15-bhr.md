# Volume 15 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol15/` (STATUS.md, README.md, CONTINUE_PROMPT.md, volcfg.json, pubcfg.json, parts/batch_costs.md, review/ with repair_log.md, qa_sample.md, page_flags.md, doubts.tsv), `docs/LESSONS.md`, `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md` (L row), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol15` (`git log` run now). "Checked now" marks what was measured again today. Where a record is missing it says so.*

## 0. What Volume 15 is

Maṇḍala 2 Sūktas 24–43 and Maṇḍala 3 Sūktas 1–6 (Second Aṣṭaka, Adhyāyas 7–8) of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā with Sāyaṇa's bhāṣya and H. P. Venkata Rao's Kannada commentary (Śrī Śāradā Press, Mysore, 1952 by `pubcfg.json`); 26 sūktas on printed pp. 1–800 (colophon on p. 800). It is the **first volume made entirely from the user's machine-read text** (no page scans were read) and the baseline of the "Vol 15 pipeline" (`tools/rv/`).

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol15_English_Translation.md` | English with three-layer Sanskrit and accents, about 2.87 MB, 24,290 lines (checked now) |
| `Rigveda_Samhita_Vol15_Kannada_Text.md` | the Kannada book made by script from the supplied text (about 3.56 MB), page markers, Maṇḍala/Sūkta/Ṛk headings added |
| `html/rig_15.md` | the supplied text: `rig_15_1.md` (pp. 2–435) + `rig_15_2.md` (pp. 436–800) merged losslessly |
| `volcfg.json`, `pubcfg.json`, `own_preface.json`, `contents_en.json`, `contents_fixes.json`, `frontmatter_en.json` | configuration, print settings, front-matter data |
| `review/` | doubts, accent reports, QA sample, page flags, repair log, review PDFs |
| `parts/batch_costs.md` | 259 lines of window log |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 5 09:31–09:55 | folder, `tools/rv/batch.py new`, supplied text, dispatcher prompt |
| 2. Translation | Nov 5 09:59–18:22 | 258 windows ("printed pp. N–M" commits), pp. 2–800, in one working day |
| 3. Print pilot | Nov 8 | front matter from the user's scans; first PDFs |
| 4. Repairs and QA sample | Nov 9 | 500 inline quotations converted, headings, accents, 12-page QA sample |
| 5. User's in-depth review, round 1 | Nov 9 | translated front matter, footnotes, abbreviations corrected |
| 6. Merges and shared passes | Nov 9–28 | md files merged, labels, references, Pīṭhike, contents, own preface |

## 2. Chronology

### 2.1 Nov 5 — set-up and translation

- **09:31:** `vol15/` created with `tools/rv/batch.py new` (config, folders, empty English and Kannada files). **09:35:** the user's two markdown files (`rig_15_1.md` pp. 2–435, `rig_15_2.md` pp. 436–800, base64 images stripped) set as source; `html_pages.py` got robust page numbering (running-head numbers slipped by OCR are corrected from the sequence). **09:55:** dispatcher prompt `CONTINUE_PROMPT.md`.
- **Method (CONTINUE_PROMPT, README):** `batch.py prep 15` makes a window of 3 printed pages (`vol15/work/wPPPP/`: `kn.md` by script from the supplied text, `numerals.txt`, `pages.json`, `PROMPT.txt`); the translator writes only the English chunk (Sanskrit blocks placed by `[[bN]]`, inline Sanskrit as `⟦Kannada⟧`; never typed Devanagari/IAST); `batch.py build/check/commit` add Devanagari, IAST and accents, run the gates and append the English and Kannada chunks together. Accented Saṃhitā reference in `refs/mandala/`. Branch `claude/vol15`.
- **Who translated:** the prompt describes a fresh Sonnet agent per window; STATUS.md and the cost log (rows such as "standing agent af1667 batch126") say a **standing single Sonnet agent** did one 3-page window per batch (about 257 windows). The two descriptions both appear in the records; the window log shows the standing agent for the later rows.
- **Pace (commits counted now):** first window pp. 2–5 at 09:59, last (p. 800, FINAL) at 18:22: 258 "printed pp." commits, about 34–43 per hour with a pause around 14:00. Cost log: pp. 2–5 98,524 tokens and 1.5 min; later rows mostly "n/a" (STATUS: standing agent about 11–27k tokens per batch, early lines n/a).
- **Dispatcher checks:** after every window `git log -1`, one progress note, no `XXX` placeholder; a few repairs by hand were committed with the cost lines (Nov 5 17:45, 17:57: one empty inline line on p. 710, a placeholder in p. 743).
- **Gaps and hand-fixes recorded in STATUS metrics:** about 40 merged page heads (a page without a running head merges into the page before), about one garbled label per Ṛk, about one stray line per 3 pages, hyphen joins in most windows (not counted); 3 known gate failures (a false report in batch 121, an `XXX` placeholder, an empty inline segment) and 1 silent failed edit.

### 2.2 Nov 8 — first print pipeline

- **Nov 8 11:42–11:50:** the user supplied the front-matter scan PDF (15 pages): cover, title, portrait, permission page, board, preface, contents, abbreviations; images in `publish/assets/vol15/fm_NN.jpg`. New reusable tools (`fm_extract`, `contents_parse`, `volbook.py` + `pubcfg.json`) built the English and Kannada PDFs; printed contents typeset like the original and checked item by item against the scan: all 159 numbers match, "443" (Jātavedas) is as printed (`review/contents_check.md`). No front matter is translated by the user's first decision.
- **Nov 8 11:55:** `CLAUDE.md` rewritten as the general instruction file; this volume's state moved to `STATUS.md`.

### 2.3 Nov 9 — repairs, QA sample, review round 1

- **04:19 repairs** (logged in `review/repair_log.md`): 500 leftover multi-line `⟦Kannada Sanskrit⟧` quotations converted to Devanagari + IAST by `tools/rv/repair_inline.py` (and `convert.py` now joins such lines); the headings `## Sūkta 39` and `## Sūkta 40` that the windows had not written were inserted; 26 sūkta and 276 Ṛk headings added to the Kannada file by `kn_headings.py` (one printed line reads "ಸೂಕ್ತ—೫" where the sequence says Sūkta 28, kept as supplied, logged WARN); accent report regenerated with printed pages (57 Saṃhitā lines unmatched + 1 partial).
- **04:22 QA sample:** 12 printed pages, one per stratum of about 66 pages (28, 69, 138, 220, 296, 334, 405, 482, 577, 626, 676, 771), read by a separate Opus reviewer (read-only, not told what to expect), English against Kannada. Result: **no ERROR**, four minor points repaired (p. 138 a paraphrased Sanskrit gloss now quoted; p. 296 a Kannada misprint and "called/brought"; pp. 330–344 the running head "Aṣṭaka 4" read as Anuvāka 4 on 8 pages; p. 577 printed "ಯುಕ್ತಿ" for "ಋಕ್"). The report itself says 12 of 800 pages cannot prove the rest error-free and suggests a second sample of about 25 pages on Special Topics pages (not run).
- **04:28:** lessons log (`docs/LESSONS.md`, items 1–24 come from Vol 15) and a finishing-a-volume checklist added.
- **04:43:** the two md files merged into `html/rig_15.md` by `tools/rv/merge_md.py` (refuses unless the page split equals the union of the originals).
- **09:31 review round 1 (the user's reading of the English PDF):** board of scholars translated; contents and list of abbreviations translated with this book's page numbers; separate sūkta index removed; Om at the top of p. 1; "Introduction" on its own page; remarks moved to footnotes (later superseded); a sentence cut at the p. 1/2 turn repaired; reference abbreviations corrected with `refs_fix.py` after the user's reading of the print: ಸಿ.→Ni., ಮಿ./ಮ./ಪು. ಸಂ.→Ṛ. Saṃ., ಇ. ಬ್ರಾ.→Ai. Brā. (Kannada lines 239, English lines 63 + 52). The abbreviation "si" for "ni" had run through about 350 lines (`docs/ERROR_KINDS.md` H12).

### 2.4 Nov 12–28 — shared passes

- **Nov 12:** `check_labels.py` found four Sanskrit blocks one place off on pp. 237–238 (Sūkta 34 Ṛk 6); put in place by hand and logged.
- **Nov 18:** reference names made uniform by the one list (`refs_apply.py`: en deva 23, en kannada 6, en latin 74, en latin-twin 20, kn kannada 34).
- **Nov 24:** word-meaning check against the reference Pada text (`review/pratipada_check_source.tsv`, 2,329 lines checked now).
- **Nov 25:** review PDFs moved to `vol15/review/`. **Nov 26:** further reference unification (kn kannada 2).
- **Nov 28:** own-preface skeleton (`own_preface.json`); the volume's Pīṭhike translated and inserted in English and Kannada (`api_front.py`, 0 NOTE rows); the English contents written into the md as a standard section (185 entries, 26 sūktas, pp. 1–790); Preface moved to the top; Kannada review PDF (865 pages).

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Window pipeline | `tools/rv/batch.py` (new, prep, build, check, commit, audit), `html_pages.py` (page split), `html_to_kn.py`, `convert.py`, `check_inline.py`, `merge_md.py` |
| Sanskrit layers and accents | `publish/tools/translit/add_iast.py`, `publish/tools/accents/accent_volume.py`; reference verses in `refs/mandala/` |
| Repairs | `repair_inline.py`, `kn_headings.py`, `refs_fix.py` (then `refs_apply.py`), `check_labels.py` |
| Front matter and print | `publish/tools/frontmatter/fm_extract.py`, `contents_parse.py`, `contents_to_md.py`, `publish/volbook.py`, `build_all.py`, `printfix.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Per-window gates (`batch.py check`) | every window | 3 known gate failures |
| Volume-wide inline check (`check_inline.py`, Nov 9) | whole volume | 39 mismatching segments from early windows (`review/inline_mismatch.tsv`, 40 lines checked now) |
| QA sample, Opus reader | 12 pages | 0 errors, 4 minor, repaired |
| User's review round 1 | PDF, front matter, abbreviations | see 2.3 |
| Reference passes | whole volume | Nov 18 and Nov 26 |
| Page-order flags (`review/page_flags.md`) | 7 places | see 6 |

Not done: a second QA sample, any second-pass reader, the user's reading of the 118 `[?]`.

## 5. The publication line

English review PDF `vol15/review/vol15_full_Eng.pdf`: **1,104 pages** (BUILD_STATUS, built Nov 28 01:59 UTC; `[?]` 81, `[sic]` 105, "as printed" 106, "as supplied" 689 still printed). Kannada review PDF `vol15_full_Kan.pdf`: **865 pages**. Nov 8–9: first builds with the user's front-matter scans (Guruji and "present day" pages kept by decision). The imprint of `pubcfg.json` is a placeholder until the user decides. No final copy.

## 6. Where Vol 15 stands, and what is open (Nov 29 2026)

- **Text complete** through p. 800; front matter other than the Pīṭhike not translated.
- **User's list (STATUS):** the 118 `[?]` (`review/doubts.tsv`); the 39 inline Sanskrit segments needing the scan; `page_flags.md`: **real p. 235 missing** from the supplied text (p. 235 file page is a copy of p. 237), possible gap after p. 330 (Sūkta 37 Ṛk 6 Special Topics), truncated lines pp. 495–496, p. 527 reference "(೨. ೩-೭)", p. 303 head missing; the 57 unmatched Saṃhitā accent lines; publisher/ISBN/permission text; a second QA sample.
- Further abbreviations that may be misread (ಭಾ. ಉ., ಕೃ. ಸಂ., ತ್ರೈ. ಬ್ರಾ., ಕಥ.) need the user's reading.
- Printed contents entries whose page goes down (kept as printed): PUBLICATION_TODO lists Vol 15 (538 → 443).
- The old-form remarks ("as supplied" 689 and "as printed" 106 lines still show in the English PDF) are not cleaned (the clean-up of Vol 1 has not been run here; T19 flags the Vol 15 bhāṣya as a `LONG` section).
- REQUIREMENTS L row: "baseline of the older html form; front matter built in the old order".

## 7. Lessons specific to Vol 15

Items 1–24 of `docs/LESSONS.md` come from Vol 15, among them: a misspelled running head merges two printed pages (about 40 pages, now handled by `html_pages.py`); inline Sanskrit must be copied from `kn.md` and checked per window (39 mismatches found afterwards); several md files must be merged by a lossless tool; the front matter comes from the volume's own scans; multi-line `⟦ ⟧` quotations were left unconverted in 500 places. STATUS defines the "baseline" metrics (257 windows, 800 pages, 118 `[?]`, 39 inline mismatches, 57 accent lines) that later volumes were to beat.

## 8. Sources used

`vol15/STATUS.md`, `README.md`, `CONTINUE_PROMPT.md`, `volcfg.json`, `pubcfg.json`, `parts/batch_costs.md`, `review/repair_log.md`, `qa_sample.md`, `page_flags.md`, `contents_check.md`; `docs/LESSONS.md`, `ERROR_KINDS.md`, `REQUIREMENTS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; `git log -- vol15` (258 window commits and the dates above counted now).

*Caveats.* Token costs are recorded for the first window only. The records disagree about fresh agent per window or one standing agent. Hours of the window commits are the repository's timestamps. The page counts of the PDFs are from BUILD_STATUS, not rebuilt; line and byte counts of the two main files and the line counts of the review lists were measured now.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol15/`, `vol15/review/`, `archive/vol15/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol15/review/accent_report.tsv` | 2026-10-28 | Vol 4: set up numeral-pass folder (README, state, runbook, log, tools, review/scans placeholders) |
| `vol15/review/accent_report_pages.tsv` | 2026-11-09 | Vol 15: multi-line Sanskrit quotations converted, Sūkta 39/40 headings, Kannada headings (kn_headings.py), accent report regenerated with pages, conve |
| `vol15/review/contents_kn_blocks.json` | 2026-11-09 | Vol 15 review round 1: translated front matter (board, preface, contents with this book's page numbers, abbreviations), remarks as footnotes, Introduc |
| `vol15/review/refs_applied.tsv` | 2026-11-18 | Vol 15: reference names made uniform by the one list (refs_apply: en deva 23, en kannada 6, en latin 74, en latin-twin 20, kn kannada 34) |
