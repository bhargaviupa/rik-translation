# Volume 10 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol10/` (STATUS.md, README.md, TODO.md, vol10_state.md, vol10_runbook.md, PHASE2_WORKER.md, parts/, numerals/, review/, review/second_pass/), `archive/vol10/tools/`, `docs/LESSONS.md`, `docs/REQUIREMENTS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol10/`, `archive/vol10/` and the old root file `Rigveda_Samhita_Vol10_*` (174 commits; listed with `git log --reverse`). Dates and counts are those of the records; "checked now" means a command run for this report. Vol 10 has no `CONTINUE_PROMPT*`, no `parts/batch_costs.md` and no `HISTORY.md` entry of its own.*

## 0. What Volume 10 is

Maṇḍala 1, **Sūktas 122–136** (the First Adhyāya of the Second Aṣṭaka), printed pp. 2–707 (printed = PDF − 21; header "Maṃ. 1 A. 18 Sū. N"); 15 sūktas, with the Pīṭhike (pp. i–ix) and the contents table before them. Legacy volume: translated from page scans in Oct 2026. Files in `vol10/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol10_English_Translation.md` | the English, main file (2.7 MB; checked now: 34 `[?]`, 38 `[sic]`, 2 `GLOSS` markers) |
| `Rigveda_Samhita_Vol10_Kannada_Text.md` | the Kannada book made by script from the supplied text, pp. 2–707 (706 pages, no gaps) |
| `html/` | the user's machine-read text, two files (pp. 2–379, pp. 380–707) |
| `numerals/` | the user's seven numeral sheets (`Rigveda_Clean_Numerals_10_1..7.xlsx`), merged sheet, Nov 18 alignment and logs |
| `review/` | doubts JSON per worker, numeral logs, `repair_log.md`, `refs_applied.tsv`, `second_pass/`, review PDFs (`vol10_full.pdf`, `vol10_full_Kan.pdf`) |
| `parts/` | per-worker state files (`state_u01`–`u23`, `u70`–`u72`, `session_state.md`, `units.json`) |
| `contents_en.json`, `contents_src/`, `pubcfg.json` | contents and print configuration |
| `scans/` | only a README: the scan PDFs were removed from the tree on Nov 7 and purged from history on Nov 8 |

Vol 10 has no printed English, word meanings or Bhāvārtha (REQUIREMENTS: family B English file).

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Translation from scans | Oct 16 (03:39–16:38) | Pīṭhike, contents and all 15 sūktas committed in one day |
| 2. First print build | Oct 17 | .docx and .pdf, 676 pp. |
| 3. Correction set-up, numeral sheets | Nov 2 | volume folder made; user's numeral sheets 1–7 applied |
| 4. Scan re-reading ("pass2") | Nov 2 | 23 page-range workers, PDF 7–727; `[?]` 2,869 → about 1,850 |
| 5. Housekeeping | Nov 3–18 | scans moved, accents added, names unified, numeral alignment, glosses |
| 6. Supplied text, second pass | Nov 27 | machine-read text pp. 2–707; Kannada book; `[?]` 1,852 → 35 |
| 7. Contents, Kannada book, print rules | Nov 28 | contents from the user's scan; Kannada PDF; English contents; Preface moved to top |

## 2. Chronology

### 2.1 Oct 16 — the first translation (from scans)

