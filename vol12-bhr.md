# Volume 12 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol12/` (STATUS.md, README.md, vol12_state.md, vol12_runbook.md, START_PROMPT.md, CONTINUE_PROMPT.md, CONTINUE_PROMPT_HTML.md, parts/batch_costs.md, review/repair_log.md, review/qa_sample.md, review/page_flags.md, review/reader_test/RESULT.md, review/gloss_trial_Nov18.tsv), `docs/LESSONS.md` (Cost review of Nov 10, lessons 32–51), `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol12/`, `archive/vol12/` and the old root files `Rigveda_Samhita_Vol12_*` (271 commits; by day: Oct 30: 2, Nov 2: 1, Nov 3: 4, Nov 8: 3, **Nov 10: 240**, Nov 13: 4, Nov 18, 20, 24: 1 each, Nov 26: 2, Nov 28: 12). "Checked now" = a command run for this report.*

## 0. What Volume 12 is

Maṇḍala 1, **Sūktas 158–165** (the Third Adhyāya of the Second Aṣṭaka), printed pp. 2–727 (the closing colophon of the adhyāya is on p. 727); Ṛk headings 6, 5, 5, 14, 22, 13, 52 and 15 in the eight sūktas. STATUS records that "the series had a gap here until Nov 10 2026: Vols 11 and 13 existed, Vol 12 did not": Vol 12 is the one volume of this group that was **never translated from scans**; it was made in one day, Nov 10 2026, from the user's machine-read text. Files in `vol12/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol12_English_Translation.md` | the English (1.99 MB; checked now: 0 `[?]`, 65 `[sic]`, 1,945 "as supplied" remarks, 0 `**NOTE**` — the volume has the older remark style, not NOTE style) |
| `Rigveda_Samhita_Vol12_Kannada_Text.md` | the Kannada book made by script from the supplied text (24,882 lines; ends with the colophon "॥ ಶುಭಂ ಭೂಯಾತ್ ॥ ॥ ಮಂಗಳಂ ॥"). STATUS.md still says it is empty with "Done through printed p. 1": stale. |
| `html/rig_12.md`, `html/figures/` | the supplied text (two files merged) and 36 extracted pictures |
| `volcfg.json`, `pubcfg.json`, `contents.json`, `contents_en.json`, `frontmatter_en.json` | configuration, contents, front-matter text |
| `parts/batch_costs.md` | window costs (62 window rows + 2 front-matter rows) |
| `review/` | repair log, QA samples, page flags, accent reports, reader test, gloss trial, `vol12_full_Kan.pdf` |
| `README.md`, `START_PROMPT.md`, `CONTINUE_PROMPT.md`, `vol12_runbook.md`, `vol12_state.md`, `numerals/README.md` | **obsolete** documents of the scan plan (Oct 30–Nov 2); `vol12_state.md` still says "not started" |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Folder and scan plan (not carried out) | Oct 30–Nov 8 | checklist, runbook, state file; old scan (743 pp, 300 ppi) judged too poor; scan purged Nov 8 |
| 2. Supplied text and set-up | Nov 10 (06:18) | two md files merged, 36 pictures extracted, config, dispatcher prompt |
| 3. Old flow, pp. 2–196 | Nov 10 06:28–08:17 | 63 windows of 3 pages, one standing Sonnet agent |
| 4. Pipeline cost cuts | Nov 10 08:26–08:34 | script repairs of the supplied text, one-command gates, short translator brief, 6-page windows |
| 5. New flow, pp. 197–727 | Nov 10 08:27–15:35 | 6-page windows, three per fresh Sonnet agent; 32 agent runs |
| 6. Finishing and QA | Nov 10 16:18–16:39 | accents, Kannada headings, two QA samples (72 pages), 99 repairs |
| 7. Second-reader measurement | Nov 13 | Sonnet and Haiku readers tested on the 72 pages |
| 8. References, gloss trial, word-meaning report | Nov 18–26 | names unified; 30-reference gloss trial; report |
| 9. Kannada PDF | Nov 28 | contents page, 705 pp. |

## 2. Chronology

