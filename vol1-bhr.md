# Volume 1 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol1/`, `archive/vol1/`, the full git history (9,549 commits from Oct 2 2026; the clone had to be un-shallowed to read it), `docs/HISTORY.md`, `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/LESSONS.md`, the Vol 1 logs (`vol1_pass_log.md`, `vol1_qmarks_log.md`, `vol1_runbook.md`, `vol1_handoff.md`, `vol1_state.md`, `STATUS.md`, `review/repair_log.md`) and the build scripts. Dates and counts are those of the records; where a record is missing it says so. Nothing here was measured again except where "checked now" is written.*

## 0. What Volume 1 is

The first volume of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā with Sāyaṇa's bhāṣya and H. P. Venkata Rao's Kannada commentary. It does **not** contain a run of sūktas like the other volumes: it holds the front matter, Sāyaṇa's **Bhāṣya-bhūmikā** (his introduction to the whole commentary) with the editor's long *Pūrva-pīṭhikā*, and only **Maṇḍala 1, Sūktas 1–2** (18 Ṛks). Printed pages 1–720; pp. 1–605 are continuous prose (preface, introduction, the Bhūmikā in Sanskrit with the Kannada explanation), the Ṛk layout starts at p. 606. Outputs in `vol1/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol1_English_Translation.md` | the English, main file (about 1.85 MB) |
| `Rigveda_Samhita_Vol1_Gaps_English_Translation.md` | four stretches translated later: printed pp. 95–167, 191–205, 261–283, 288–295 |
| `Rigveda_Samhita_Vol1_Kannada_Text.md` | the Kannada book, made by script from the supplied machine-read text (720 page marks) |
| `review/vol1_full.pdf`, `review/vol1_full_Kan.pdf` | the English and the Kannada review PDFs |
| `review/`, `data/`, `kannada/`, `html/` | logs, repair lists, heading data, the old Kannada pilot, the supplied files |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from page scans | before Oct 2 2026 (not in git; the repo's first commit is Oct 2) | a model viewed every scanned page and wrote English + three-layer Sanskrit, session by session |
| 2. First print build, the four skipped stretches | Oct 5 | first PDF (1,013 pp.); the four skipped stretches translated in 24 small commits; PDF 1,249 pp. |
| 3. Reviewer worklist | Oct 17 | an outside reviewer's rows 2–168 applied (flags 989 → 841) |
| 4. Numeral pass on a better scan | Oct 24–26 | the user read every small Kannada numeral from review pages; 4,871 items in 9 batches |
| 5. Word `[?]` pass on the 600-dpi scan | Oct 26 | doubtful words re-read; `[?]` fell from 765 to 119 |
| 6. Finishing-pass runbook, then paused | Oct 27 | written, not scheduled |
| 7. Re-check against the supplied machine-read text | Nov 11–13 | pilot and measured batch; too costly, stopped |
| 8. Housekeeping | Nov 13–18 | built files and scan-period scripts moved out; reference names unified; supplied file 2 converted to markdown |
| 9. Second pass | Nov 24–25 | all 720 pages read against the Kannada by Sonnet readers (1,812 findings, 1,548 applied) |
| 10. Clean-up and print rules | Nov 25–29 | remarks removed, sentences joined, headings structured, the PDF rebuilt many times; final build Nov 29 (980 pp.) |

## 2. Chronology

### 2.1 Before Oct 2 — the first translation (from scans)

- **Source:** the original scans `Rig_Vol1(1).pdf` (599 PDF pages for the stretches later translated; printed page = PDF − 26 there) and `Rig_Vol1(2).pdf`, read directly as page images. Method of the whole scan period (`docs/LEGACY_SCAN_WORKFLOW.md`, `docs/HISTORY.md`): one session per piece, **view the rendered page before writing anything**, never complete Sanskrit from memory ("a caught near-miss during Volume 1 that must not recur"), Devanagari + IAST + English for every citation, `[?]` for any doubtful reading, the source's own printed English reproduced with `[sic]`, grammar pages only "noted briefly", an append-only output file with exactly one trailing progress note.
- **What came out:** `Rigveda_Samhita_Vol1_English_Translation.md` of 15,934 lines. It was committed on Oct 2 as a *reference* together with the Volume 2 work and the conventions file (commit `7d5f53ae5`), so the git history cannot show how many sessions made it or when.
- **Known gaps by decision:** the draft skipped four stretches of the Pūrva-pīṭhikā "at the user's request" (printed pp. 95–167 — Chapters 6–8, the Yajurveda branches; 191–205 — the alphabetical rishi index; 261–283; 288–295). The draft marked them with "deliberate skip" notices. Other known gaps of the scan: printed pp. 17–24 absent from the scan, 372–373 and 447 missing, scan duplicates (PDF 384–385 repeat pp. 358–359; 410–411, 475, 508–509).
- **Kannada text:** only a pilot (printed i–iii, 1–45) was transcribed from the scans, with a review list (`kannada/…_Kannada_Review.md`, 193 `[?]`). It was deleted on Nov 11.

### 2.2 Oct 2–5 — print toolchain and the four gaps

- **Oct 5 (04:53–08:36):** the *publication pilot*: a print-PDF toolchain (`publish/build.py`: footnotes for every translator's remark, running heads, contents, collected-notes appendix, front matter with the original cover, title page with translator credit, copyright, portrait pages). First full build of Vol 1: **1,013 pages** (commit `4a1fb4ed7`), made from a cleaned copy of the draft (`publish/vol1_clean.py` → `publish/work/vol1_clean.md`, with an audit log `vol1_audit.md`) and with *editorial notices* where the four stretches were omitted. `voice.py` re-worded the translator's notes into an impersonal voice at build time.
- **Oct 5 (08:56–09:36):** the four gaps were translated (24 commits, ≈ 4 pages each), reading the scan; Kāṇva Saṃhitā tables were checked against their printed totals.
- **Oct 5 (09:46):** `vol1_clean.load_gap` inserts the new translation where the notices stood; chapters renumbered to the original's contents table (draft "Fourteen" = 16, "Fifteen?" = 17, …). PDF now **1,249 pages**.

### 2.3 Oct 17 — reviewer worklist

`publish/review_all.py` made one reviewer worklist (`publish/review/All_volumes_review_worklist.xlsx`, every `[?]` of every volume). An outside reviewer's rows 2–168 for Vol 1 (names, references, verse numbers) were applied in five commits on Oct 17: Vol 1 flags went **989 → 841**. The .docx and PDF were rebuilt each time.

### 2.4 Oct 24–26 — the numeral pass on a better scan

The small Kannada numerals (Pāṇini, Uṇādi, Nirukta, Brāhmaṇa references, counts, verse numbers) were the main source of errors in the scan period (digits 3/5, 6/7, 2/9, 8/9, 2/7 look alike). The user supplied a **better, 600-dpi scan in ten parts** (945 PDF pages; Git LFS) and the method of Vol 11 was used:

1. a script located every numeral on a page and cut crops (`archive/vol1/tools/locate.py`, `latin_filter.py`, `build_review.py`, `header_montage.py`);
2. it built **review pages** (`review_PDFA-B.html` + `.json`) in batches of about 100 PDF pages (4,871 items in total over nine batches, PDF 6–743);
3. the user read the crops and returned lines `PDF_index: reading` (3,496 lines in nine `edits_PDFA-B.txt` files, now in `archive/vol1/review/`);
4. the model placed each reading in the English (`pagework.py`, `secrep.py`, `apply.py` — exact replacements — `addnote.py`) and logged every judgement call per batch in `vol1_pass_log.md` (18 dated entries, Oct 24 17:42 – Oct 26 16:00).

Rules fixed on the way: the user's reading wins over the file; references in the hyphen form `2-1-14`, never `2.1.14` (447 references converted); `[as printed]` where the print differs from the usual number; the printed-English blocks ("Embedded English translation") are the source's text and are not touched; no progress messages during the work. The `[?]` count over both files fell from **765 (Oct 24) to 119 (Oct 26)**. The pass also added missing paragraphs that the first draft had left out (e.g. p. 177, p. 378) and re-read garbled Sanskrit.

### 2.5 Oct 26 — word `[?]` pass

Same day, `vol1_qmarks_log.md`: every doubtful *word* of both files was re-read on the 600-dpi scan (commits Oct 26 10:29–15:18, Gaps pp. 105–295, main pp. 13–605). Result: the main file ended with **105** and the Gaps file with **14** `[?]` (many of them conventions in notes, not open readings).

### 2.6 Oct 27–28 — the finishing runbook, then a pause

`vol1_runbook.md` (Oct 27) authorised a finishing pass "by the Vol 2 method" (the model reads every crop itself; the Saṃhitā accents of Sūktas 1–2 to be checked; scope to PDF 743 = printed p. 715; the alphabetical mantra index PDF 744–945 out of scope). **It was never run**: `vol1_state.md` records "not scheduled — after Vol 2 the scheduled task does Vol 3 instead". Oct 28: Vol 1 and Vol 2 `.docx` rebuilt (Vol 1: 105 `[?]`). Vol 1 then waited while Vols 3–14 were translated.

### 2.7 Nov 8–13 — the supplied text and the first re-check

- **Nov 8:** `CLAUDE.md` slimmed; Vol 1's state moved to `vol1/STATUS.md`.
- **Nov 11:** the user supplied the machine-read text of the edition in three files (`rig_1_1.md` pp. 1–224, `rig_1_2.html` pp. 225–572, `rig_1_3.md` pp. 575–720). A re-check session was prepared (`CONTINUE_PROMPT_HTML.md`): numbers and references are taken from the supplied text, text is decided from context, only undecidable places keep `[?]`. Built the same day: page splitter fixes for Vol 1's heads (`html_pages.py`: even-page heads of 8–12 characters, Vol 1 head words, `<!-- body -->` marker), the **new Kannada text** by `prose_kn.py` (pages 1–717; Ṛk part by `html_to_kn.py` from p. 606), `recheck.py` (English against supplied Kannada: `[?]` places, Devanagari quotations, references, numbers, per page files and `summary.tsv`), and `recheck_numbers.py` (20 anchored one-digit reference corrections applied, logged in `review/repair_log.md`; 488 left manual).
- **Pilot and measurement (Nov 11–12):** a Sonnet agent on p. 403 (stopped after 86k tokens) found 7 unmarked errors; a measured batch of 8 pages cost 127.8k tokens (**about 16k tokens a page**, against about 10k to translate) and found 12 unmarked Sanskrit corrections, 1 `[?]` remark removed, 3 undecided (`parts/batch_costs.md`, LESSONS 63–64). Conclusion recorded: for a legacy volume a per-page agent re-check is not cheap; scripts first (numbers and references), readers later; the full re-check was **not run**.
- **Nov 13:** at the user's request built Word/HTML/PDF files were removed from the volume folders and the scan-period scripts of Vol 1 (`archive/vol1/tools/`, 29 scripts: `zoom.py`, `view.py`, `locate.py`, `build_review.py`, `qctx.py`, `apply.py`, `sam.py`, `samcrop.py`, `pass_log.py`, …) and the user's edit lists (`archive/vol1/review/`, nine files) were moved to `archive/vol1/`.

### 2.8 Nov 14–23 — rules and decisions around the volume

- **Nov 18:** reference names made uniform by the one list `rv/references.tsv` (`refs_apply.py`: 21 + 14 + 7 places). The user uploaded the three files again and asked for the HTML file to be converted to markdown (`pandoc -f html-auto_identifiers`): the markdown keeps the text read *inside pictures* (verse blocks among them) that the HTML reader dropped; `html_pages.pages_md` learned pandoc's `::: header` marks (file 3: 142 pages found instead of 135).
- **Nov 21–23:** the user's decisions on the requirements (DESIGN §14, REQUIREMENTS Draft 5): the second pass of every legacy volume; the Saṃhitā, Pada and bhāṣya come from the Wikisource index and are never edited; the supplied Kannada files may be corrected only where the reading is certain and every edit is a logged row; uniform front pages for all volumes; Vol 1 supplies the portraits and bibliography for the series.

### 2.9 Nov 24–25 — the second pass (S0–S6)

Prompt `docs/prompts/second_pass/VOL1.md` (made by `tools/rv/second_pass_prompt.py`), method in `tools/rv/SECOND_PASS_BRIEF.md`:

- **S0 sieve (scripts only):** 707 of 720 pages found in the supplied files (13 without text); `recheck.py`: 421 Devanagari quotations differing, 521 references only in the English, 796 only in the supplied text, `[?]` on 73 pages; 475 of 715 pages with at least one flagged place.
- **S1:** the Kannada book remade from the three files (`prose_kn.py --front … --rk-from 606 --vol 1`; 720 page marks).
- **S2 reading:** one fresh Sonnet reader per batch of about 30 pages, one at a time, Kannada against English; a pilot on pp. 360–369, then 22 batches. Every finding one row of `review/second_pass/findings.tsv`; every change applied by `tools/rv/sp_apply.py` (exact-once, logged in `repair_log.md`). **Totals: 1,812 findings, 1,548 applied (1,553 edits, none failed), about 6.8 M reader tokens (9.5k per page).** Largest classes: wrong sense (421), Sanskrit quotations (381), names (305), additions the Kannada lacks (168), numbers (≈ 270), Kannada misprints the English had silently put right (135).
- **Method changes made *during* the pass, at the user's direction:** (a) numbers come from the supplied Kannada always, a number the print lacks is removed, an impossible printed number is applied and listed (`open.tsv`); (b) **no question lists for the editor** — misprints and doubts are settled by rule with the English kept (`kn_misprints.tsv` 262 rows, `decided_by_default.tsv` 131 rows; `questions.tsv` empty); (c) **Sanskrit lines are derived data** (Saṃhitā, Pada, bhāṣya from Wikisource; the English's Devanagari/IAST from the Kannada by script) and are not hand-edited — the first 180 pages and the pilot were edited before that rule (a Sanskrit gate, `sp_sanskrit.py`, caught 21 of 33 hand-typed Devanagari edits of the pilot and they were reverted); (d) a reader that took "pp. 490–519" for two pages was caught and the range re-read.
- **S4–S6:** Wikisource coverage of Sūktas 1–2 (18 Ṛks, all layers present, none missing or twice); the Bhāṣya-bhūmikā found in the Wikisource export M00 and mapped to Vol 1 pp. 346–592 by script (`bhumika_map.py`); pictures extracted (10) and a contact sheet made; `review/uniform_files.md` records that the king's portrait is picture 3 (poor binarised scan) and that the guru portrait and thank-you page need the scan PDF.
- **Findings about the *source files*:** supplied p. 215 is a copy of p. 216; pp. 345, 594–595, 716 have no text; the English has no section for printed pp. 372–373 and 447; several Kannada tables whose totals do not add up were applied as printed.

### 2.10 Nov 25–29 — clean-up and the print rules (the PDF job)

Another set of sessions turned the draft into a book, guided by the user's reading of successive review copies (REQUIREMENTS A4, rules 1–19; `publish/printfix.py` is the one shared print step):

- **Nov 25:** `tools/rv/cleanup_remarks.py 1` removed the generic remarks of the scan period ("as printed", "re-read in the `[?]` pass", session notes): 457 lines, listed in `review/removed_remarks.tsv`; 118 doubled Devanagari lines (a quotation repeated with its words set apart) removed; `[?]`/`[sic]` kept and listed (`review/open_readings.tsv`, 66). PDF 1,253 pp.; the footer gets the page number, "Kannada edition p. N" and REVIEW COPY.
- **Nov 26:** further whole-line notes of ours (203), dotted leaders (58) and 8 doubled lines removed; **`tools/rv/join_pages.py 1`**: 269 places where a sentence was cut at a page turn or ended in dots were read against the Kannada by 12 Sonnet readers (brief `JOIN_BRIEF.md`, ≈ 1.2 M tokens), 177 mended and 90 left as gaps (`review/junction_repairs.tsv`); the edition's own English of Sāyaṇa's preface (254 blocks) no longer printed beside our translation of the same passage; quotations printed with a bar hold the Sanskrit and its transliteration only; whole sentences set bold by earlier sessions (763, later 1,867) print as plain text; build number and date in every footer; a Kannada book built (801 pp.). **Title structure** (chapter, level 1, 2, 3): `tools/rv/headings.py 1` proposed 25 chapters and 501 title lines from the Kannada; the user's reading of 390 title lines is in `data/headings_overrides.tsv` (68 not titles, 253 kept); 235 English headings paired with a Kannada title, 293 unpaired.
- **Nov 27:** refused sentence repairs re-applied (29) and the rewritten breaks read anew (24 applied, 4 more); a spreadsheet of the **35 sentences that stay incomplete** for the user to complete (`review/Vol1_gaps_to_complete.xlsx`).
- **Nov 28:** the English contents written into the file as the original's own contents table; the Preface placed at the top; `own_preface.json` and the embedder `publish/frontmatter/embed.py` set the front pages in the user's order (title, imprint, king, guru, present day, thank-you, our preface, original preface, contents, list of abbreviations, introduction, text).
- **Nov 29:** this session merged the second-pass work with that framework; `python3 publish/build_all.py 1` built the review PDF through `printfix.py`: **980 pages**, "build 10", with the uniform **List of Abbreviations** made from `rv/references.tsv` and nothing bold except headings (a rule added at the user's word, Nov 26). Checked now: no "original p." text, no "PDF page" notes left beyond two, no footnotes.

## 3. The tooling, by purpose

| Purpose | Tools (where) | Used in |
|---|---|---|
| **Reading scans** | page cropping and viewers (`archive/vol1/tools/view.py`, `zoom.py`, `zc.py`, `ruler.py`, `montage.py`, `crop.py`), page maps (`pages.py`, `cfg.py`: printed ↔ PDF page, duplicates, skips) | phase 1, 4, 5 |
| **Numeral review** | `locate.py`, `latin_filter.py`, `build_review.py` (review HTML + JSON), `pagework.py`, `secrep.py`, `apply.py`, `addnote.py`, `pass_log.py`, `qctx.py`, `hedge.py` | phase 4, 5 |
| **Sanskrit layers** | `publish/tools/translit/add_iast.py` (IAST by script), `deva_to_kannada.py`, `kannada_to_deva.py`; accents by `sam.py`/`samcrop.py`/`accent.py` (planned for Sūktas 1–2 only) | all |
| **Print build, old style** | `publish/build.py`, `vol1_clean.py` (cleaner: removes working notes, inserts the gap translations, renumbers chapters, rewrites notes), `build_vol1.py`, `voice.py`, `style_vol1.css`, `review_all.py` | Oct 5 → |
| **Re-check against supplied text** | `html_pages.py` (page splitter), `merge_md.py`, `prose_kn.py`, `html_to_kn.py`, `recheck.py`, `recheck_numbers.py`, `recheck_fix.py`, `refs_apply.py` (+ `rv/references.tsv`) | Nov 11 → |
| **Second pass** | `sp_apply.py`, `sp_report.py`, `sp_sanskrit.py`, `SECOND_PASS_BRIEF.md`, `bhumika_map.py`, `figures_sheet.py`, `extract_figures.py` | Nov 24 → |
| **Clean-up for print** | `cleanup_remarks.py`, `join_pages.py` + `JOIN_BRIEF.md`, `headings.py`, `contents_to_md.py`, own-preface skeleton | Nov 25 → |
| **Shared print step** | `publish/printfix.py` (footer marks, contents tables, bold/plain, lists, wide tables, build stamp), `style_footer.css`, `pdf_check.py`, `build_all.py` (→ `publish/BUILD_STATUS.md`), `frontmatter/embed.py` and `order.json` | Nov 26 → |

## 4. The layers of review that Vol 1 has had

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator's own care | a model viewing each page; `[?]` for doubt | whole volume | 15,934 lines, ≈ 9,000 `[?]` across Vols 1–2 (HISTORY) |
| 2. Outside reviewer | worklist rows 2–168 (Oct 17) | names, references, verse numbers | flags 989 → 841 |
| 3. User's numeral reading | review pages on the 600-dpi scan | 4,871 numeral crops | `[?]` 765 → 119; 447 references to hyphen form |
| 4. Word `[?]` pass | model re-reading on the better scan | doubtful words | 105 + 14 `[?]` left |
| 5. Script re-check | `recheck_numbers.py` against the supplied text | references | 20 corrections |
| 6. Second pass | Sonnet readers, Kannada vs English, all 720 pages | prose, numbers, names, sense | 1,548 repairs |
| 7. Join pass | Sonnet readers at 269 page turns | cut sentences | 177 mended, 90 gaps |
| 8. The user's reading of review PDFs | builds 01–10 | layout, bold, repeated lines, headings, abbreviations | rules A4 1–19 |

Not done for Vol 1: the user's own second reading of the second-pass repairs; any check of the Kannada text against the print (the scans are not in the repository, rule R7); the scholar sample; a check of the 35 incomplete sentences.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 5 | first print PDF (gaps as editorial notices) | 1,013 |
| Oct 5 | gaps translated and inserted | 1,249 |
| Oct 25–26 | after the numeral and `[?]` passes | 1,249–1,291 |
| Nov 25 | remarks removed, footer with page numbers | 1,253 |
| Nov 26 | whole-line notes removed; join pass; bold set plain | 1,191 → 1,098–1,106 |
| Nov 26–28 | title levels, English contents, Kannada book (801 pp.), build numbers 01–06 (English) | — |
| Nov 29 | through `build_all.py` with the framework: build 10 | **980** |

The Kannada book exists (`vol1_full_Kan.pdf`, 801 pages), with a note that its front matter is the raw machine-read text. No final copy has been made (`REVIEW COPY` is in every footer); the imprint (press, year from the colophon: 1947, Chamundeshwari Electric Press) is to be confirmed.

## 6. Where Vol 1 stands, and what is open (Nov 29 2026)

- **Source defects:** supplied p. 215 duplicates p. 216; pp. 345, 594–595 and 716 have no text; the guru portrait and thank-you page and a good king portrait need the scan PDF.
- **Translation gaps:** no English for printed pp. 372–373 and 447; 35 incomplete sentences (spreadsheet); 90 page-turn gaps (`junction_repairs.tsv`); grammar and some Special Topics passages are summaries, not translations; the second pass added nothing that the English lacks.
- **Doubts left as printed:** 108 `[?]` and 14 `[sic]`; about 78 `open.tsv` rows (Kannada numbers that look odd or contradict their own totals, applied as printed); scholars' names on pp. 310–311 changed to the Kannada's forms (look at them once with a scholar); 262 Kannada misprints listed.
- **Print:** a defect found in the last build: PDF p. 595 shows a whole paragraph as a chapter-level heading (not yet traced); the Śākhā lists (earlier PDF pp. 74–75) and the sūtras on their own lines were on the user's list; the other volumes use the same shared step.
- **Sanskrit layers:** Saṃhitā, Pada and bhāṣya are to be taken from the Wikisource index (K9); for Vol 1 that includes the Bhūmikā (export M00). That replacement has not been run for Vol 1.

## 7. What Vol 1 taught the project (from `docs/LESSONS.md` and the records)

1. A scan-period draft is only as good as its numerals: reading by crops and by the user, not by guess, found hundreds of errors; the supplied text later settled most of the rest.
2. A count of `[?]` by grep is not a count of doubtful places (118 hits, 73 of them remarks about the `[?]` pass).
3. A per-page agent re-check costs about 16k tokens a page; scripts first, readers second (Vol 1 measured); the second pass later cost 9.5k a page.
4. A remark can be a marker the builder needs: removing the session notes dropped five chapters from the PDF (1,291 → 1,070 pages) because `vol1_clean.py` inserts the gap translations at those notices.
5. A structural CSS selector restyled 698 paragraphs (`p > strong:only-child`); mark classes in HTML.
6. Do not ask the user to review long lists; settle by rule and keep a list for a later scholar sample.
7. Sanskrit lines are derived data; the second pass must not hand-edit them (hundreds of edits in Vols 6 and 1 were wasted).
8. Check `origin/main` and `refs/` before saying a source is missing (the Bhūmikā export was already there).

## 8. Sources used for this report

`vol1/README.md`, `STATUS.md`, `vol1_state.md`, `vol1_runbook.md`, `vol1_handoff.md`, `vol1_pass_log.md`, `vol1_qmarks_log.md`, `vol1_review_prompt.md`, `CONTINUE_PROMPT_HTML.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/second_pass/*`, `review/open_readings.tsv`, `review/junction_repairs.tsv`, `review/removed_remarks.tsv`, `data/*.tsv`; `archive/README.md`, `archive/vol1/tools/*`, `archive/vol1/review/*`; `docs/HISTORY.md`, `LEGACY_SCAN_WORKFLOW.md`, `LESSONS.md`, `REQUIREMENTS.md` (A4, L, M), `DESIGN.md` §14; the git log of `vol1/`, the old root paths, `publish/` and `tools/rv/` (commit hashes quoted in the text).

*Caveats.* The first translation (before Oct 2) is described from the conventions files and the first commit; the number of sessions and the exact dates are not in the repository. Reader token counts are those the harness reported to the dispatcher. The build page counts are from the commit messages and `STATUS.md`; only the Nov 29 figure (980) was checked now.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol1/`, `vol1/review/`, `archive/vol1/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol1/pubcfg.json` | 2026-11-26 | Vol 1: Kannada book built (801 pages); build numbers in the footer; wide tables fit the page; both Vol 1 books rebuilt (English build 01, Kannada buil |
| `vol1/review/Vol1_pictures.pdf` | 2026-11-25 | Vol 1 second pass: Bhūmikā ↔ Wikisource export M00 map, Wikisource coverage of Sūktas 1–2 (18 Ṛks, none missing), pictures sheet (10 pictures extracte |
| `vol1/review/accent_report.tsv` | 2026-11-04 | Vol 1: add Vedic accent marks to Rik citations from the accented Mandala reference (accent_volume.py --cite); spelling unchanged |
| `vol1/review/junctions/` | 2026-11-26 | Vol 1: 177 sentences cut at page turns mended against the Kannada (90 gaps listed); edition's own English of Part II not printed twice; contents with  |
| `vol1/review/pilot_levels_Eng.pdf` | 2026-11-26 | Contents pages follow the original with this book's page numbers (both Vol 1 books); pilot of the title levels on chapters 1-2 (pilot PDFs, mapping, s |
| `vol1/review/pilot_levels_Kan.pdf` | 2026-11-26 | Contents pages follow the original with this book's page numbers (both Vol 1 books); pilot of the title levels on chapters 1-2 (pilot PDFs, mapping, s |
| `vol1/review/refs_applied.tsv` | 2026-11-18 | Vol 1: reference names made uniform by the one list (refs_apply: en deva 21, en latin 14, en latin-twin 7) |
| `vol1/review/review_PDF101-150.json` | 2026-10-24 | Vol 1 numeral review pages PDF 101-150 and 151-200 (table pages 117-118, 138-139 left out) |
| `vol1/review/review_PDF151-200.json` | 2026-10-24 | Vol 1 numeral review pages PDF 101-150 and 151-200 (table pages 117-118, 138-139 left out) |
| `vol1/review/review_PDF201-300.json` | 2026-10-25 | Vol 1 numeral review pages PDF 201-300 and 301-400 (scan parts 3-4 registered; duplicate/missing pages mapped) |
| `vol1/review/review_PDF301-400.json` | 2026-10-25 | Vol 1 numeral review pages PDF 201-300 and 301-400 (scan parts 3-4 registered; duplicate/missing pages mapped) |
| `vol1/review/review_PDF401-500.json` | 2026-10-25 | Vol 1 numeral pass: scan parts 5-6 (PDF 401-600), page map with duplicate/missing pages, Latin-type filter, review pages PDF 401-500 and 501-600 |
| `vol1/review/review_PDF501-600.json` | 2026-10-25 | Vol 1 numeral pass: scan parts 5-6 (PDF 401-600), page map with duplicate/missing pages, Latin-type filter, review pages PDF 401-500 and 501-600 |
| `vol1/review/review_PDF6-100.json` | 2026-10-24 | Vol 1 numeral pass: page map, numeral locator and review-page builder for the better scan; review page PDF 6-100 |
| `vol1/review/review_PDF601-700.json` | 2026-10-26 | Vol 1 numeral review: PDF 601-700 review page; scan parts 7-10 in cfg, offset 28 through PDF 700 |
| `vol1/review/review_PDF701-743.json` | 2026-10-26 | Vol 1 numeral review pages PDF 601-700 (English lines filtered) and 701-743 (to printed p. 715, end of the English file) |