- **Source:** `Rig_Vol10.pdf`, 728 PDF pages, 300 ppi 1-bit (Git LFS), read as page images. Method of the scan period (`docs/LEGACY_SCAN_WORKFLOW.md`): look at the page, three-layer Sanskrit, `[?]` for doubt, append-only file with one progress note.
- **Record:** set-up commit `f5d76ab5f` at 03:39; then sūkta by sūkta, usually 4–8 pages per commit in the early sūktas (122–129) and 2 pages per commit in the last ones (133–136, one commit a minute from 15:45 to 16:38). Sūkta 122 complete at 04:56; 127 by 09:38; 128 at 09:51; 129 at 10:49; 130 at 14:08; 131 at 14:29; 132 at 14:36; "Sūkta 136 complete — Volume 10 translated (pp. 706–707, colophon)" at 16:38 (`2beffbedb`).
- **Interleaved checks (Oct 16 04:15–09:52):** the reader's own OCR of the scan was used to settle numeral `[?]` marks and non-numeral readings for the first pages (Pīṭhike, pp. 1–30; "OCR reference lists" for pp. 37–364). Uṇ. Sū. 1-157 was "confirmed by OCR".
- **Not recorded:** which agents or sessions did the work, and tokens or cost; the commit messages carry only page ranges. The output file's last progress note listed open flags: p. 534 introduction, stray Kannada transliteration (Sūkta 131 Ṛk 4, p. 486), Yajus quotations on pp. 330–368, a few known slips (Sūkta 129 Ṛk 9 *pathā*, etc.). The file then had **2,869 `[?]`** and 878 headings (`vol10_state.md`).
- **Oct 17 02:56:** first .docx and .pdf, 676 pages, "Devanagari count 237,647 matches the .md" (`e662db755`).

### 2.2 Nov 2 — correction set-up, numeral sheets, scan re-reading

- **Set-up (07:06–07:14):** `vol10/` made like Vol 13 (README, state, runbook draft, START_PROMPT, tools). Method decided by the user the same morning: **Phase 1 = apply the user's numeral sheets without viewing the scan; then stop and ask for an explicit yes before Phase 2 (page reading); Sonnet only.**
- **Phase 1 (09:50–12:43):** the user's seven sheets (each PDF part of 100 pages; global PDF page = sheet page + 100·(N−1)). First sheets 1–2 (PDF 1–200) applied by `apply_numerals.py` (61 sites: 50 confirmed, 9 corrected, 2 filled; `[?]` 2,869 → 2,807), then sheets 3–7 by an *ordered alignment per page* (`apply_numerals_aligned.py`), with 80+ lower-score pairs left in `review/numerals_aligned_review_v10.tsv`. Logs: `numerals_applied_v10.tsv` (305 lines, checked now), `numerals_report_v10.tsv`.
- **Phase 2 trials (11:58–12:29):** PDF 44–53, 60–68, 73–74 re-read from zoomed crops (`page.py`, strips and zooms).
- **Phase 2 waves (12:46–16:01):** worker instructions (`PHASE2_WORKER.md`), a unit plan (`parts/units.json`) and tools (`qlist.py`, `newunit.sh`, `mergeunit.sh`, `doubt.py`) were written; workers ran per page range on branches `claude/pass2-vol10-uNN`, merged into `claude/pass2-vol10`: units u01 (PDF 7–26) to u23 (PDF 300–313) and u70–u72 (PDF 708–727). Every zoomed place was written to `review/doubts_v10_<unit>.json` for the user. Examples in the commit messages: refs taken from the sheets, words re-read (`niṣṭhamāno yamute → niṣṇ[?]hamāṇo yamate`), `[?]` removed on clearly read words. **107 commits touched `vol10/` that day** (checked now). The record does not show whether the workers finished PDF 314–707: the units go up to u23 (PDF 300–313) plus the tail units; `vol10_state.md` still says "Phase 2 NOT started: waiting for explicit yes" (it was not updated after the waves), and `parts/session_state.md` says remaining `[?]` are "mostly doubtful words; page-reading pass not yet started in bulk".

### 2.3 Nov 3–18 — housekeeping and the numeral alignment

- **Nov 3:** scans and the volume files moved into `vol10/`; tool paths updated. **Nov 4:** Vedic accent marks added to the Saṃhitā blocks of Vols 8–11 from the accented Maṇḍala 1 reference (`accent_volume.py`), spelling unchanged.
- **Nov 7–8:** scan PDFs removed from the tree at the user's confirmation (d886fcd2b), then purged from all git history (6b7dbd8d2; originals held by the user).
- **Nov 13:** built Word/HTML/PDF files removed from the volume folder; scan-period scripts moved to `archive/vol10/tools/` (13 scripts: `page.py`, `view.py`, `numsheets.py`, `apply.py`, `apply_numerals*.py`, `numerals_report.py`, `doubt.py`, `qlist.py`, `cfg.py`, `append_en.py`, `newunit.sh`, `mergeunit.sh`).
- **Nov 18:** (a) reference names made uniform by the one list (`refs_apply.py`: Devanagari 26, Latin 1,247, twin lines 26; `review/refs_applied.tsv`, 1,300 lines checked now); (b) numeral alignment of the seven sheets merged by global PDF page: `[?]` dropped on 15 numerals (18 tokens) equal to the sheet, 1 reference changed (10-63-15 → 10-63-16), and a list for the user (`numerals/Vol10_for_user_Nov18.tsv`: 359 sheet rows that differ from the English and were not applied, 29 numerals still `[?]`); (c) the gloss session: 0 labelled glosses by script, 2 by hand list; the volume now holds 2 `**GLOSS**` markers (`glosses_removed.tsv`, `glosses_left.tsv`).