### 2.1 Oct 30–Nov 8 — the plan that was not used

Oct 30: `vol12/` made with a set-up checklist and draft runbook ("lessons from Vol 5/6"; `cfg5420fe`). Nov 2: restructured like `vol10/` (README, state, "lean Sonnet runbook", START/CONTINUE prompts, numerals dir, tools). The state file records "not started", the only scan was the old low-resolution `Rig_Vol12.pdf` (743 pp, 300 ppi, 1-bit) and the open decision whether to translate from it or wait for a better scan. Nov 3: scans moved into `vol12/scans/`; Nov 8: removed from the tree and purged from history (originals held by the user). **No scan-based translation of Vol 12 exists.**

### 2.2 Nov 10 — the translation in one day

- **06:18 set-up (`f9b7aae20`):** the user's two md files (part 1 pp. 2–334, part 2 pp. 335–727; the converter's `Pages: N/N` footers removed; `tools/rv/merge_md.py`) merged into `html/rig_12.md`: 684 text pages for printed pp. 2–727, 42 numbers that print no page head and merge into the page before; 36 embedded pictures (verse blocks the machine reader could not read) extracted to `html/figures/` (24 + 12, 33 pages, `INDEX.tsv`) and marked `[figure: …]`. Not in the supplied text: printed p. 1. `volcfg.json`: source `vol12/html/rig_12.md@2-727`, window 3, branch `claude/vol12-html`. The Kannada file was made by script from the supplied text.
- **06:28–08:17, pp. 2–196, "old flow":** 63 windows of 3 pages (`w0002` … `w0194`), each a commit "Vol 12: printed pp. a–b" followed by a "batch cost log" commit, one every 1–2 minutes (i.e. a standing Sonnet agent, "sonnet (standing)" in `batch_costs.md`). Tokens were recorded for only the first two windows (130,944 for pp. 2–4 in 2.9 minutes; 31,053 for pp. 5–7); the rest are "n/a". The standing agent fixed script faults by hand: LESSONS 32 counts 771 lines of `kn.md` for pp. 2–196 that differed from the hand-fixed text (hyphen joins, about 80 garbled labels, about 40 missing labels, stray lines, 9 merged pages). `review/page_flags.md` lists these page by page (e.g. pp. 46–49: Saṃhitā and Pada read from the picture because the machine text had ಜಜ್ನು for ಜಜ್ಞು; p. 62 head printed ಸೂ. ೧೬ for 160). A progress note had to be corrected from 161 to 162 (windows run out of order, `6e53d43db`).
- **08:26 pipeline cost cuts (`168222f0f`; the commit and its LESSONS "Cost review (Nov 10, during Vol 12)")**: `html_to_kn.py` now repairs the structure (labels, hyphen joins, stray lines, missed running heads), `batch.py done/next/audit/view` (build, all gates, commit, push, self-verification in one command), a shorter `CLAUDE.md` (full text to `docs/HANDBOOK.md`) and a one-page translator brief `tools/rv/BRIEF.md`. 08:34: "6-page windows for Vol 12". An empty inline line `⟦⟧` (p. 54) found by the new audit was removed and logged.
- **08:27–15:35, pp. 197–727, "new flow":** TASK.md → `en.md` → `batch.py done` per window; 6-page windows, three per fresh Sonnet agent, a dispatcher prompt (`CONTINUE_PROMPT_HTML.md`, 12:23) that records each agent's tool uses, tokens and minutes in `batch_costs.md`. Four batches of three windows to p. 315 (10:14–11:04), then batches to p. 727 between 13:00 and 15:35. **32 agent runs, 5,965,692 tokens (harness count), 579 tool calls, about 193 agent-minutes, about 11,200 tokens a page** (STATUS; LESSONS 35 gives the comparison: 3-page window 95.8k tokens, 7-page window 17k a page against 31k). Examples of single batches in the file: 183,592 tokens for pp. 624–642, 214,754 for pp. 663–682, 102,834 for the last window pp. 722–727 (the file says "FINAL"). Front matter by the API directly: preface $0.021 and the board/abbreviations/contents block $0.196.
- **Hand repairs and gate changes during the run:** Sūkta 164 Ṛk 31–32 Saṃhitā had been copied inline instead of set as blocks (label missed by the script; repaired 16:18); a printed roman numeral "Vol. XXXII" that the translator had rewritten because the placeholder gate refused "XXX" (gate changed, restored p. 536–540); `convert.py` made to match quotation markers with spaces ignored (glued words); four recurring weaknesses listed for `html_to_kn.py` (labels swallowed into the bhāṣya block, a Saṃhitā label after a quoted verse, unblocked sūkta introductions, running heads inside long pages — pp. 254, 407, 421–422, 441, 583, 665, 673, 703–704 marked by hand); about 15 `[figure: …]` lines that only repeat a verse looked at and removed. Pending repairs noted for a repair pass: an invented "Sense" paragraph (w0002, p. 4), a letter change (w0093), an avagraha read from picture marks (w0113). `Translated through p. 727 (FINAL)`: `5d4e59e6d`, 15:35.
- **16:18–16:39 finishing and QA:** accents applied with `--write` where the reference matches (70 of 358 Saṃhitā lines still unaccented, `accent_report_pages.tsv`); Kannada headings (`kn_headings.py`: 8 sūktas, 132 Ṛks, plus Maṇḍala headings); **QA sample 1** (Opus agent, read-only, 24 pages: 4 ERROR, 25 MINOR, 4 pages OK) and closing daṇḍas of inline quotations restored by script on pp. 197–727 (1,023 quotations of 1,633 checked; 93 doubled ones removed after); 20 logged edits; **QA sample 2** (a further 48 pages in two parts, 2a/2b): in all **72 pages, 18 ERRORs, 81 MINORs**, 79 further logged edits; BRIEF and LESSONS updated. Examples of ERRORs: a Sanskrit quotation cut short (p. 371), an adjunct given to the Lord instead of the individual self (p. 415), an English translation added to a quotation (p. 652), who helped whom reversed (p. 708). LESSONS 37: "about one real error in four pages", the same rate in old-flow and new-flow pages, no wrong number or reference.

