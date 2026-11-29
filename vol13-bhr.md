# Volume 13 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol13/` (STATUS.md, README.md, vol13_state.md, vol13_runbook.md, CONTINUE_PROMPT_HTML.md, parts/batch_costs.md, review/repair_log.md, review/qa_sample.md, qa_sample_2.md, legacy_compare.tsv, user_readings_*.tsv, numeral_rules.md and the other review files), `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/LESSONS.md`, `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md` (M8, Part L), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol13/`, `archive/vol13/` and the old root files `Rigveda_Samhita_Vol13_*` (664 lines from `git log --reverse`; by day: Oct 30: 341, Oct 31: 113, Nov 1: 21, Nov 2: 16, Nov 3: 34, Nov 11–13: 5, Nov 27: 119, Nov 28: 10). "Checked now" = a command run for this report. Vol 13 has **two** translations: an old one from scans (Oct 30, kept in `vol13/legacy/`) and a new one from the supplied text (Nov 27, the current file).*

## 0. What Volume 13 is

Maṇḍala 1, **Sūktas 166–183** (18 sūktas, 142 Ṛks, the Fourth Adhyāya of the Second Aṣṭaka), printed pp. 1–657 (title page = printed 1; text pp. 2–657; the scan has the Pīṭhike i–vi, contents vii–xiii). Files in `vol13/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol13_English_Translation.md` | **the current English** (Nov 27 2026, from the supplied text; 1.57 MB; checked now: 0 `[?]`, 222 `**NOTE**` marks) |
| `Rigveda_Samhita_Vol13_Kannada_Text.md` | the Kannada book made by script from the supplied text (23,106 lines) |
| `legacy/Rigveda_Samhita_Vol13_English_Translation_scan.md` | **the old scan-based English** (Oct 30 2026; 1.60 MB; checked now: 1,482 `[?]`, 92 `[sic]`), set aside on Nov 11 and not a source for the new text; `legacy/vol13_full.pdf` (666 pp. checked now) and `legacy/…English_Translation.pdf` (593 pp.) are builds of it |
| `html/rig_13.md`, `html/figures/` (20 pictures), `html/_layout.json` | the supplied text and its layout |
| `data/source_fixes.tsv` | 21 certain Pratipadārtha corrections made to the supplied text before translating |
| `parts/batch_costs.md` | window costs |
| `review/` | repair log, QA samples, `notes.tsv` (222 rows) and its default settlements, legacy comparison, the user's readings, numeral reports and the old doubts files, `vol13_full_Kan.pdf` |
| `README.md`, `START_PROMPT.md`, `vol13_state.md`, `vol13_runbook.md` | documents of the old scan workflow (the state file still says "fully translated (English only)" for the old text) |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up for scan reading | Oct 30 (09:44–11:09) | page map (printed = PDF − 20, PDF 22–677), tools, runbook |
| 2. First translation from scans ("lean mode") | Oct 30 (11:13–15:18) | Sūktas 166–183 in about 200 commits of 2–6 printed pages |
| 3. Doubt pages, first PDF | Oct 30 15:22–16:01 | review pages (572 doubts with scan crops), docx and PDF |
| 4. Zoom-fix passes and the user's readings | Oct 31 | workers re-read doubtful places on pp. 279–380; the user's readings of doubts part 1 recorded |
| 5. The user's numeral lists | Oct 31–Nov 2 | about 30 lists and sheets applied to clear `[?]` on references |
| 6. Accents from the user's text, Pada, builds | Nov 3 | accents on 136 Saṃhitā Ṛks; DOCX/PDF rebuilt |
| 7. Decision to re-translate; scan removed | Nov 7–11 | scan PDFs removed (Nov 7), scaffold and old text to `legacy/` (Nov 11) |
| 8. Re-translation from the supplied text | Nov 27 (11:30–11:57) | one Batch API run of 110 windows, about $8; QA; finishing |
| 9. Contents, Kannada book | Nov 28 | Kannada PDF 673 pp.; English contents in the md |

## 2. Chronology

### 2.1 Oct 30 — set-up and the first translation (from scans)

