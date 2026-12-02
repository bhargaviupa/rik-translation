# Volume 5 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol5/` (STATUS.md, README.md, vol5_state.md, parts/, review/, review/second_pass/ incl. STATUS_REPORT.md and sieve.md, data/), `archive/vol5/`, `docs/HISTORY.md`, `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/parallel_pass/`, `docs/REQUIREMENTS.md` (Part L row, M5a), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol5/`, `archive/vol5/` and the old root files `Rigveda_Samhita_Vol5_*`. "Checked now" marks a figure I counted or measured today. Commit times are author times, not strictly ordered where branches were merged. Build commits that touched several volumes (Oct 8–25) are left out.*

## 0. What Volume 5 is

The fifth volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 47–61** (the Fourth Adhyāya of the First Aṣṭaka), printed pp. 1–529 (p. 530 blank), **plus the Kannada Pariśiṣṭa on the deities and persons of the Ṛgveda**, printed pp. 531–708, which the user asked to have translated and which was appended to the same file (152 Ṛks in all, `ws_coverage.tsv`). Files in `vol5/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol5_English_Translation.md` | the English (11,921 lines, 2.30 MB; checked now) |
| `Rigveda_Samhita_Vol5_Kannada_Text.md` | the Kannada book from the supplied files (second pass stage S1) |
| `html/rig_5_1.md` … `rig_5_7.md` | the user's supplied text in seven files, pp. 2–708; 32 pictures in `html/figures/` |
| `review/vol5_full.pdf`, `vol5_full_Kan.pdf`, `Vol5_pictures.pdf` | English print review copy (1,048 pp.), Kannada book (752 pp.), contact sheet (24 pp.) (`pdfinfo`, checked now) |
| `review/second_pass/` | sieve, 52 batch files, `findings.tsv`, `questions.tsv`, `ws_coverage.tsv`, `STATUS_REPORT.md`, `reader_prompt.md` |
| `review/exp15`, `exp40`, `html_repair_log.tsv`, `html_errors_found.tsv` | the Nov 5 pilot and experiments (HTML text against the scan) |
| `parts/`, `data/source_fixes.tsv`, `archive/vol5/` | worker states v5a–c, w5a–g; `source_fixes.tsv` is empty (no supplied text edited); old edit lists and 36 scan-period scripts |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from page scans | Oct 4 16:05 – Oct 5 01:35 | Sūktas 47–61 in about 100 commits |
| 2. Pariśiṣṭa translated | Oct 5 ~04:00–04:29 | pp. 531–708 appended at the user's request |
| 3. First print build | Oct 5 | print PDF 1,031 pp. (HISTORY) |
| 4. Parallel numeral/`[?]`/accent pass | Oct 28–29 | workers v5a, v5b, v5c, then w5a, w5b, w5c; `[?]` 1,918 → 1,238 at the first merge |
| 5. Reference pass on the Pariśiṣṭa pp. 578–708 | Oct 30 | review pages of 2,864 reference crops; user's readings; workers w5d–w5g |
| 6. Pilot of the supplied HTML text | Nov 5 | `[?]` of pp. 1–184 repaired from the user's text; two blind-reading experiments |
| 7. Supplied text, glosses, names | Nov 17–19 | seven files, whole volume; 91 `GLOSS`; names unified |
| 8. **Second pass** | Nov 24 (to 23:10), closed Nov 25 | 52 Sonnet reader batches, 1,420 repairs applied |
| 9. Front matter, Kannada PDF | Nov 26–28 | references, Pīṭhike, English contents, Kannada book 752 pp. |

## 2. Chronology

### 2.1 Oct 4–5 — the first translation (from scans)