### 2.3 Nov 13–26 — measurement and later layers

- **Nov 13 (05:14–05:27):** a **second-reader measurement** on the 72 sampled pages (`review/reader_test/`, instruction, answer key `known_errors.tsv`, `out/`): fresh Sonnet agents read twelve pages each against the Kannada: **Sonnet found 10 of the 18 known errors, Haiku 7** (the run says Haiku found 6 of 17 at one point and 7 of 18 in the final run); 1,942,024 agent tokens for 144 page-readings (about 13,500 a page). Sonnet was good at additions (5 of 6) and cuts, weak at errors that need the Sanskrit or grammar; its ERROR/MINOR grading was unreliable. This is the basis of the reader design (REQUIREMENTS I5.1; PUBLICATION_TODO S6: "about 13,500 agent tokens per page read (measured on Vol 12)").
- **Nov 18:** reference names made uniform (`refs_apply.py`: Devanagari 28, Kannada in English 7, Latin 108, twins 11, in Kannada text 136, places 6; "Mu. U." misprint held). A gloss trial read 30 quoted Ṛks (`gloss_trial_Nov18.tsv`: verdicts KANNADA or NONE per reference), and the table was added to the reference documents on Nov 20 (T12).
- **Nov 24:** the word-meaning check (I6a 1a) report for Vols 12, 14–21 (`pratipada_check_source.tsv`). **Nov 26:** shared reference unification (A. Ve. → Ath. Saṃ., etc.), numbers proven unchanged.

### 2.4 Nov 28 — the Kannada book

