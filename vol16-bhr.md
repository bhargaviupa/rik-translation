# Volume 16 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol16/` (STATUS.md, AGENT_BRIEF.md, CONTINUE_PROMPT.md, volcfg.json, parts/batch_costs.md and bhashya_costs.md, review/ with repair_log.md, qa_sample.md, remarks_removed.tsv, notes.tsv, bhashya lists, trial/report.md), `docs/LESSONS.md` ("V16" lessons), `docs/REQUIREMENTS.md` (L row, U12), `PUBLICATION_TODO.md` (T14, T19), `publish/BUILD_STATUS.md` and the git history of `vol16` (`git log --all` run now). "Checked now" marks what was measured again today. Where a record is missing it says so.*

## 0. What Volume 16 is

Maṇḍala 3 Sūktas 7–39 (Third Aṣṭaka, Adhyāyas 1–2) of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā with Sāyaṇa's bhāṣya and H. P. Venkata Rao's Kannada commentary; printed pp. 2–884 (final colophon on p. 884). Printed p. 1 is not in the supplied text. Made from the user's machine-read text by the Vol 15 workflow; no scans, no numeral file.

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol16_English_Translation.md` | English, about 3.64 MB, 28,566 lines (checked now) |
| `Rigveda_Samhita_Vol16_Kannada_Text.md` | the Kannada book by script, about 4.31 MB |
| `html/rig_16.md` | supplied text (`rig_16_1.md` pp. 2–423 + `rig_16_2.md` pp. 424–884), `html/figures/` the 10 pictures of blocks the reader could not read, `html/HEAD_FIXES.md` |
| `AGENT_BRIEF.md`, `CONTINUE_PROMPT.md` | the user's brief and the dispatcher prompt |
| `bhashya_en/` | the English of Sāyaṇa's bhāṣya, one file per sūkta, 33 files (a by-product, see 2.5) |
| `trial/` | a script-only trial conversion to the Vol 17 conventions (report only) |
| `review/` | accent reports (also cumulative), doubts, QA sample, remarks removed, NOTE list, bhāṣya notes and readings |
| `parts/` | `batch_costs.md` (277 lines), `bhashya_costs.md` |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 5 14:36–14:55 | supplied text part 1 and its 10 pictures stored; scaffold, agent brief, kickoff prompt |
| 2. Translation | Nov 9 (per the commits), branch `claude/vol16-translate` | 273 windows of 3–4 pages, one fresh Sonnet agent each, pp. 2–884 |
| 3. Merge into main | Nov 11 09:47 | the translation merged at the user's request |
| 4. Conversion to the Vol 17 layout (safe subset) | Nov 12 | 875 running-head remarks etc. removed by script; then all "as supplied" comments dropped |
| 5. Glosses, references | Nov 18–26 | 9 glosses marked, reference names unified |
| 6. English of the bhāṣya (T14) | Nov 18–19 | all 33 sūktas, Fable and Sonnet agents, with second readings |
| 7. Pīṭhike, contents, Kannada PDF | Nov 28 | front matter in the md; Kannada review PDF (1,007 pp.) |

## 2. Chronology

### 2.1 Nov 5 — set-up

- **Nov 5 14:36–14:55:** `rig_16_1.md` (Maṇḍala 3, with 10 embedded pictures) stored "for the Vol 15 workflow"; scaffold (config, files, `AGENT_BRIEF.md`, figure index) and the kickoff prompt for a dispatcher session. The brief was the user's: window of printed pages, `kn.md` repaired without changing letters, pictures to be looked at by the translator, no replacement of characters to pass a check, printed English of each Ṛk reproduced with misprints marked `[sic]`.
- A later lesson: the user's brief was not consulted when the dispatch prompt was written, and **the pictures were missed for 55 windows**; six pictures (figures 2559, 4373, 5604, 5779, 5788, 8699) were then read in one pass (STATUS, open item 1).

### 2.2 Nov 9 — the translation (273 windows)

- **Record in git:** the translation was done on branch `claude/vol16-translate`. The history visible now has the first translation commit at **Nov 9 03:50** ("printed pp. 2–10 translated (Sūkta 7 Ṛks 1–2) … re-based on the new main/claude/vol16"), then 38 window commits to pp. 79–82 at 04:33, plus about 60 "cost log" commits between 04:00 and 05:00. The main-line history carries these about 40 window commits only: the merge message (Nov 11) says "main's history differs from the branch's (main was re-rooted), so the `vol16/` tree of branch `claude/vol16-translate` replaces the older p. 131 copy on main". **The individual commits of windows after about p. 82 are therefore not in the history I could read**; the dates of the other windows are not recoverable from git. STATUS.md and `batch_costs.md` (277 lines, one per window, last "pp.883–884 volume end") are the record.
- **Method (STATUS):** Vol 15 workflow; one **fresh Sonnet agent per window** of 3 (sometimes 4) printed pages; the dispatcher verified each commit and appended the cost line; `tools/rv/html_to_kn.py` was changed on this branch (labels with a trailing full stop or a one-letter OCR slip recognised). Window prompts grew during the volume: standard labels only; `check_inline` before commit; accent regex checks; `--max-doubts` is the sum of both files; never remove a `[?]` to meet the count; read the pictures.
- **Cost:** tokens were not recorded by the harness per window; the agents' own counters gave about 115–225k per window (STATUS). The first rows of the log show 121,013 tokens for pp. 2–5 and 122,543 for pp. 6–10.
- **Accents:** the build's accent step sometimes left a Saṃhitā block unaccented; the dispatcher ran `publish/tools/accents/accent_volume.py 16 --write` after each window and kept `review/accent_report_cumulative.tsv`. 24 MANUAL changes (doubled pluta digits, marks after a virama, a doubled mark) are logged in `review/repair_log.md`.
- **Recurring hand-fixes (STATUS metrics):** by far the most frequent were line-end hyphen joins inside Sanskrit blocks (5–20 per window); then garbled Saṃhitā/Pada/bhāṣya/Pratipadārtha/Bhāvārtha labels, merged running heads, Anuvāda/sūkta data lines inside the introduction block, Latin letters and foreign digits (Telugu digits in references) inside Sanskrit, stray page numbers, Saṃhitā blocks split across a page break. Three misread running-head numbers (344, 347, 348) were corrected (`html/HEAD_FIXES.md`).
- **Defects found and repaired the same day** (repair log): an over-long `⟦ ⟧` segment on p. 475 (16,811-byte paragraph swallowed Kannada prose of pp. 473–475; replaced by 5 paragraphs); 116 doubled `(*x*) (*x*)` IAST pairs removed; a reference note expanded from memory reduced to the printed form (pp. 417–419).
- **End:** the progress note reads "Done through printed p. 884 (FINAL)".

### 2.3 Nov 9–12 — checks, merge, layout change

- **Nov 9:** a leftover multi-line quotation repair (`repair_inline.py`: 4), a read-only **Opus QA sample of 36 pages** (stratified prose pages, Special Topics pages, extras): **2 ERRORs** (p. 77, shortened quotations, repaired in commit 103a321c) and 8 MINORs left open (`review/qa_sample.md`); about 60 references all matched. `check_inline.py` over the volume found **74 segments** that do not match `kn.md` (`review/inline_mismatch.tsv`; the cause was not analysed).
- **Nov 11 09:47:** merged into `main` at the user's request. The Vol 16 branch's lessons were added to `docs/LESSONS.md` under "V16" labels (33–43: over-long `⟦ ⟧` segments, pipes hiding gate failures, the build rewriting the accent report, throwaway expanders written by every agent, Telugu digits, accent script faults, missing headings found at volume end, a vacuous accent scan from window 238, missing repair-log entries, doubled empty labels).
- **Nov 12 04:44:** a trial (`tools/rv/to_note_style.py 16`, output in `vol16/trial/`, volume untouched): turning every remark into `**NOTE**` gave 2,812 marks (3.2 a page against 0.5 in Vol 17) and left 599 Kannada words and 130 remark-like phrases, so only the safe subset was chosen by the user.
- **Nov 12 05:16 (`--easy --write`, logged):** 875 running-head remarks, 88 process remarks and 565 bare "as supplied" tags removed (`review/remarks_removed.tsv`); 302 Gists shown as Gists; sub-headings for every part of a Ṛk (528 label spellings standardised); transliteration under the bhāṣya block removed (2,028 lines); Pratipadārtha one word per line; Kannada digits to Latin; 17 `[?]` now `**NOTE**` (rows in `review/notes.tsv`). Checked by script: all 5,341 Sanskrit block lines identical before and after; 313 Saṃhitā labels = 313 sub-headings; Ṛks numbered 1…n in all 33 sūktas; `check_labels.py` 0 misplaced of 1,001 compared.
- **Nov 12 10:52 (`--drop-phrase --write`, user decision):** all comments containing "as supplied" removed: 681 remark paragraphs, 937 comments inside sentences, 212 parenthetical tags cut, 107 tags or clauses cut in running text; the file fell from about 407,500 to 361,500 words. **Later found:** about 70 sentences with broken punctuation (REQUIREMENTS Part G, PUBLICATION_TODO U12: repair them or undo the removal), because removal by pattern damaged sentences; the lesson recorded is "any further removal is done one kind at a time with a read sample".

### 2.4 Nov 18–28 — shared passes

- **Nov 18:** 9 labelled glosses replaced by `**GLOSS**` (gloss session; 2 labelled lines left); reference names unified (`refs_apply.py`: en deva 117, en latin 415, en latin-twin 25, kn kannada 262, places 4; then 40 more in a second run for the Kannada "ಪು. ಸಂ." the first run held).
- **Nov 24:** word-meaning check (`review/pratipada_check_source.tsv`, 1,607 lines checked now). **Nov 26:** reference unification.
- **Nov 28:** Pīṭhike (roman pp. i–xiv) added in English and Kannada (`api_front.py`, $0.385, 10 NOTE rows); English contents section written into the md (127–128 entries, 31 sūktas, pp. 1–872, as the repair log states, written three times); preface scan page marks set (Vol 16 among them); Kannada review PDF with the printed contents page.

### 2.5 Nov 18–19 — the English of the Sāyaṇa-bhāṣya (T14, by-product book)

The bhāṣya blocks were rendered sūkta by sūkta (`bhashya_en/`, Devanagari, IAST and English with a readings log; reader built by `publish/bhashya_book.py`). Cost log `parts/bhashya_costs.md`: 3.7–3.31 by one "Fable" agent per 3–5 sūktas (rows with recorded counts sum to 1,986,009 tokens; 3.27–3.29 needed a second reading, 10 corrections), then 3.32–3.39 by **Sonnet agents** (1,704,424 tokens summed from the rows), then second readings by Fable agents of 3.32–3.33 (104 corrections, 33 changing the sense), 3.34–3.36 (55 corrections, 18 sense) and 3.37–3.39 (83 corrections, 22 sense; tokens not reported); the dispatcher also corrected an attachment error in 3.39 Ṛk 7; a second reading of the eight Sonnet sūktas gave **242 corrections** (Nov 19 06:01). Result: 33 of 33 sūktas, 185 questions (`bhashya_notes.tsv`, 175 lines checked now) and 2,352 readings (`bhashya_readings.tsv`, 2,413 lines checked now). The run was paused on Nov 19 for the user's choice of model after reading the Sonnet sūktas (PUBLICATION_TODO).

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Window pipeline | `tools/rv/batch.py`, `html_pages.py`, `html_to_kn.py`, `convert.py` (markers `⟦START~~END⟧` resolved there after agents had written at least 8 home-made expanders), `check_inline.py` |
| Accents | `publish/tools/accents/accent_volume.py`, `accent_report_cumulative.tsv` |
| Repairs | `repair_inline.py`, `kn_headings.py` (accepts the OCR slip "ಸುಂಡಲ"), `check_labels.py`, `rkheads` |
| Layout conversion | `tools/rv/to_note_style.py` (`--easy`, `--drop-phrase`) |
| Bhāṣya book | `publish/bhashya_book.py`, `tools/rv/api_front.py` |
| Print | `publish/volbook.py`, `pubcfg.json`, `build_all.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Window gates | every window | a handful of piped/unchained gates (lessons 33–38) |
| Volume-wide inline check | whole volume | 74 mismatches listed |
| Opus QA sample | 36 pages | 2 errors repaired, 8 minor open |
| Structure check (`check_labels.py`, Nov 12) | whole volume | 0 misplaced of 1,001 |
| Bhāṣya second readings | 33 sūktas | corrections counted above |
| Reference and gloss passes | whole volume | see 2.4 |