- **Source and method:** the old scan `Rig_Vol5.pdf` (724 pp.; printed = PDF − 16; printed p. 1 = PDF 17) read as page images by the scan-period method (`docs/LEGACY_SCAN_WORKFLOW.md`); the lessons of Vol 5 recorded in HISTORY: keep Vyākaraṇa notes short and name only legible sūtras; a sūkta may end with only the grammar paragraph; the last sūkta of an adhyāya is followed by a Sanskrit colophon and a Kannada closing line (transcribe in three layers); an appendix of continuous prose can be done about 4 pages per batch with a short progress note.
- **Dated commits (git):** set-up with contents table and abbreviation key Oct 4 16:05 (`75ca2ff9b`); Sūkta 47 complete 16:14; 48 at 16:32; 49 at 16:45; 50 at 16:57; 51 17:10–17:25; 52 and 53 by 17:48; 54 at 21:42; 55–57 Oct 5 00:36–00:45; 58–60 by 01:17; "Vol 5 complete: Sūkta 61 Rik 16, close and colophon" Oct 5 01:35 (`4a2135260`). **Pariśiṣṭa** (Kannada prose on deities and persons, printed pp. 531–708, translated at the user's request): commits of about four pages each between 04:02 and 04:29 on Oct 5, complete with "Fathers end, Yama, final page (pp. 706–708)" (`4c38230ad`).
- **Weakness recorded at the end of the file:** numerals of Brāhmaṇa/Nirukta/Ṛg/Uṇādi/Pāṇini references are `[?]` throughout Sūktas 58–61; most reference numerals in the Pariśiṣṭa (small Kannada digits) are "?" or as read and unverified; the "Printed p. 644" marker is missing. `[?]` stood at 1,918 when the pass began (HANDOVER).

### 2.2 Oct 5 — print build

Print PDFs of all five volumes were built with the pilot toolchain (`b91cd66d4`, Oct 5 08:36): Vol 5 **1,031 pp. including the Pariśiṣṭa** (HISTORY; built with `publish/build_vol45.py 5 full`, cleaner `publish/vol45_clean.py`; Ṛk counts checked against the standard counts, Sūkta 59 has 7 "per the source"). docx rebuilt at 16:10.

### 2.3 Oct 28–30 — the numeral, `[?]` and accent pass

- **Set-up (Oct 28, `016711936`):** folder `vol5/` (README, state, runbook, pass log, scans, review, tools). The user uploaded a better scan on Oct 28 (parts of 100 PDF pages). **Page map** found by the workers: PDF 17–247 printed = PDF − 16; pp. 232–233 missing (read from the old scan PDF 248–249); PDF 248–465 printed = PDF − 14; PDF 466–467 duplicate pp. 450–451; PDF 468–724 printed = PDF − 16 (p. 531 = PDF 547; p. 644 = PDF 660).
- **First run (Oct 28–29, 3 workers):** **v5a** pp. 1–211 (done through Ṛk 49.1, p. 94), **v5b** pp. 212–391 (through 53.7), **v5c** pp. 392–708 (through 60.2); paused by the user on Oct 29 (about 04:40 UTC) and merged into `main` (`672e4e201`, `95af1a4a9`, `1eda0411e`); `[?]` 1,918 → 1,238.
- **Second run (Oct 29, 3 workers by pages left):** **w5a** (Ṛk 49.2–end of 51; 53.8–end of 53; about 130 pp.), **w5b** (Sūktas 54–56; 60.3–61; about 151 pp.), **w5c** (the Pariśiṣṭa, about 178 pp.), branches `claude/pass2-vol5-a/b/c`; commits from 05:18 ("w5a: Sūkta 49 Ṛk 4 and close"). User decision, Oct 29 afternoon: skip the Pariśiṣṭa from p. 577 and stop w5c; **reversed later the same day**: w5c continues from p. 577 under the tightened "`[?]` lines only" rule (`SHORT_SESSIONS.md`). Pariśiṣṭa pp. 531–576 were proofed by w5c and merged (`98dd886`).
- **Oct 30 — the Pariśiṣṭa references:** a review-page builder adapted from Vol 1 produced **HTML review pages of 2,864 reference crops for pp. 578–708** (`85ed46eab`, Oct 30 01:02); the user's readings came back and were applied in steps: 4 readings p. 578 (`64e8c7c3b`); 116 machine readings left unchanged by the user accepted for pp. 583–600 (`2f5868b47`); 3 more for pp. 601–609 (the earlier message said 144, 141 were applied); 21 leftover readings (1 skipped). Four more workers cleared the references that still carried "?" : **w5d** (from p. 578), **w5e** (pp. 626–708, one check page per 3–5 pages, e.g. "check page 675–678"; digit glyph rules recorded), **w5f** (pp. 578–625, 62 flagged refs settled; p. 590 held a whole passage not on that page, removed and set to the print), **w5g** (28 changes; a doubts page `Vol5_doubts_p578-625.html`). w5d stopped "on coordinator order (user asked to stop)", the others reached "RANGE DONE". The user's readings from the doubts page were recorded and **not applied** (`archive/vol5/review/pending_doubts_p578-625_user_readings.txt`; on Nov 24 all five readings were found already in the English).
- **Result:** docx, plain PDF and print PDF rebuilt on Oct 30 (`99a98f7cd`, 15:57); **`[?]` 318 and `[accent ?]` 103 in the md at that commit** (counted now from the commit). The Saṃhitā accents were read from the print by hand and were not replaced from the reference.

### 2.4 Nov 3–8 — scans out of git

Nov 3: root scans moved into `volN/scans/`; Nov 8: scans purged from all git history (originals held by the user); Nov 13: built files removed from the volume folders and the scan-period scripts moved to `archive/vol5/` (36 scripts, e.g. `build_review_v5.py`, `build_verify_v5.py`, `refs_w5d.py`, `parens_w5d.py`, `ltile_w5c.py`).

### 2.5 Nov 5 — pilot of the supplied HTML text

12 commits, 07:43–08:38. The user supplied the machine-read text of pp. 1–85 as HTML (`rig_5_1.html`) and then pp. 85–184 (`rig_5_2.md`). **Pilot:** `[?]` of printed pp. 1–85 repaired from the HTML as base text, checked on the scan where they disagree: 53 edits (`html_repair_log.tsv`, 84 lines), then 19 numeral repairs and 8 more `[?]` for pp. 85–184. Errors of the HTML found against the scan are in `html_errors_found.tsv` (6 rows; e.g. *praskaṇva* misread; the user confirmed the print on several readings the same morning). New shared tools: `tools/rv/html_pages.py`, `repair_worksheet.py`, `kannada_to_deva.py`, `compare_html_scan.py`. **Experiments:** 3 Sonnet agents read 15 random pages blind from the scan and 8 agents 40 random pages; the comparison sheets list every differing spot (`exp15/all_differences.tsv`, 296 lines; `exp40/all_differences.tsv`, 866 lines, both including a header) and a random 40-spot sample each for the user's verdict (`sample40_for_adjudication.tsv`; the verdict column is empty in the repository). STATUS.md records them as "the basis of the decision to use the supplied text as base from Vol 15 on".

### 2.6 Nov 17–19 — supplied text complete, glosses, names

- **Supplied text (user):** Nov 17 files 1, 2, 3 and 6 (pp. 2–286, 486–584; replacing the pilot's two files); the same day `rig_5_45.md` (pp. 273–468); Nov 19 file 7 (pp. 584–708) and file 5 (pp. 468–485). The whole volume pp. 2–708 is covered (672 page heads found; 36 page numbers have no head of their own; pp. 273–286 stand in two files, p. 584 in two). The 32 pictures were moved to `html/figures/`.
- **Nov 17–18:** 66 + 25 = 91 labelled glosses replaced by `**GLOSS**` (`glosses_removed.tsv`; 18 labelled lines left); reference names unified by `refs_apply.py 5` (en deva 97, en latin 1,807, twin 96, places 3; `refs_applied.tsv` 2,531 lines, checked now).

### 2.7 Nov 24–25 — the second pass

Made in one session with the then-new shared tools (`tools/rv/second_pass_sieve.py`, `second_pass_page.py`, `second_pass_apply.py`, `second_pass_merge.sh`, `prose_kn.py --vol`, `figures_sheet.py`); made the same day as Vol 6's and before Vol 1's, whose pass later used `sp_apply.py` and `sp_report.py`. Commits run from S0 at 09:49 to S6 at 23:10 on Nov 24.

- **S0 sieve** (`sieve.md`): seven supplied files, 672 page heads for pp. 2–708; **before** the reading: references only in the English 923 tokens over 486 pages; plain numbers only in the English 400 over 237 pages; 16 Devanagari quotations not found; `[?]` 228 (132 pages); `[sic]` 64; bracketed remarks 385; `GLOSS` 91. The sieve could not run `batch.py audit 5` (no `volcfg.json` for a legacy volume).
- **S1:** the Kannada book from the supplied files (pp. 273–286 from file 3, p. 584 from file 7).
- **S2/S3:** a pilot on pp. 350–359 (21 findings, 18 applied; the pilot cost about 140k tokens, so batches were set at **15 pages instead of 30**; batch 1 about 197k agent tokens), then 52 batches of 10–18 pages, one fresh Sonnet reader at a time, each followed by `second_pass_apply.py 5`, a commit and a push. **Totals (STATUS.md):** all supplied pages 2–708 read once; **1,625 findings; 1,420 repairs applied** to the English (each a line of `review/repair_log.md`, text-exact), **205 left as questions** (`questions.tsv`). After: references only in the English 923 → 665; plain numbers 400 → 380; `[?]` 228 → 109; `[sic]` 64 → 62; `GLOSS` unchanged (91). Batch 18 lost its report to the usage limit (file complete, list of unchecked pages lost); batch 50's first try was lost and re-run; batch 25 changed 14 and batch 29 about 60 reference numbers (Pariśiṣṭa) to the supplied ones.
- **Not read (no supplied text):** pp. 232–233, 260, 290, 318, 324, 338, 366, 372, 390, 408, 414, 422, 434, 440, 458, 484, 506, 514, 518, 604; p. 180 and p. 84; their English comes from the older scan and is unchecked.
- **S4–S6:** `ws_coverage.tsv` — all 152 Ṛks of Sūktas 47–61 have Saṃhitā, Pada and bhāṣya in the Wikisource index, none missing, none twice, and the English has all 152; `Vol5_pictures.pdf` — 30 pictures in the supplied text (pp. 87–515, all in the Ṛk part), none transcribed; the first supplied file holds no cover picture.
- **Nov 25:** the Sanskrit words of every applied repair were looked up in the Wikisource index (`second_pass_sanskrit_check.py 5` → `sanskrit_check.tsv`, report only); **three repairs were reverted** (pp. 437, 109, 123; `390c1dfcb`, 05:18) and their findings rows marked; the questions list was cleaned, typed and sorted (`second_pass_questions.py 5`); merged into main (`58423a7ac`, `28de1c278`).
- **Method note:** at this time the second pass still produced a question list for the user (205 rows). On Nov 25 the user ruled "no question lists for the editor" and the second-pass method was reset (CLAUDE.md); Vol 5's list was therefore made before that rule and is not settled by default.

### 2.8 Nov 26–28 — references, front matter, Kannada book

- Nov 26: reference names unified in all volumes (`A. Ve.` → `Ath. Saṃ.`, `Tā. Brā.` → `Pa. Brā.`, `Īśa.` → `Īśa U.`; numbers proven unchanged; `6cf119bfc`, `55d14d604`).
- **Nov 28:** Pīṭhike in English and Kannada by `en_front.py` (one direct request, Sonnet, in 7,157 / out 2,857 tokens, $0.043; front matter $0.154; `review/preface_cost.md`, `parts/batch_costs.md`); a header OCR junk line removed from the inserted Kannada Pīṭhike and page ii of it marked (`47a673e64`, `d2688c344`); English contents written into the md (162 entries, 15 sūktas, pp. 1–707; `repair_log.md`), Preface moved to the top; Kannada review PDF built with the printed contents page (752 pp., `16aa3b63f`).

## 3. Tooling, by purpose

| Purpose | Tools (where) | Used in |
|---|---|---|
| Reading scans, numerals | `view.py`, `view_v5b.py`, `zoom_w5a.py`, `tiles_w5c.py`, `strips_w5b.py`, `apply.py`, `apply_v5a.py`, `apply_w5c.py`, `qctx.py` (`archive/vol5/tools/`) | Oct 28–29 |
| Reference review pages | `build_review_v5.py`, `build_verify_v5.py`, `make_artifact_v5.py`, `doubts_v5.py`, `refs_w5d.py`, `parens_w5d.py`, `flags_w5d.py`, `andq_w5g.py` | Oct 30 |
| Parallel pass | `docs/parallel_pass/` | Oct 28–30 |
| Print build | `publish/build_vol45.py`, `vol45_clean.py`, `voice.py` | Oct 5, Oct 30 |
| Supplied-text pilot | `html_pages.py`, `repair_worksheet.py`, `compare_html_scan.py`, `kannada_to_deva.py` | Nov 5 |
| Names, glosses | `refs_apply.py`, `gloss_marker.py` | Nov 17–26 |
| Second pass | `second_pass_sieve.py`, `second_pass_page.py`, `second_pass_apply.py`, `second_pass_merge.sh`, `second_pass_sanskrit_check.py`, `second_pass_questions.py`, `prose_kn.py`, `figures_sheet.py`, `extract_figures.py` | Nov 24–25 |
| Front matter | `en_front.py`, `contents_to_md.py`, `publish/volbook.py`, `printfix.py`, `build_all.py` | Nov 28 |

## 4. Layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1 | translator's own care (Oct 4–5) | Sūktas 47–61 and Pariśiṣṭa | 1,918 `[?]` |
| 2 | parallel pass, 6 workers (Oct 28–29) | pp. 1–577 (and from 577 under the tight rule) | `[?]` 1,918 → 1,238 → 318 (Oct 30) |
| 3 | user's reading of review pages for the Pariśiṣṭa references (Oct 30) | pp. 578–609 and the doubts pages 578–625 | 4 + 116 + 3 + 21 readings applied; doubts-page readings recorded |
| 4 | reference workers w5d–w5g | Pariśiṣṭa pp. 578–708 | bare-`?` references settled |
| 5 | HTML pilot (Nov 5) | pp. 1–184 | 53 + 19 + 8 edits; HTML errors found on the scan |
| 6 | second pass by Sonnet readers (Nov 24) | pp. 2–708 except ~22 pages | 1,420 repairs, 205 questions |
| 7 | Sanskrit check against Wikisource (Nov 25) | applied repairs | 3 reverted |
| 8 | Wikisource coverage check | 152 Ṛks | none missing, none twice |

Not done: the remark clean-up of M5a (no `removed_remarks.tsv`); the user's second reading of the repairs; the 205 questions; a reader pass on the ~22 pages missing from the supplied text; Saṃhitā accents from the reference.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 5 | first print PDF incl. Pariśiṣṭa | 1,031 |
| Oct 30 | rebuilt after the pass | — (not in the commit) |
| Nov 28 | `build_all.py`: `[?]` 375, `[sic]` 76, 4 page headings of the original in the body, 345 "original p. N", 167 paragraphs joined over a page turn | 1,048 |
| Nov 28 | Kannada book | 752 |

The BUILD_STATUS `[?]` of the PDF (375) is higher than the 109 counted in the md because the print step counts text lines it prints; I did not trace the difference.

## 6. Where Vol 5 stands (Nov 29 2026)

Counts checked now in the md: `[?]` 109, `[sic]` 40, `GLOSS` 91, `NOTE` 2, `[accent ?]` 103. Open (STATUS.md): the 205 questions; p. 354 Pratipadārtha (four Kannada lines wholly missing from the English, row marked NOT APPLIED); legacy remarks and glosses unchanged; `findings.tsv` mixes R-codes and H-codes between batches; "hail" for ಸಿಡಿಲು (thunderbolt) rendered inconsistently; Sanskrit forms written by readers to be spot-checked; Uṇādi sūtra numbers in two numberings (bhāṣya vs the Kannada commentary) — batch 49 left "editor to decide"; the printed p. 84 (inside file 1's p. 83 head) to be looked at; pp. 273–286 and 584 stand in two files; no final copy while `GLOSS` markers remain.

## 7. Lessons from Vol 5

1. Blind reading of the scan against the supplied text (exp15/exp40) was the basis for using the supplied text as the base text of later volumes.
2. A batch of 30 Kannada pages does not fit an agent's context; 15 pages per batch for a dense volume (pilot 140k tokens for 10 pages).
3. A sieve cannot tell an English error from a notation difference ("I-32-6" against "1.32.6"): its counts are candidates, not errors.
4. Sanskrit typed by a reader must be checked against the reference (3 of the repairs were reverted).
5. Small Kannada digits near each other (2/7 above all) need crops at 500–900 dpi and a glyph rule recorded per scan (w5d/w5e notes).
6. Pages without a head are first pages of a sūkta or section and their text stands in the file under the neighbouring head, but some pages (22 here) are absent altogether.

## 8. Sources used

Header list; `vol5/review/second_pass/*`, `exp15/README.md`, `exp40/README.md`, `html_repair_log.tsv`, `html_errors_found.tsv`, `preface_cost.md`; `vol5/parts/*_state.md`; `docs/parallel_pass/*`; git log of `vol5`, `archive/vol5`, `docs/parallel_pass` (hashes in the text).

*Caveats.* The first translation of Oct 4–5 is known from commit titles and times; the Pariśiṣṭa's start time is inferred from its first dated commit (04:02). The 1,031-page figure of Oct 5 is from HISTORY. The 318 vs 228 `[?]` figures (Oct 30 commit count vs the Nov 24 sieve) come from two different counters and the Nov 5 pilot repairs may account for part of the difference; not verified. The time of the user's readings of the review pages is known only from the commits that applied them. `vol5_state.md` still says "pass not started" in its status line; its first paragraph and the parts files are the current record.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol5/`, `vol5/review/`, `archive/vol5/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol5/contents_en.json` | 2026-11-28 | Contents scans for Vols 21–25, 27; contents data in progress (Vols 5–7 English drafts) |
| `vol5/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol5/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol5/vol5_pass_log.md` | 2026-10-28 | Add vol5/ folder (README, state, runbook, pass log, scans/, review/, tools/) |
| `vol5/vol5_runbook.md` | 2026-10-28 | Add vol5/ folder (README, state, runbook, pass log, scans/, review/, tools/) |
| `vol5/review/doubts_w5g.json` | 2026-10-30 | Vol 5 Pariśiṣṭa pp. 578-625: settle unsettled refs and 'and ?' items; doubts page |
| `vol5/review/glosses_left.tsv` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol5/review/preface_notes.tsv` | 2026-11-28 | Pīṭhike: English+Kannada for Vols 3-6 (new tools/rv/en_front.py), Kannada for Vol 10, Vol 1 heading; PUBLICATION_TODO |