- **Source:** 6 scan parts, 677 PDF pages, about 665 ppi 1-bit, `vol13/scans/`; `tools/cfg.py` maps PDF page to part and page. Header-strip contact sheets (`numsheets.py`, not whole-volume OCR) established: printed page = PDF − 20; PDF 654 (printed 634) has no printed number; the premise of a prompt that some pages were upside down was checked and found false (`vol13_runbook.md`, lessons from the set-up: "premises in a prompt are claims to check").
- **09:44–11:09:** `vol13/` made "in the layout of vol12", tools copied from earlier volumes (`cfg`, `view`, `apply`, `qctx`, `pass_log`, doubts builder), a start prompt for an independent session; page map JSON; a "lean mode" runbook (user, Oct 30: only translation work, view each page once at about 100–120 dpi, zoom only a doubtful crop, `[?]` otherwise, no extra audits or calibration; Sonnet).
- **11:13–15:18, the translation:** English file started (title page, introduction, Sūkta 166 bhāṣya head). Commits of two printed pages each in the early sūktas ("Sukta 166 rik 1 (printed pp. 3-6)" … "Sukta 166 complete (printed pp. 71-72)" at 11:44; 167 complete 11:58; 168 at 12:13; 169 at 12:26; 170 at 12:32; 171 at 12:45; 172 at 12:49; 173 at 13:13; 174 at 13:27); Sūkta 181 complete 14:57; 182 complete 15:07; **"volume complete (Suktas 166–183, printed pp. 2–657); state file updated" at 15:18** (`c0ec02791`). One IAST repair (11:40: "repair IAST regeneration (pairwise), 0 mismatches").
- **Not recorded:** the number of sessions or agents and any cost. The commit rhythm (a commit a minute, 4 hours for 650 pages) is the record. The old file carried about 2,250 lines with `[?]` (`vol13_state.md`); checked now: 1,482 `[?]` marks (the figure STATUS gives: "on 517 of its 653 pages, about 390 after a number or reference, 425 after Sanskrit, 650 after English words").
- **15:22–16:01:** a review-pages builder and generator (572 doubts with scan crops, `doubts_v13.json`), a compact doubts-page builder, and the first docx and plain PDF built from the md.

### 2.2 Oct 31–Nov 3 — correction passes on the old text

- **Oct 31 04:10–05:33, "zoomfix A":** workers re-read doubtful places from zoomed crops, page by page (one commit per page or two: pp. 279–377, in two parts; Oct 31 10:05 part 3, p. 380); typeface findings recorded ("revert asamu/stomu misreads (font ma/ya glyphs)": the plain *ma* and *ya* are drawn with a hook; ERROR_KINDS S9: "hooked ma/ya read as u (Vol 13 pp. 294, 307)"); `numeral_glyph_notes.md` and `numeral_rules.md` written for other agents. The user's own readings of doubts part 1 (pp. 15–94) were recorded (`user_readings_part1.tsv`, 39 readings; "not yet applied") and later merged (`claude/v13-user-readings`, Nov 2).
- **Oct 31 10:00–Nov 2 07:03, the user's numeral lists:** about 30 commits applied the user's numeral spreadsheets and pasted lists to references still marked `[?]` (lists by printed-page ranges: pp. 1–79, 81–154, 150–235, 181–266, 281–370, 361–460, 481–569, 570–657 and others; later `Kannada_Numerals_*` and `Rigveda_Clean_Numerals_*` files; relaxed and general matching against all lists on Nov 1). Judgement calls visible in the log: some changes were undone or confirmed by the user ("revert p.515/531/548 to the file's values (user: file is correct)"; "undo sheet-2 changes (page map unconfirmed)", then "re-apply … confirmed by user"; a "trailing-0 artifact (closing bracket read as 0): revert 18 zero-ending changes"; "p.443 revert 7-1-590 (not a valid sūtra number)"), and many one-digit corrections the user confirmed.
- **Nov 3:** accents added to the Saṃhitā blocks from the user's accented Devanagari text (73 Ṛks with an exact text match, then 33 more in Sūktas 168–183, then 30 whose text differed slightly, applied on the user's instruction); a list of the verses not accented; four Ṛks (167.10, 168.3, 168.7, 180.3) settled with the user's confirmation, with Pada and English following; four quoted Maṇḍala 1 verses read from the user's file; ordinals and plain numbers cleared of `[?]` ("user: they are correct"); the list of all open `[?]` with page, kind and context, then split into numerals and words; DOCX and PDF rebuilt (15:22).
- **Nov 7–9:** scan PDFs of Vols 13 and 14 removed from the tree at the user's confirmation (Nov 7); scans purged from history (Nov 8).

### 2.3 Nov 11–13 — the decision and the scaffold

**Nov 11 (user):** Vol 13 is **re-translated** from machine-read text by the Batch API with the Vol 17 conventions, because of 1,482 `[?]` on 517 of 653 pages, Sanskrit typed from scans, and no Kannada file. Commit `2cc2e689a` (14:46): scaffold (volcfg, empty output files with progress note "Done through printed p. 0") and the old translation moved to `vol13/legacy/`. 15:13: the user's API budget recorded in STATUS (about $38 left of $66; Vol 17 had cost $20.14; Vol 13 estimated $7–8). The session prompt `CONTINUE_PROMPT_HTML.md` was written (ask the user before each `submit`; preface first; stages of about 40 windows; legacy used once at the end as a second reading). Nov 13: built Word/HTML/PDF removed from the volume folders; scan-period scripts moved to `archive/vol13/`. The volume then waited for the text (PUBLICATION_TODO U1 lists Vol 13 among those waiting).

