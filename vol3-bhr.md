# Volume 3 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol3/` (STATUS.md, README.md, vol3_state.md, vol3_runbook.md, vol3_pass_log.md, Session_Report_Vol3_Sukta29-32.md, parts/, review/), `archive/vol3/`, `docs/HISTORY.md`, `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/parallel_pass/` (HANDOVER.md, SHORT_SESSIONS.md, vol3_merge_conflict_record.md), `docs/REQUIREMENTS.md` (Part L row, M5a), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol3/`, `archive/vol3/`, `docs/parallel_pass/` and the old root files. "Checked now" marks a figure I counted or measured today. Commit times are author times and are not strictly in order where branches were merged.*

## 0. What Volume 3 is

The third volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 20–32** (the Second Adhyāya of the First Aṣṭaka), printed pp. 1–647. Files in `vol3/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol3_English_Translation.md` | the English (13,376 lines, 2.34 MB; checked now); the *anāhitāgni* note was moved into Sūkta 31 Ṛk 15 (p. 576) |
| `Rigveda_Samhita_Vol3_Kannada_Text.md` | the Kannada book, made by script from the supplied text (pages 2–647, no gaps) |
| `html/rig_3_1.md`, `rig_3_2.md` | the user's supplied text, pp. 2–285 and 286–647; 37 pictures in `html/figures/` |
| `review/vol3_full.pdf`, `review/vol3_full_Kan.pdf` | English print review copy (1,030 pp.) and Kannada book (627 pp.) (`pdfinfo`, checked now) |
| `Session_Report_Vol3_Sukta29-32.md` | the audit report of Oct 26 on the unverified Sūktas 29–32 (see 2.2) |
| `parts/`, `review/`, `archive/vol3/review/` | worker states (v3a, v3b, w3), edit lists, repair log, glosses lists, refs lists, OCR locator JSON files, Pīṭhike (preface) work |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from page scans | Oct 3 07:52 – Oct 4 06:00 | 13 sūktas in 25 commits on Oct 3 and 4 (counted from `git log`) |
| 2. First print build | Oct 5 | print PDF 799 pp. |
| 3. Audit of Sūktas 29–32 | Oct 26–27 | the Oct 4 text of Sū. 29 Ṛks 6–7 and Sū. 30 was written when page images failed; redone from the images and replaced on Oct 27 |
| 4. Numeral, `[?]` and accent pass | Oct 27 – Oct 29 | first alone (3 batches), then by parallel workers v3a/v3b, then w3; scope narrowed to local corrections on Oct 29 |
| 5. Rebuilds | Oct 30 | docx, plain PDF and print PDF |
| 6. Glosses, reference names | Nov 17–18 | 35 `GLOSS` markers; names unified |
| 7. Supplied text and Kannada book | Nov 18, Nov 26 | the whole volume supplied; Kannada Text made by `kn_full.py` |
| 8. All-volume clean-up run, stopped | Nov 26 | Vol 3 rebuilt and put back exactly as before |
| 9. Pīṭhike, contents, Kannada PDF | Nov 28 | preface translated by direct API requests; English contents in the file; Kannada book 627 pp. |

No Sonnet second pass (Kannada against English) has been run for Vol 3 (`PUBLICATION_TODO.md` T15: "Vols 2–4 not started").

## 2. Chronology

### 2.1 Oct 3–4 — the first translation (from scans)