### 2.4 Nov 27 — supplied text and the second pass

- **12:16–12:24:** the user's machine-read text, part 1 (pp. 2–379) and part 2 (pp. 380–707), in `vol10/html/`; the Kannada Text file for the whole volume made by `kn_full.py` (706 pages). A `[?]` inventory (`qmark_resolve.py`, `qmarks.tsv`: **1,852 marks**).
- **Decisions the same day:** 12:22 the volume was to be converted to `**NOTE**` style; 12:29 **skipped** (user): Vol 10 stays in the legacy `[?]`/`[sic]` form like Vols 2–6, and the second pass removes a `[?]` only where the supplied text settles it with certainty. Sūkta list, Saṃhitā/Pada/bhāṣya blocks come from the Wikisource reference and are not touched.
- **Page-by-page batches (12:37–13:15):** pilot pp. 300–309, then pp. 2–31, 32–61, 62–91, 92–121, 122–151, 152–181, 182–211, one Sonnet reader per batch (`SECOND_PASS_BRIEF.md`, `sp_apply.py`): they removed only 58 of the 1,852 marks. Reason recorded in LESSONS: 61% of the marks stood inside the translator's own remarks and 33% in Sanskrit blocks that readers were told to leave alone. Pages 2–31 were mostly script-assisted, not read as prose (batch 2's own note).
- **Mark-only route (13:24–14:17):** `qmark_strip.py 10 --write` cleared **753** marks by script (597 in Sanskrit blocks, 141 as-read references the Kannada page confirms, 15 boilerplate remarks); then mark-only readers (`QMARK_READER_BRIEF.md`): q1–150 (134 settled, 16 kept), pp. 350–499 (150/4), 500–579 (151/4), 580–619 (172/2), 620–659 (191/3), 660–707 (208/6). Marks **1,852 → 1,041 → 907 → 757 → 606 → 434 → 243 → 35** (counted by Python).
- **Totals (`STATUS_REPORT.md`):** 14 batches, 618 pages read, 1,041 findings, 944 applied, 97 kept (misprints and doubts settled by rule), 965 edits ok, 0 failed; reader tokens 3,549k (5.7k per page as the report computes it). Findings by kind: Q1 412, Q2 319, S3 135, S1 68, S2 34, S13 33, S14 21, others few.
- **Not read page by page:** pp. 212–299 and 310–349 had only the mark-only treatment, so wrong numbers or names *without* a mark are not looked for there; `open.tsv` lists the known unmarked conflicts (e.g. Kannada p. 531 `೧-೧೨೨-೩` vs English 1-132-6; p. 543 Pā. Sū. 8-3-9 vs 8-3-1; p. 561 8-2-70 vs 8-5-70). Pp. 2–31 as prose, too, were not read in full.
- **Left:** 35 `[?]` (kept on Kannada non-words, an undecidable different reading, front-matter pages the supplied text lacks, 2 inside the closing progress note); `[sic]` 38 and `**GLOSS**` 2 unchanged. Checked now: 34 `[?]`.

### 2.5 Nov 28 — contents, Kannada book, English contents