### 2.4 Nov 27 — re-translation from the supplied text

- **11:30 set-up (`2ad446d17`):** the user's `rig_13_1.md` and `rig_13_2.md` merged losslessly into `html/rig_13.md` (656 pages in, 656 merged; printed pp. 1–657; no page number missing; 20 pictures; `<!-- page 1 -->` inserted before the opening ॐ); preface lines 1–228; contents and abbreviations in `_layout.json`; 21 certain Pratipadārtha corrections applied beforehand (`data/source_fixes.tsv`); `volcfg.json`: window 6, NOTE style, bhāṣya block Devanagari only, grammar in Sanskrit.
- **11:31:** the preface translated directly by `api_front.py` ($0.116); **batch of 110 windows submitted** in one go (message id in STATUS). No stages and no pilot, unlike Vols 11 and 17/18.
- **11:35–11:49:** `collect` wrote and committed the windows in page order (about 6 printed pages each, "Vol 13: printed pp. 1-6" … pp. 655–657) with a dispatcher loop; hand repairs logged in `review/repair_log.md`: missing labels before the bhāṣya block (w0277, p. 279) and before the Pada block (w0283, p. 284) in the supplied text; the Ṛk 1 heading, Saṃhitā heading and block put on the wrong page at Sūkta 178 (pp. 446/447) and Sūkta 183 (p. 624); a quotation copied exactly with its comma (w0571); a grammar entry running across a page break (w0631); a literal `[[b-intro-none]]` marker and a remark in Sūkta 180; a missing particulars line in Sūkta 179. At 11:49 "Vol 13 translated: preface installed, Kannada headings, NOTE questions settled, heading repairs" (`057ec14b4`).
- **Cost:** `parts/batch_costs.md` sums (checked now) to **$8.138 for the 110 windows**, $0.116 for the preface and $0.190 for the front matter (board, abbreviations, contents), so $8.44 in all; STATUS says "about $8.25". About $0.012 a printed page.
- **Free end-of-volume steps:** Kannada headings (`kn_headings.py`: 18 sūktas, 142 Ṛks; one WARN: a Kannada line reads Sūkta 122 where the English has 172 — "as supplied"); NOTE questions settled by the default rule (`notes_resolve.py`: 224 rows per the repair log, 222 in `notes.tsv` now; 97 to `kn_misprints.tsv`, 127 to `decided_by_default.tsv`); comparison with the old scan-based translation and with the user's 39 readings (`legacy_compare.py` → `legacy_compare.tsv`, `user_readings_compare.tsv`; lists only, "nothing changed from them"; 9 of the 39 readings have references not found on that page of the new text); accent report pages.
- **QA (11:55–11:57):** two independent read-only samples of 24 pages each, English against Kannada: sample 1: 2 ERRORs, 9 MINORs; sample 2: 6 ERRORs, 11 MINORs (so 8 ERRORs in 48 pages, repaired; about half of the 20 MINORs). Findings left: the end-of-Ṛk mark `॥ N ॥` after the grammar section kept in only 39 of 151 grammar sections; 13 Pratipadārtha headwords in IAST only; Kannada words in the composed grammar on pp. 120 and 478. The doubled sample the checklist asks for after errors was not run.

### 2.5 Nov 28 — Kannada book and contents