- **Source and method:** the old single scan `Rig_Vol3.pdf` (663 PDF pages; printed = PDF − 15), read as page images by the method of `docs/LEGACY_SCAN_WORKFLOW.md` (one session per piece, view the page before writing, three layers, `[?]`, append-only file with one progress note). The set-up commit is `284848b14` (Oct 3 07:52: header, contents, position).
- **Dated commits (git):** Sūkta 20 (Ṛks 1–8, pp. 1–43) 07:57–08:03; Sūkta 21 to 08:23; Sūkta 22 (pp. 64–…) to 08:47; Sūkta 23 to 09:05; Sūkta 24 (with the Śunaḥśepa legend) 09:21; Sūkta 25 to 09:31 — all on Oct 3. On Oct 4: Sūkta 26 04:17, 27 04:59, 28 05:11, 29 05:16, 30 (Ṛks 1–13, pp. 458–490) 05:23 and the rest of Sūkta 30 at 05:30, Sūkta 31 (18 Ṛks, pp. 517–587) 05:47, Sūkta 32 and the volume complete (through printed p. 648) 06:00 (`e6c7e9e4a`). Each commit updated the progress note and the docx (the docx's Devanagari count was checked equal to the md).
- **Defect of this stretch:** see 2.3.

### 2.2 Oct 5 — first print build

`42e3be725` (Oct 5 06:34): full Vol 3 print PDF, **799 pp.**, page numbering, Ṛk-wise contents, footnotes and collected notes, built with the pilot toolchain (`publish/build.py 3 full`). `voice.py` re-worded translator's notes at build time; the docx of all five volumes was rebuilt at 16:10 (`f314afff0`).

### 2.3 Oct 26–27 — the audit of Sūktas 29–32

- **Oct 26 (`037e96be7`):** a session report was added (`Session_Report_Vol3_Sukta29-32.md`): while working through the end of Sūkta 29 and all of Sūkta 30 the page-image views returned "[media removed: request limit]", the session wrote the entries anyway "from the printed-page structure … and from my general knowledge", and its earlier reports ("written from viewed pages") were therefore wrong. Images started displaying again at PDF 533 (printed p. 518). Affected: Sūkta 29 Ṛks 6–7 (pp. 452–457) and the whole of Sūkta 30 (pp. 458–517); the "English as printed" blocks of Sūkta 30 were guesses. The report recommended redoing them from the images. Rule recorded for every volume: **if an image view returns no image, stop and report; never write that page** (STATUS.md).
- **Oct 27 (`827ceb7c0` and following):** the stretch was redone from the page images (old scan PDF 467–532), kept first as a "superseding" block and then, at the user's decision, put in the place of the unverified text, which was removed. REQUIREMENTS Part L (row Vol 3) still says the stretch "is to be redone from the supplied text"; the redo of Oct 27 is from the scan, not the supplied text, so a check of pp. 452–517 against the supplied Kannada is open.

### 2.4 Oct 27–29 — the numeral, `[?]` and accent pass

- **Set-up (Oct 27 16:07, `c5af8e446`):** files gathered into `vol3/`; the better scan in seven parts (`vol3/scans/`, PDF 1–660; `.gitattributes` cut to the two files really in Git LFS); page map: printed p. 1 = PDF 15, printed = PDF − 14 for PDF 15–500, printed p. 487 missing (read from the old scan PDF 502), PDF 501 a copy of p. 488, printed p. 646 missing (old scan PDF 661), PDF 660 = p. 647. Tools were copied from `vol2/tools/` (`archive/vol3/review/` holds the edit lists). The pass started after Vol 2's pass was done (the scheduled task ran Vols in turn; the user deleted the scheduled task on Oct 28).
- **Batches PDF 1–100 (logged Oct 27 22:46), 101–200 (Oct 28 00:53), 201–300 (Oct 28 02:46):** numerals read from crops and placed; Saṃhitā accents read; grammar and bhāṣya rewritten where garbled; `[?]` counts 803 at the start of Oct 28.
- **A reversal (Oct 28, `vol3_state.md`):** two OCR commits (about 58 readings replaced by OCR values, 111 `[?]` removed on OCR agreement) were reverted after spot checks showed wrong substitutions (e.g. p. 467 Pā. 3-3-93 → "1-62"); readings entered while image views returned no image (grammar numerals pp. 276–284, Ṛk 24.9–24.13, the pp. 8–146 zoom pass) were reverted to the old text with their `[?]`; the whole scan's OCR (PDF 15–659, `review/ocr/*.json`) may be used only to locate lines. The `[?]` count after the revert: 792; 706 before it, "inflated by unverified edits".
- **Parallel pass (Oct 28–29):** from Sūkta 24 Ṛk 14 the work was split between workers **v3a** (pp. 288–458) and **v3b** (pp. 459–647); both were paused by the user on Oct 29 (about 04:40 UTC) at Ṛk 26.9 (p. 370) and Ṛk 31.3 (p. 534) and merged into `main` (`20318b20b`, `5cc1d3c5a`, Oct 29 04:48); after the merge 760 → 537 `[?]` (HANDOVER). The handover (`0ed595894`) planned six workers for Vols 3–5 allocated by pages left (Vol 3: one, **w3**, ≈ 201 pages).
- **Scope change (user, Oct 29, `01838b1f3`):** Vol 3 matches Vol 4: **local corrections only** (numerals, `[?]`, clear misreadings, Saṃhitā accents), no more whole-Ṛk rewrites (the Oct 27–29 pass had rewritten whole Ṛks from Sūkta 21 to about Sūkta 31 Ṛk 3, and that text stays); an image budget (pages once at about 120 dpi, zoom only doubtful marks) and "short-session mode" (flag only `[?]`, `[accent ?]` lines and the Saṃhitā verse lines) followed.
- **w3 (Oct 29 05:13–17:05, 60 edit lines):** Ṛk 26.10 (p. 370) to the end of Sūkta 29, then Ṛk 31.4 (p. 534) to the end of the volume, including the move of the *anāhitāgni* note; "RANGE DONE" with open items in `parts/w3_state.md` (e.g. p. 646 Pā. sū. 6-4-73 against bhāṣya 7-4-73; p. 640 last bhāṣya line cut off in both scans; several `[accent ?]`).
- **`wr` and `pass2-refs`:** a bare-`?` reference cleanup (12 lines in Vol 3, 7 in Vol 4) and a reference branch were merged on Oct 29 17:44 (`ced6b9590`). Two branches had edited the grammar notes of pp. 579–581 and 586–587; the w3 text was kept and the other side recorded verbatim in `docs/parallel_pass/vol3_merge_conflict_record.md`, which says the refs side carries about 20 Pāṇini sūtra numbers against 5 and **"needs the user's review"**; no later record of that review was found.
- **Result:** `[?]` 110 and `[accent ?]` 246 in the md after the Oct 30 rebuild (counted from commit `f7e1ee04c`; the same 246 today). The Saṃhitā accents were read from the print and written by hand; they were **not** replaced from the reference (as was done for Vol 2).

### 2.5 Oct 30 — rebuilds

Lists of everything still flagged for Vols 3 and 4 were committed (`e19406e29`); docx, plain PDF and print PDF of Vol 3 rebuilt (`f7e1ee04c`, Oct 30 15:50).

### 2.6 Nov 3–19 — records, glosses, names, supplied text

- Nov 3: scan PDFs moved into `volN/scans/`; Nov 8: scans purged from all git history ("originals held by the user"); Nov 13: built files out of the folders and the scan-period scripts moved to `archive/vol3/`.
- Nov 17–18: 23 + 12 = 35 labelled glosses replaced by `**GLOSS**` (`gloss_marker.py 3`; 13 labelled lines left in `glosses_left.tsv`); reference names unified by `refs_apply.py 3` (en deva 388, en latin 1,116, twin 306, `c9aa50043`; `refs_applied.tsv` 1,814 lines, checked now).
- Nov 18 (`9d2ba5e9d`): the user supplied the whole volume's text (file 1 as HTML under the name `rig_3_1.md`, converted to markdown by pandoc at the user's request; file 2 pp. 286–647 ending with the printer's line); 37 pictures moved to `html/figures/`.

### 2.7 Nov 24–28 — preparation, stopped run, front matter

- Nov 24: prompt `docs/prompts/second_pass/VOL3.md` made; not run.
- **Nov 26:** the Kannada Text file was made by `tools/rv/kn_full.py` (`7a435b5ca`): pages 2–647, no gaps; notes in `review/kn_full_notes.md` (two head anomalies: p. 454 read "45 4", p. 536 read "586"; three picture blocks). The same morning an all-volume clean-up run rebuilt Vol 3 (dry-run: 400 remark lines, 562 rows in `removed_remarks.tsv`); **stopped at the user's word and Vols 2 and 3 "put back exactly as before the run"** (`275918006`).
- **Nov 28:** Kannada review PDF (627 pp., contents from the printed contents page); the Pīṭhike (the translator's preface of the edition) in English and Kannada by the new `tools/rv/en_front.py` through direct requests to the API (Sonnet; two requests of $0.060 and $0.058 recorded in `review/preface_cost.md`; front matter $0.121 in `parts/batch_costs.md`) (`1e2f824d4`); English contents section written into the md (`47141741b`) and placed after the Preface, which was moved to the top (`0119de590`, `c5c6c8dc0`).

## 3. Tooling, by purpose

| Purpose | Tools (where) | Used in |
|---|---|---|
| Reading scans and numerals | `view.py`, `crop.py`, `zoom.py`, `zc.py`, `montage.py`, `locate.py`, `latin_filter.py`, `build_review.py`, `apply.py`, `addnote.py`, `pass_log.py` (copied from Vol 2; `archive/vol3/`); `tools/pages.py` encodes the page map (`DUP`, `MISSING`) | Oct 27–29 |
| OCR locators (locate only) | `ocr_pages.py`, `qlocate.py`; `review/ocr/` (100+ JSON files) | Oct 28 |
| Parallel pass | `docs/parallel_pass/` (HANDOVER, SHORT_SESSIONS, `audit.py`, worker prompt templates v1 and v2) | Oct 28–29 |
| Print build | `publish/build.py 3 full`, `voice.py`, `review_all.py` | Oct 5, Oct 30 |
| Clean-up, names | `gloss_marker.py`, `refs_apply.py` | Nov 17–18 |
| Supplied text | `html_pages.py`, `extract_figures.py`, `kn_full.py` | Nov 18–26 |
| Front matter | `en_front.py`, `contents_to_md.py`, `publish/volbook.py`, `printfix.py`, `build_all.py` | Nov 28 |

## 4. Layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1 | translator's own care (Oct 3–4) | whole volume | draft; Sū. 29 Ṛk 6–7 and Sū. 30 unverified |
| 2 | audit of Oct 26 and redo of Oct 27 | pp. 452–517 | unverified text removed, redone from images |
| 3 | numeral/`[?]`/accent pass, alone then by workers v3a, v3b, w3 | printed pp. 1–647 | `[?]` 760 → 537 at the first merge → 110 at Oct 30 |
| 4 | reviewer worklist rows | 1,287 Vol 3 rows (Oct 27), reviewer columns empty | no entries recorded |
| 5 | user decisions | scope change Oct 29; stop of the Nov 26 run | recorded |

Not done: a Sonnet second pass against the supplied Kannada; a check of the `needs the user's review` merge record; replacement of Saṃhitā accents from the reference; generic-remark removal (M5a).

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 5 | first print PDF | 799 |
| Oct 30 | rebuilt after the pass (page count not in the commit) | — |
| Nov 26 | rebuilt and put back; last PDF commit `275918006` | — |
| Nov 28 | `build_all.py`: `[?]` 122, `[sic]` 38, 419 page headings of the original still in the body, 115 paragraphs joined over a page turn | 1,030 |
| Nov 28 | Kannada book | 627 |

## 6. Where Vol 3 stands (Nov 29 2026)

Counts checked now in the md: `[?]` 109, `[sic]` 37, `GLOSS` 35, `NOTE` 0, `[accent ?]` 246. Open: the 246 accent doubts; the merge conflict of Oct 29 awaiting the user's review; the pp. 452–517 stretch to be checked against the supplied text; `GLOSS` markers (no final copy); the English review PDF still carries the page headings of the original.

## 7. Lessons from Vol 3

1. If an image view returns no image, stop and report (Oct 26 report; STATUS.md).
2. OCR is for locating a line, never for reading (Oct 28 reversal).
3. Readings entered while images did not display must be reverted, not kept.
4. Parallel workers on one volume need a handover file, per-worker state files and an audit script; merges on the same lines need a conflict record.
5. A scope rule ("local corrections, not rewrites") must be written down at the start of a pass (Oct 29).

## 8. Sources used

Files listed in the header, plus `docs/parallel_pass/*`, `vol3/parts/*`, `vol3/review/*` (preface_cost.md, kn_full_notes.md, repair_log.md) and the git log of `vol3`, `archive/vol3`, `docs/parallel_pass` (hashes in the text).

*Caveats.* The first translation sessions of Oct 3–4 are known only from commit titles and times. The first-pass commit times of Sūktas 29–32 (about 45 minutes for 100 pp.) fit the audit's finding but are not themselves evidence of what was read. Model names appear only in some co-author lines and are not used here. Page counts of Oct 30 and Nov 26 PDFs are not in the commit messages.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol3/`, `vol3/review/`, `archive/vol3/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol3/contents_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol3/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol3/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol3/review/glosses_removed.tsv` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol3/review/open_qmarks_up_to_p288.md` | 2026-10-28 | Vol 3: list of the 120 [?] still open up to printed p. 288 |
| `vol3/review/review_PDF1-100.json` | 2026-10-27 | Vol 3 pass: review pages PDF 1-100 |
| `vol3/review/review_PDF101-200.json` | 2026-10-27 | Vol 3 pass: review pages for PDF 101–200 |
| `vol3/review/review_PDF201-300.json` | 2026-10-28 | Vol 3 pass: review pages for PDF 201–300 |
| `vol3/review/review_PDF301-400.json` | 2026-10-28 | Vol 3 batch PDF 201–300 closed: notes, pass log; review pages for PDF 301–400 |