No second-pass reader of the whole text, no join pass, and no check of the 70 damaged sentences is recorded.

## 5. The publication line

Only the **Kannada review PDF** is listed: `vol16/review/vol16_full_Kan.pdf`, **1,007 pages** (BUILD_STATUS, Nov 28 06:30 UTC; `[?]` 10; "paragraphs joined over a page turn" 127). The English PDF is not listed and STATUS says "not built (needs the front-matter scan PDF from the user)". No cover or front matter.

## 6. Where Vol 16 stands, and what is open (Nov 29 2026)

- Text complete through p. 884; the open list of STATUS: the six picture-read verses to check; 27 lines of `doubts.tsv` (28 checked now); accent differences (18 Saṃhitā lines unmatched, MANUAL rows); Printed-English references written with separators changed to pass a check (8); possible missing text at pp. 429, 247/248, 224/225, 233/234, 562/563; page numbers pp. 552/553 and the Adhyāya 2 front pages (629–632) to check against a scan; Pīṭhike abbreviations written in full; Sūkta 36 Ṛk 1 sense "disregarding"; 74 inline mismatches.
- Still in the text: 378 remark paragraphs and about 400 inline comments not containing "as supplied", 140 `[sic]`, 9 `**GLOSS**` markers (no final copy while one stays); about 70 broken-punctuation sentences (U12); the Vol 16 grammar (1,817 lines) is a `LONG` section (T19).
- The volume is not in the Vol 17 form: no `note_style: NOTE`, no fuller Gists, grammar not rendered in Sanskrit (by decision, Nov 12).