Kannada PDFs for all volumes (01:37–02:10); Vol 13's was built from the Kannada Text file, and a stale line `**Progress note:** Done through printed p. 0` left in the Kannada file made the builder cut the book to 5 pages: removed (logged) and the lesson recorded. The Kannada book with the printed contents page (06:26; 673 pp. in BUILD_STATUS and now); English contents written into the md as the standard section (171 entries, 18 sūktas, pp. 1–652; the repair log lists the same edit three times, 172/171/171 entries) and placed after the Preface (16:20–16:33).

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Scan period (Oct 30–Nov 3) | `archive/vol13/tools/` (`cfg.py`, `view.py`, `stack.py`, `numsheets.py`, `apply.py`, `qctx.py`, `pass_log.py`, locators), doubts builder (`doubts_v13.json`), numeral matcher scripts, accent import from the user's accented text |
| Supplied text | `merge_md.py`, `html_pages.py`, `html_to_kn.py`, `kn_headings.py`, picture extraction |
| Batch API run | `api_front.py` (preface), `api_batch.py plan/submit/status/collect`, `batch.py audit/done/fix` |
| After the run | `notes_resolve.py`, `legacy_compare.py`, `pratipada_check.py` (`review/pratipada_check_source.tsv`), accent report, `contents_to_md.py` |
| Print | `publish/volbook.py`, `pubcfg_kan.py`, `contents_kan.py`, `marks_check.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| Old: translator | model reading scans, lean mode | Oct 30 | 1,482 `[?]` |
| Old: zoom-fix workers | zoomed re-reading | pp. 279–380 and others | numerous word/numeral fixes, logged per page |
| Old: user's readings and numeral lists | the user | doubts part 1 (39 readings); about 30 lists | many references settled; some reverted |
| New: gates | `batch.py`/`collect` scripts | 110 windows | the 7 or so hand repairs of Nov 27 |
| New: QA samples | independent readers, 2 × 24 pages | 48 of 657 pages | 8 ERROR, 20 MINOR |
| New: comparisons | `legacy_compare.py`, user's readings | whole volume | lists for the user |
| Default settlement | `notes_resolve.py` | 224 NOTE rows | English kept, 97 Kannada misprints, 127 by default |

Not done: a second-reader pass over the 609 pages outside the samples; the user's reading of the settled NOTEs; Wikisource replacement of the Sanskrit blocks.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 30 16:01, Nov 3 | docx and plain PDF of the old text | 666 / 593 (the two old PDFs in `legacy/`, counted now) |
| Nov 28 | `vol13_full_Kan.pdf` | 673 (BUILD_STATUS and checked now) |
| — | English print PDF of the new text | none; `publish/build_vol45.py 13` no longer finds its input; the front-matter scan PDF has not been supplied |

## 6. Where Vol 13 stands (Nov 29 2026)

- Complete English from the supplied text, 0 `[?]`, 222 NOTE marks all settled by default (not by the user).
- Open: front matter (the user's scan PDF), English print PDF, the QA findings left, the English has 452 blocks against 453 in the Kannada file (label check passes), the user's decisions on the NOTEs, the sūkta-122 line in the supplied text.
- Stale records: PUBLICATION_TODO's table row for Vol 13 still says "not translated"; `vol13_state.md` and `README.md` describe the old translation.

## 7. Lessons specific to Vol 13

1. A prompt's premise ("pages upside down") must be checked before tools are built.
2. Do not run whole-volume OCR for locating; header-strip contact sheets are enough.
3. A number list can carry artifacts (a closing bracket read as a trailing 0); check each batch before applying.
4. The old text had 1,482 `[?]` after about 4 hours of translation plus 2 days of correction; the redo cost $8 and half an hour of collection, once the text was supplied.
5. A stale progress-note line inside the Kannada file cut its PDF to 5 pages (LESSONS).

## 8. Sources used

Files named above; `git log --reverse` of `vol13/` and old root paths; `docs/LESSONS.md`, `docs/ERROR_KINDS.md` (S1, S9, S10), `docs/REQUIREMENTS.md` M8, L row 13; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`.

*Caveats.* The first translation's sessions, agents and cost are not recorded. The duration of the Nov 27 batch (submission to collection) is not stated beyond the commit times (submitted 11:31, first window commit 11:35). The "about 200 commits" for the old translation is a count of the Oct 30 commits that precede the review pages (341 commits that day including tools, later steps and doubts), not a separate command. The Nov 28 contents commit is listed three times in the repair log with 171 or 172 entries.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol13/`, `vol13/review/`, `archive/vol13/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol13/contents_en.json` | 2026-11-28 | English contents section written into the md for Vol 25 |
| `vol13/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol13/review/accent_flags.tsv` | 2026-11-27 | Vol 13: printed pp. 49-54 |
| `vol13/review/accent_not_applied.xlsx` | 2026-11-03 | Vol13: list of Saṃhitā verses not accented (text differs from the user's source) |
| `vol13/review/accent_report.tsv` | 2026-11-27 | Vol 13: printed pp. 1-6 |
| `vol13/review/accent_report_cumulative.tsv` | 2026-11-27 | Vol 13: printed pp. 1-6 |
| `vol13/review/accent_report_pages.tsv` | 2026-11-27 | Vol 13: legacy comparison, user readings comparison, accent report pages (shared tool legacy_compare.py) |
| `vol13/review/accent_text_differences.md` | 2026-11-03 | Vol13: accents for 30 more Saṃhitā Ṛks whose text differs slightly from the user's source (applied on the user's instruction); differences listed |
| `vol13/review/inline_readings.tsv` | 2026-11-27 | Vol 13: printed pp. 1-6 |
| `vol13/review/numeral_report.xlsx` | 2026-11-01 | Vol13: page-wise numeral report (lists, mapped, unmapped, still [?]) |
| `vol13/review/open_queries.xlsx` | 2026-11-03 | Vol13: list of every open [?] with page, kind and context |
| `vol13/review/open_words_readings.xlsx` | 2026-11-03 | Vol13: list of the open [?] on words and readings (not numerals) |
| `vol13/review/page_map_v13.json` | 2026-10-30 | vol13: page map json |
| `vol13/review/zoomfix_a.json` | 2026-10-31 | Vol13 zoomfix A: entry 1 (p.279) |