- **01:37–02:04:** Kannada review PDFs for all volumes (`pubcfg_kan.py`, `kan_titles.tsv`); Vol 10's Kannada PDF 660 pages; English PDF 1,170 pages in the Nov 28 `BUILD_STATUS.md` row (with "original p. N" in the body 714 times, no footer marks yet: this build predates the print rules).
- **09:01–09:43:** contents from the user's scan (130 Kannada blocks, English contents, config); Pīṭhike Kannada for Vol 10; the Kannada book rebuilt with the contents pages.
- **15:23–16:38:** the English contents written into the md as a standard section (Vols 4, 8–11 …); the Preface moved to the very top of the English files of Vols 1–10 and 14 ("no text changed").

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Reading scans (Oct–Nov 2) | `archive/vol10/tools/page.py` (page in strips, zoom with box and dpi), `view.py`, `numsheets.py` (header strips for the offset), `cfg.py`, `qlist.py` (list `[?]` per page), `doubt.py` (zoomed places to the user's list), `apply.py` (exact-once edits), `append_en.py`, `newunit.sh`/`mergeunit.sh` (worker branches) |
| Numeral sheets | `apply_numerals.py`, `apply_numerals_aligned.py`, `numerals_report.py`; Nov 18 `numeral_align_all`, `numeral_drop_q_same.py`, `numeral_apply_different.py` |
| Supplied text | `html_pages.py`, `kn_full.py` (Kannada Text file), `qmark_resolve.py`, `qmark_strip.py`, `QMARK_READER_BRIEF.md` |
| Second pass | `sp_apply.py`, `sp_report.py`, `SECOND_PASS_BRIEF.md` |
| References, glosses | `refs_apply.py`, `gloss_marker.py` |
| Accents | `accent_volume.py` (Nov 4) |
| Print | `build_vol45.py 10 full` (Oct 17, old build), now `publish/volbook.py` via `build_all.py`, `printfix.py` |

## 4. The layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1. Translator | model reading scan images, plus OCR cross-checks (Oct 16) | whole volume | 2,869 `[?]` left |
| 2. User's numeral sheets | sheets 1–7, applied by location | PDF 1–728 | 61 sites in sheets 1–2; ordered alignment for 3–7; 305 log lines |
| 3. Scan re-reading | Phase 2 trials and workers u01–u23, u70–u72 (Nov 2) | PDF 7–313 and 708–727 as recorded, many words and references | many `[?]` settled; each zoomed place in `doubts_v10_*.json` |
| 4. Names and numerals | `refs_apply.py`, numeral alignment (Nov 18) | whole volume | 1,299 name changes; 16 numerals touched; 359 rows left for the user |
| 5. Second pass on the supplied text | Sonnet readers (Nov 27) | `[?]` and, on pp. 32–211 and 300–309, full page reading | 944 findings applied; `[?]` 1,852 → 35 |

Not done for Vol 10: full page-by-page reading of pp. 212–299 and 310–707; the remark clean-up (`cleanup_remarks.py 10 all`); the independent QA reader; the Sanskrit-layers replacement from Wikisource. The user's reading of the 359-row list is not recorded.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 17 | first .docx/.pdf | 676 |
| Nov 28 01:59 | `vol10_full.pdf` (BUILD_STATUS) | 1,170 (checked now: review PDF has 1,170 pages) |
| Nov 28 | `vol10_full_Kan.pdf` | 660 in BUILD_STATUS; 674 pages in the file checked now (rebuilt with contents) |

PUBLICATION_TODO (row 10) lists the volume with no ticks in the finishing checklist. No final copy exists; no front-matter or cover step is recorded for Vol 10 beyond the contents and Preface.

## 6. Where Vol 10 stands, and what is open (Nov 29 2026)

- 34 `[?]`, 38 `[sic]`, 2 `GLOSS` (checked now); the 35 kept `[?]` are on purpose.
- `STATUS.md` still says "Fully translated" and its "Open items" line mentions the numeral pass; `vol10_state.md` and `README.md` are out of date (they describe Nov 2 before the work).
- BUILD_STATUS's Nov 28 row counts `[?]` 3,039 and 714 "original p." notes: that build is older than the current text; a rebuild through the print rules is needed.
- Open: remark clean-up, print rules, review PDF to the user, QA reader, Wikisource replacement of the Sanskrit layers, the unmarked-number conflicts in `open.tsv`.

## 7. Lessons specific to Vol 10

1. Look at where the `[?]` stand before choosing a method: page-by-page readers resolved 58 of 1,852; script plus mark-only readers resolved the rest in 6 batches.
2. Count marks with Python, not `grep -c` (31 lines vs 34 marks now).
3. The Vol 10 mark tools lived on another branch and had to be copied to main file by file.
4. The Nov 2 state files were never updated after Phase 2 ran; `STATUS.md` must be the single record.

## 8. Sources used

`vol10/STATUS.md`, `README.md`, `TODO.md`, `vol10_state.md`, `vol10_runbook.md`, `PHASE2_WORKER.md`, `parts/*`, `numerals/README.md` and logs, `review/repair_log.md`, `review/second_pass/STATUS_REPORT.md`, `archive/vol10/tools/`, `docs/LESSONS.md` (Vol 10 sections), `docs/REQUIREMENTS.md` M, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`, the git log of the volume.

*Caveats.* Nothing is recorded about the Oct 16 session count, agents or cost. The extent of the Nov 2 Phase 2 workers beyond PDF 313 and the tail is not stated in the records. Reader token counts are from `STATUS_REPORT.md`. The 1,299 name-change figure is the sum of the Nov 18 commit message counts (26 + 1,247 + 26).

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol10/`, `vol10/review/`, `archive/vol10/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol10/review/accent_report.tsv` | 2026-11-04 | Vols 8-11: add Vedic accent marks to the Samhita blocks from the accented Mandala 1 reference (accent_volume.py); spelling unchanged |
| `vol10/review/doubts_v10_u01.json` | 2026-11-02 | Vol 10 pass2 u01: PDF 7-9 (p.9: niṣṭhamāno yamute -> niṣṇ[?]hamāṇo yamate; taddeveti [?] -> tadvadeveti; p.7 list kept [?]) |
| `vol10/review/doubts_v10_u02.json` | 2026-11-02 | Vol 10 pass2 u02: PDF 28-30 (p.28 ref 2-3[?]-[?] -> 7-46-1; p.29 3 [?] removed; p.30 ref 2-2-4 -> 3-3-4) |
| `vol10/review/doubts_v10_u03.json` | 2026-11-02 | partial (stopped) |
| `vol10/review/doubts_v10_u04.json` | 2026-11-02 | Vol 10 pass2 u04: PDF 56 staumi [?] -> stuve, PDF 57 arundhānā [?] -> varundhānā |
| `vol10/review/doubts_v10_u05.json` | 2026-11-02 | Vol 10 pass2 u05: PDF 69-82 (Ni./Ṛ refs from sheets; ājyamadhuprabhṛtīni->ājyamadhvādīni; tatheṣvaraśca->tatheṣ[?]raśmiśca) |
| `vol10/review/doubts_v10_u06.json` | 2026-11-02 | Vol 10 pass2 u06: PDF 83-86 |
| `vol10/review/doubts_v10_u07.json` | 2026-11-02 | Vol 10 pass2 u07: PDF 94-107 (refs 2-11-21, Ni 1-7, 9-75-5, 8-18, 7-78-1; nirvartyāṃdhakāraṃ) |
| `vol10/review/doubts_v10_u08.json` | 2026-11-02 | Vol 10 pass2 u08: PDF 108-111 (ref 8-18; vāryāṇi; ma-hook readings; note on p.87 removed) |
| `vol10/review/doubts_v10_u09.json` | 2026-11-02 | Vol 10 pass2 u09: PDF 119-132 (10-65-13; kvip ca 3-2-76; parābhiśca; Uṇ/Pā refs) |
| `vol10/review/doubts_v10_u10.json` | 2026-11-02 | Vol 10 pass2 u10: PDF 133-134 (133 [?] after sutra names removed; 134 sa[?]īṣaddhasantī, vakṣasopalakṣitānavayavān, gopyāni, smitopama) |
| `vol10/review/doubts_v10_u11.json` | 2026-11-02 | Vol 10 pass2 u11: PDF 147-151 (move 7-4-7 verse to p.127; kartṛprayogaḥ danda; araṇīyaṃ) |
| `vol10/review/doubts_v10_u12.json` | 2026-11-02 | Vol 10 pass2 u12: PDF 156-169 (refs 7-1-39-2, 7-3-96, 5-52-4, Uṇ 4-452, 10-86-1, 8-2-12; kāyai[?] -> kāye; syā removed p164) |
| `vol10/review/doubts_v10_u13.json` | 2026-11-02 | Vol 10 pass2 u13: PDF 170-180 part (1-61-16 [?] removed; 8-9-17; satyajāmiṃ; p.180 bhāṣya: pitr?neti, atraucityena...cādhiṣṭhitaṃ, yoṣiddhanānāṃ svakī |
| `vol10/review/doubts_v10_u14.json` | 2026-11-02 | Vol 10 pass2 u14: PDF 184-186 (tad dhā->tad[?]ā; sūryasyāṅkte->sūryasyāñjyaṅkte; hetavo [?]->hetava) |
| `vol10/review/doubts_v10_u15.json` | 2026-11-02 | Vol 10 pass2 u15: PDF 198-203 (198 three [?] removed; 202 padvadbhirvayo pata [?] -> padvadīyata; 203 yatsnasantaṃ -> yat[?]ṃ santaṃ) |
| `vol10/review/doubts_v10_u16.json` | 2026-11-02 | Vol 10 pass2 u16: PDF 214,216 (praipadyata->pratyapadyata; putre->putra/atithe; tenāhveti->tatenāccheti) |
| `vol10/review/doubts_v10_u17.json` | 2026-11-02 | Vol 10 pass2 u17: PDF 229-231 (nākamiti [?] -> nākamati [sic]; Bṛ.De. 3-86 -> 2-66) |
| `vol10/review/doubts_v10_u18.json` | 2026-11-02 | Vol 10 pass2 u18: PDF 240 (bhāṣya intro re-read) |
| `vol10/review/doubts_v10_u19.json` | 2026-11-02 | Vol 10 pass2 u19: PDF 255-256 (pajrā ghāsādyannavantaḥ; tābhistadvantaḥ; verse line 1; Ni 1-10 [?] -> 2-10) |
| `vol10/review/doubts_v10_u20.json` | 2026-11-02 | Vol 10 pass2 u20: PDF 268 |
| `vol10/review/doubts_v10_u21.json` | 2026-11-02 | Vol 10 pass2 u21: PDF 278-285 (refs 3-5-3-2, 7-39-3, 2-24, 7-20; devānpratyaktayā; Vā. Saṃ. verse re-read; stray [?] removed) |
| `vol10/review/doubts_v10_u22.json` | 2026-11-02 | Vol 10 pass2 u22: PDF 286-298 (Ni 2-28, 2-24, 3-9, 2-15; Uṇ 4-660; Ṛ 1-148-2, 8-68-4, 1-170-1, 1-27-10, 1-54-5; ākṣīyam -> ātmīyam) |
| `vol10/review/doubts_v10_u23.json` | 2026-11-02 | Vol 10 pass2 u23: PDF 300-304 (numerals from sheet 4; p.300 bhāṣya re-read) |
| `vol10/review/doubts_v10_u70.json` | 2026-11-02 | Vol 10 pass2 u70: PDF 708-711 |
| `vol10/review/doubts_v10_u72.json` | 2026-11-02 | Vol 10 pass2 u72: PDF 718-720 refs from sheet 7 (Bṛ.Up 5-13-1, Tai.Saṃ 7-1-2-1, 7-1-3-1,2,3, Kaṭha 2-11, Chānd 1-3-10); third->eighth part |
| `vol10/review/kn_full_notes.md` | 2026-11-27 | Vol 10: supplied text part 1 (pp. 2-379) in vol10/html, Kannada Text file made by kn_full.py |
| `vol10/review/numerals_aligned_v10.tsv` | 2026-11-02 | Vol 10: apply the user's numeral sheets 1-5 by location (ordered alignment per page) |
| `vol10/review/preface_kn.md` | 2026-11-28 | Pīṭhike: English+Kannada for Vols 3-6 (new tools/rv/en_front.py), Kannada for Vol 10, Vol 1 heading; PUBLICATION_TODO |
| `vol10/review/qmark_strip_removed.tsv` | 2026-11-27 | Vol 10: qmark_strip --write (753 [?] cleared: 597 Sanskrit-block, 141 as-read references settled from the Kannada page, 15 boilerplate remarks) |
| `vol10/review/recheck/` | 2026-11-27 | Vol 10 second pass: empty record files |