The Kannada review PDF with the printed contents page was built (`vol12_full_Kan.pdf`; 705 pages now; BUILD_STATUS 28 Nov 06:30 UTC: 705 pp., check passes, contents tables 2, 159 paragraphs joined over a page turn). No English print PDF of Vol 12 appears in BUILD_STATUS or in `vol12/review/`.

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Supplied text | `tools/rv/merge_md.py`, `html_pages.py`, `html_to_kn.py` (the structure repairs of Nov 10), picture extraction |
| Translation loop | `batch.py next/done/audit/view`, `convert.py`, `check_inline.py`, `tools/rv/BRIEF.md`, `RUNBOOK.md`, `parts/batch_costs.md` |
| Finishing | `repair_inline`, `refs_fix`, `kn_headings.py`, accent pass (`accent_volume.py`, reports), QA samples by Opus agents |
| Later | `refs_apply.py`, `pratipada_check.py`, gloss trial table, reader test (`reader_test/`) |
| Print | `publish/volbook.py`, `pubcfg_kan.py`, `build_all.py --kan` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| Gates | `done`/`audit` scripts | every window | structure, inline quotations, placeholders, figures |
| QA sample | Opus agent, 3 samples | 72 of 726 pages | 18 ERROR, 81 MINOR; 99 logged edits |
| Reader test | Sonnet and Haiku | the same 72 pages | 10 and 7 of 18 known errors found |
| Reference names | `refs_apply.py` | whole volume | 7 classes of changes, numbers untouched |
| Gloss trial | one model | 30 quoted Ṛks | verdict table |

Not done: a second-reader pass over the 654 pages outside the samples (STATUS: "at the sampled rate, about 150 comparable faults remain"), conversion of the 1,945 "as supplied" remarks to the NOTE style (LESSONS 42 says Vols 12–16 keep them until the user asks), the user's reading of the reference abbreviations (ತ್ರೈ. ಸಂ., ಕೃ. ಸಂ., ಖ. ಸಂ., ಭಾ. ಉ., …) and of guesses marked "read here as" (e.g. pp. 285, 702).

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Nov 28 | `vol12_full_Kan.pdf` (Kannada book with contents page) | 705 (checked now with `pdfinfo`) |
| — | English print PDF | none; the front-matter scan PDF has not been supplied (STATUS) |

PUBLICATION_TODO row 12: supplied text, 246,000 words (as listed), 2,301 remarks, "[~] 72 pages sampled", "old-format PDFs only", contents page present.

## 6. Where Vol 12 stands (Nov 29 2026)

- English complete through p. 727, 0 `[?]`; 65 `[sic]`; 1,945 "as supplied" remarks (PUBLICATION_TODO counts 2,301 remarks).
- Open: print PDF (needs front matter), second reading of unsampled pages, remark conversion, accents on 70 lines, the page-flag list (garbled labels, picture-read verses), p. 1 (title page, not in the supplied text), obsolete files in the folder, STATUS.md out of date on the Kannada file.

## 7. Lessons specific to Vol 12

1. Hand-fixing the supplied text's structure by agents cost hundreds of identical edits; scripts now do it (LESSONS 32).
2. A gate that looks for one spelling of a defect misses others (LESSONS 34); gates check structure, not meaning (37).
3. Window size is the main cost lever (35).
4. Retrying a whole window to fix one line is the wrong mechanism (51).
5. The translator's remarks are not the reader's text (42): 1,918 remarks on first count, led to the NOTE style from Vol 17.

## 8. Sources used

Files named above; `git log --reverse` of `vol12/`; `docs/LESSONS.md` 32–51; `docs/ERROR_KINDS.md` (H9, H14, H16, H17, H25, H27, H29, H31–H35 cite Vol 12).

*Caveats.* Tokens for the first 60 windows (pp. 2–196) were not recorded; the standing agent's total is unknown. The Nov 13 reader-test numbers differ slightly between interim and final notes. The Kannada text file's early state ("empty") in STATUS is out of date. The record does not say whether the 63 early windows used a single agent throughout beyond "sonnet (standing)".

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol12/`, `vol12/review/`, `archive/vol12/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol12/review/accent_flags.tsv` | 2026-11-10 | Vol 12: printed pp. 657-662 |
| `vol12/review/accent_report_cumulative.tsv` | 2026-11-10 | Vol 16 lessons as script features and gates; 6-page windows for Vol 12; status and lessons |
| `vol12/review/refs_applied.tsv` | 2026-11-18 | Vol 12: reference names made uniform by the one list (refs_apply: en deva 28, en kannada 7, en latin 108, en latin-twin 11, kn kannada 136, places 6;  |