## 7. Lessons specific to Vol 16

Lessons 33–43 under "V16" (see 2.3). The most costly: pictures missed for 55 windows because the user's brief was not read; every agent wrote a throwaway expander; pipes (`… | tail && commit`) committed a failing check; `batch.py commit` should refuse an empty trailing label; windows should log fixes in `repair_log.txt`. Pattern removal of remarks damaged about 70 sentences.

## 8. Sources used

`vol16/STATUS.md`, `AGENT_BRIEF.md`, `CONTINUE_PROMPT.md`, `parts/*`, `review/repair_log.md`, `qa_sample.md`, `trial/report.md`; `docs/LESSONS.md`, `REQUIREMENTS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; `git log --all -- vol16` and the merge commit 97fe18737.

*Caveats.* The dates of nearly all 273 windows are not in the readable git history (see 2.2); the cost log has dates only through its own order. Token numbers per window are agents' own counters, not harness records. Sums of the bhāṣya cost rows are mine from `bhashya_costs.md` (rows with a recorded count). The PDF figure is from BUILD_STATUS, not rebuilt.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol16/`, `vol16/review/`, `archive/vol16/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol16/contents_en.json` | 2026-11-28 | English contents section of Vol 18 rewritten from the scan transcription |
| `vol16/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol16/numerals/` | 2026-11-05 | vol16: kickoff prompt for the dispatcher session; keep empty dirs (numerals, review, parts) |
| `vol16/review/accent_report_pages.tsv` | 2026-11-11 | Merge Vol 16 translation into main: Maṇḍala 3 Sūktas 7-39, printed pp. 2-884 (final) |
| `vol16/review/glosses_left.tsv` | 2026-11-18 | Glosses, Vols 10, 14, 16: 14 labelled glosses replaced by the marker GLOSS (5 by script, 9 by hand list); logged per volume |
| `vol16/review/glosses_removed.tsv` | 2026-11-18 | Glosses, Vols 10, 14, 16: 14 labelled glosses replaced by the marker GLOSS (5 by script, 9 by hand list); logged per volume |
| `vol16/review/refs_applied.tsv` | 2026-11-18 | Vol 16: reference names made uniform by the one list (refs_apply: en deva 117, en latin 415, en latin-twin 25, kn kannada 262, places 4; held ಸಂ., ಪು. |
