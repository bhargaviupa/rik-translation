# Volume 2 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol2/` (STATUS.md, README.md, vol2_state.md, vol2_runbook.md, vol2_pass_log.md, CLEANUP_PROMPT.md, review/repair_log.md, review/second_pass/), `archive/vol2/`, `docs/HISTORY.md`, `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/REQUIREMENTS.md` (Part L row, M5a), `docs/prompts/second_pass/VOL2.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the full git history of `vol2/`, `archive/vol2/`, the old root files `Rigveda_Samhita_Vol2_*` and `publish/*vol2*`. Dates and counts are those of the records; "checked now" marks a figure I counted or measured today. Commit times are the commits' author times, which are not strictly in order where branches were merged.*

## 0. What Volume 2 is

The second volume of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā (Sāyaṇa's bhāṣya with H. P. Venkata Rao's Kannada commentary): **Maṇḍala 1, Sūktas 3–19** (the First Adhyāya of the First Aṣṭaka), printed pp. 1–808, 176 Ṛks (accent report of Nov 17). Files in `vol2/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol2_English_Translation.md` | the English, main file (17,654 lines, 3.06 MB; checked now); ends with one `Progress note: Done through printed p. 808` |
| `Rigveda_Samhita_Vol2_Kannada_Text.md` | the Kannada book made by script from the supplied machine-read text (27,929 lines; checked now) |
| `html/rig_2_1.md`, `html/rig_2_2.md` | the user's supplied text: pp. 2–385 and pp. 386–808; four pictures in `html/figures/` |
| `review/vol2_full.pdf`, `review/vol2_full_Kan.pdf` | English print review copy (1,415 pp.) and Kannada book (839 pp.) (checked now with `pdfinfo`) |
| `review/` | repair log, removed remarks, open readings, refs lists, accent report, second-pass `qmarks.tsv` |
| `vol2_state.md`, `vol2_runbook.md`, `vol2_pass_log.md`, `CLEANUP_PROMPT.md` | records of the Oct 27 numeral pass and the Nov 17 clean-up |
| `archive/vol2/` | the scan-period scripts (27) and the pass's edit/notes lists (16 files), moved out on Nov 13 |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from page scans | before Oct 2 – Oct 3 | Sūktas 3–19 translated by session from the scan; pp. 1–257 were done before the first commit |
| 2. First print build | Oct 5 | print PDF, 1,221 pp. |
| 3. Cross-check against a second scan | Oct 6 | pp. 31–74 compared; about 60 `[?]` cleared in the first batch; PDF 1,217 pp. |
| 4. Numeral, `[?]` and accent pass | Oct 27 | all 822 PDF pages of the better scan, 8 batches, one unattended run of about 18 hours |
| 5. Rebuilds | Oct 28–30 | docx and PDFs rebuilt (432 `[?]` counted on Oct 28) |
| 6. Clean-up of our remarks and accent check | Nov 17 | remarks removed by kind; 176 Ṛks replaced by the reference verses |
| 7. Glosses, reference names | Nov 17–18 | 160 glosses to the `GLOSS` marker; names unified by the one list |
| 8. Supplied text | Nov 18–19 | whole volume pp. 2–808 supplied; Kannada book made Nov 25 |
| 9. `[?]` evidence list | Nov 25 | 413 remaining `[?]` listed with the supplied pages' evidence; nothing changed |
| 10. All-volume clean-up run, stopped | Nov 26 | Vol 2 rebuilt and then put back exactly as before the run |
| 11. Front matter, Kannada PDF, contents | Nov 28 | Kannada PDF, Pīṭhike (Kannada), English contents in the file |

**Second pass of Vol 2: begun, not finished.** Its first steps were done on Nov 25 by the shared tools and are in `vol2/review/second_pass/`: the Kannada book from the supplied files (S1) and the file `qmarks.tsv` (413 remaining `[?]` marks, each with the evidence of the supplied pages; read-only, nothing in the text changed). The reader pass (Sonnet readers, Kannada against English, S2) has **not** been run: the prompt exists (`docs/prompts/second_pass/VOL2.md`), and `PUBLICATION_TODO.md` T15 still says "Vols 2–4 not started" (it does not mention the Nov 25 steps).

## 2. Chronology

### 2.1 Before Oct 2 – Oct 3 — the first translation (from scans)

- **Source and method:** the single old scan `Rig_Vol2.pdf` (printed page = PDF − 15) viewed page by page; the scan-period method of `docs/LEGACY_SCAN_WORKFLOW.md` (one session per sūkta, view each page image before writing, three layers for Sanskrit, `[?]` for doubtful readings, append-only file with one trailing progress note). The conventions that grew during Vol 2 (pp. 31–257) are in `docs/HISTORY.md` ("Conventions added during Volume 2"): the bhāṣya, Saṃhitā and Pada are printed in Kannada script and are converted letter by letter; Kannada numerals are the least reliable part.
- **Git record:** the first commit (Oct 2 16:43, `7d5f53ae5`) adds `Rigveda_Samhita_Vol2_English_Translation.md` of 616 lines together with Vol 1 and the conventions file. A merge the same day ("Merge Sukta 7 … onto contiguous Vol. 2 translation (pp. 1-257)", `a04b9e42e`) shows that Sūktas 3–6 and part of 7 were written before the repository's history begins. Dated commits: Sūkta 7 (pp. 257–301), 8 (302–341), 9 (342–380) on Oct 2; Sūktas 10–19 on **Oct 3 between 03:00 and 05:27** (pp. 380–808, 14 commits; Sūkta 19 closes "Volume 2 complete", `5851b5d71`). Each commit updated the progress note, the position in the old CLAUDE.md and the docx.
- **Known weaknesses of this draft (from the state files):** 3,268 `[?]` in the file by Oct 6 (counted now from commit `9e0f7ada7`); varga numerals unreconciled with the colophons; old mid-file progress notes and a stray Cyrillic string; the grammar sections summarised.

### 2.2 Oct 5–6 — first print build and cross-check

- **Oct 5 (07:00):** the print toolchain of the "publication pilot" built Vol 2: **1,221 pp.** (`a47cb6e22`), from a cleaned copy of the draft (`publish/vol2_clean.py` → `publish/work/vol2_clean.md`, audit `vol2_audit.md`; Ṛk starts detected from headings and checked against the expected Ṛk count of each sūkta). `voice.py` re-worded translator's notes into an impersonal voice at build time. At 08:36 the PDFs of all five volumes were committed; at 16:10 the docx of all five was rebuilt.
- **Oct 6 (06:11–08:09, 9 commits):** a cross-check of printed pp. 31–74 against a second scan, called "scan B" in the commit messages (the records do not say which file; the better scans of Vol 2 were uploaded later). Corrections such as *abhiṣṭutaḥ*, *dhiyo 'smadīyayā*, Uṇ. 4-199; about 60 `[?]` cleared in pp. 31–44; the 24-row anuvāka table of p. 2 completed (rows 1–10 from the author's text, 11–20 from scan B, 21–24 reconstructed and flagged). Bold in the print build lightened; PDF **1,217 pp.** (`9e0f7ada7`). The cross-check stopped there; later records say it was "unfinished (pp. 1–30 and 75 on)".
- **Oct 17:** repo clean-up removed Vol 2 helper scripts and intermediate files (`60cfca673`). The all-volume reviewer worklist `publish/review/All_volumes_review_worklist.xlsx` held 3,263 rows for Vol 2.

### 2.3 Oct 27 — the numeral, `[?]` and accent pass (one run)

- **Authority and set-up:** the user opened Vol 2 for numeral corrections, `[?]` resolution, other errors found against the better scan, and the printed Saṃhitā accents; nothing else changes (`vol2_runbook.md`). The better scan (five parts, PDF 1–822, Git LFS) was in `vol2/scans/`; the older scan was used for printed pp. 224–225, which the better scan lacks (PDF 290–291 duplicate pp. 276–277). Page map: printed = PDF − 14 (PDF − 12 for PDF 238–289). Tools were the Vol 1 scan-period tools adapted (`archive/vol2/tools/`, 27 scripts): `locate.py`, `latin_filter.py`, `build_review.py` (review pages with every numeral crop), `crop.py`, `zoom.py`/`zc.py`, `montage.py`, `samcrop.py`, `accent.py`, `sam.py` (replace a Ṛk's Saṃhitā block), `secrep.py`, `apply.py`, `addnote.py`, `pass_log.py`.
- **Difference from Vol 1:** the runbook says the model reads every crop itself ("this replaces the user's review"); no review pages were sent to the user for Vol 2. Digit key and rules as in Vol 1 (hyphen form `2-1-14`, `[as printed]` where the print differs, never fill from memory).
- **Run:** 210 commits on Oct 27 (first `3483f1001`, last `8cff15d73` at 21:57), one batch of 100 PDF pages each, logged in `vol2_pass_log.md`: PDF 1–100 (04:00), 101–200 (05:02), 201–300 (07:49), 301–400 (10:53), 401–500 (13:15), 501–600 (16:23), 601–700 (20:29), 701–822 (21:53). Each batch: numerals placed, references corrected (many Special-Topics lists were wrong, not only doubtful), quotations re-read, bhāṣya re-transcribed in full where garbled or summarised, grammar paragraphs rewritten from the print where they misstated it, Saṃhitā accents read mark by mark (Ṛks 3.1 … 19.x). Batch 101–200 alone read 1,593 numeral boxes. A "seventh varga" line that the print does not have was removed (p. 103); Sūkta 6's colophon varga was read as a handwritten "12" over a struck-through "eighth".
- **Result (vol2_state.md):** all 822 PDF pages passed; print PDF rebuilt (1,415 pp., no dotted circles); reviewer worklist regenerated (Vol 2 rows 431, from 3,263). Open items left as printed are listed in the state file (e.g. Uṇādi "2-225" on p. 133, "6-5-1" on p. 91, the pratyavarohiṇī table summing to 32).
- **Oct 28 and 30:** docx rebuilt (432 `[?]` in the commit message); docx, plain PDF and print PDF rebuilt on Oct 30 (`17cc823a8`).

### 2.4 Nov 8–19 — records, clean-up and supplied text

- **Nov 8–13:** CLAUDE.md slimmed and Vol 2's state moved to `vol2/STATUS.md`; at the user's request built Word/HTML/PDF files were removed from the volume folders (Nov 13) and the scan-period scripts moved to `archive/vol2/` (`ffda8e127`).
- **Nov 17 — clean-up pass** (user, Nov 17: "I did the translation and second reading from scans and it is in a good condition … so let's not go for retranslation yet"; prompt `vol2/CLEANUP_PROMPT.md`, run in its own session on a branch, merged `24c11506e`). By kind and every kind logged in `review/repair_log.md` and `review/removed_remarks.tsv`: old progress notes and the closing block (6 + 6 lines); 156 whole-line process notes; process sentences in 68 mixed notes; 121 "mine and tentative" remarks (the glosses stay); 146 `[as printed]` tags (and later 81 more `[as printed…]` brackets without Sanskrit); 42 `[accent ?]` tags on verified verses; 73 first-person notes. The user's decisions: `[?]` (429 left) and `[sic]` (143) are kept for review (lists `open_readings.tsv`, `refs_marked.tsv`). The remark tool (`tools/rv/cleanup_remarks.py`) had a bug that hid notes whose header ended in a numbered sūkta; fixed (LESSONS, Nov 17).
- **Nov 17 — accents:** `publish/tools/accents/accent_compare.py` compared the 176 Ṛks of Sūktas 3–19 with the accented reference text (`refs/mandala/`): before, 83 equal, 50 accent differences, 43 letter differences; at the user's word `accent_replace.py` replaced 93 Ṛks (`review/verse_corrections.tsv`), after which all 176 equal the reference. Pada: 349 lines, none accented. This is the only one of Vols 2–5 whose Saṃhitā verses come from the reference (REQUIREMENTS Part B "Vol 2 Sūktas 3–19 only").
- **Nov 17–18 — glosses and names:** 160 labelled glosses of quoted Ṛks replaced by `**GLOSS**` (gloss session, `gloss_marker.py`; the 93-place merge conflict with the clean-up branch was resolved by script, `repair_log.md`); `refs_apply.py` unified the reference names by the one list (en deva 1,852, en latin 2,990, twin 622 places; `refs_applied.tsv`, 6,437 lines checked now).
- **Nov 18–19:** the user supplied the machine-read text: file 2 (pp. 386–808) on Nov 18, file 1 (pp. 2–385) on Nov 19 (a file uploaded earlier under the name `rig_2_1.md` was of Maṇḍala 6–7 and was not kept). Together the whole volume; pages without their own running head: 9, 98, 123, 178, 194, 222; 415, 420, 551, 628, 662, 679, 735.

### 2.5 Nov 24–26 — second pass begun (S1 and the `[?]` list; no reader pass) and the stopped all-volume run

- **Nov 24:** the prompt `docs/prompts/second_pass/VOL2.md` was made by `tools/rv/second_pass_prompt.py`. It records the user's judgement that the translation "is trusted, not re-translated", that numbers come from the supplied Kannada (whose numerals the user declared correct for Vols 1–6, Nov 24), and the stages S0–S6.
- **Nov 25 (03:00–04:42):** under the heading "second pass" the shared tools made the **Kannada book** from the supplied files, removed the 93 end-mark `[accent ?]` tags and 23 remark lines that the reference verses had made obsolete (`tools/rv/qmark_cleanup.py`), and listed the remaining **413 `[?]`** with the evidence of the supplied pages (`tools/rv/qmark_resolve.py` → `review/second_pass/qmarks.tsv`, read-only, nothing in the text changed).
- **Nov 26 (03:04–03:06):** an all-volume clean-up run (Vols 2–10, `cleanup_remarks.py N all`; dry-run count for Vol 2: 353 lines) rebuilt Vols 2 and 3; **"stopped at the user's word: Vols 2 and 3 put back exactly as before the run (text, logs, PDFs)"** (`275918006`). So the English file keeps the state of Nov 25; the generic-remark removal of M5a (Vol 2 dry run: 353 lines) has not been applied to it, and the text-bearing commit that put it back is the last to touch the PDF in git.

### 2.6 Nov 28 — front matter and Kannada book

Kannada review PDF for Vol 2 (839 pp.; press and year printed from the colophon, Vol 2 is one of the volumes whose colophon gives them, T23); Pīṭhike added in Kannada only (`kn_front.py`, `8c4c2cccb`); English contents drafts for Vols 2 and 3 written and the English contents section placed in the md (`47141741b`, then after the Preface at the top, `c5c6c8dc0`). The contents generated by us moved to the end of the book (user, `42084d6a6`) with a bucket-list entry (remove it or hyperlink the original's translated contents).

## 3. Tooling, by purpose

| Purpose | Tools (where) | Used in |
|---|---|---|
| Reading scans | `view.py`, `crop.py`, `zoom.py`, `zc.py`, `ruler.py`, `acc.py`, `montage.py`, page map `pages.py` (`archive/vol2/tools/`) | Oct 27 |
| Numeral review | `locate.py`, `latin_filter.py`, `build_review.py`, `pagework.py`, `secrep.py`, `apply.py`, `addnote.py`, `qctx.py`, `hedge.py`, `pass_log.py` | Oct 27 |
| Accents | `samcrop.py`, `accent.py`, `sam.py`; later `publish/tools/accents/accent_compare.py`, `accent_replace.py` | Oct 27, Nov 17 |
| Print build, old style | `publish/build_vol2.py`, `publish/vol2_clean.py`, `voice.py`, `review_all.py` (worklist) | Oct 5 → |
| Clean-up and markers | `tools/rv/cleanup_remarks.py`, `gloss_marker.py`, `refs_apply.py` (+ `rv/references.tsv`) | Nov 17–18 |
| Supplied text | `html_pages.py`, `prose_kn.py`, `html_to_kn.py`, `extract_figures.py`, `qmark_cleanup.py`, `qmark_resolve.py` | Nov 18–25 |
| Shared print step | `publish/volbook.py`, `printfix.py`, `build_all.py` → `publish/BUILD_STATUS.md` | Nov 25 → |

## 4. Layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1 | translator's own care in the first sessions | whole volume | draft with 3,268 `[?]` (Oct 6) |
| 2 | cross-check against a second scan (Oct 6) | pp. 31–74 | about 60 `[?]` cleared in the first batch |
| 3 | numeral/`[?]`/accent pass by the model reading crops (Oct 27) | all 822 PDF pages | `[?]` 3,268 → 432; references and grammar rewritten as the print shows |
| 4 | reviewer worklist (Oct 17, regenerated Oct 27) | every `[?]` | 431 rows for Vol 2 after regeneration; I found no record of reviewer entries for Vol 2 (Vol 3's state says its reviewer columns were empty on Oct 27) |
| 5 | clean-up of our remarks (Nov 17, user-directed) | remarks by kind | about 600 whole lines and tags removed, all logged |
| 6 | accent check against the reference (Nov 17) | 176 Ṛks | 93 replaced; all 176 equal the reference |
| 7 | `qmark_resolve.py` evidence list (Nov 25) | 413 `[?]` | list only |

Not done for Vol 2: the Sonnet second pass of Kannada against English (Nov 24 prompt not run); a check of numbers against the supplied text (`recheck_numbers.py` was built for Vol 1); the generic-remark clean-up of M5a; any pass of the user's own on the review pages.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 5 | first print PDF | 1,221 |
| Oct 6 | after the scan-B corrections, lighter bold | 1,217 |
| Oct 27 | after the numeral/accent pass (no dotted circles) | 1,415 |
| Nov 26 | rebuilt and put back; file last touched by `275918006` | 1,415 |
| Nov 28 | `build_all.py`; BUILD_STATUS lists 90 page headings of the original still in the body, 739 "original p. N", `[?]` 513 and `[sic]` 164 counted in the PDF text | 1,415 |
| Nov 28 | Kannada book | 839 |

The English review PDF has not been rebuilt through the full print rules (REQUIREMENTS A4 rules 1–19) the way Vol 1 was on Nov 29.

## 6. Where Vol 2 stands (Nov 29 2026)

- English file: 413 `[?]`, 142 `[sic]`, 160 `GLOSS` markers, 0 `NOTE`, 0 `[accent ?]` (checked now by grep). No final copy while `GLOSS` markers remain (D9).
- Open on record: varga numerals unreconciled with the colophons; the 23 "tentative" mentions the user wished to review; the `[?]` kept for the user; page-heading and "original p." residues in the print; the end-of-book contents decision; whether to run the second pass on the prompt of Nov 24.
- Sanskrit layers: the Saṃhitā blocks equal the reference; Pada and bhāṣya blocks come from the scan reading and have not been replaced from Wikisource.

## 7. Lessons from Vol 2 (records)

1. A remark tool must treat "Sūkta 6." as a number before a full stop, not an abbreviation (LESSONS Nov 17).
2. Removing remarks by pattern needs one kind at a time and a read sample (PUBLICATION_TODO, group B).
3. Two writers on one file conflict: the Nov 17 clean-up and the gloss session changed the same file in 93 places and the merge had to be done by script.
4. Check that an uploaded file is the volume it is named for (the Nov 18 file called `rig_2_1.md`).
5. An all-volume run on files already agreed by the user can be undone only because the run was one commit (Nov 26).

## 8. Sources used

`vol2/STATUS.md`, `README.md`, `vol2_state.md`, `vol2_runbook.md`, `vol2_pass_log.md`, `CLEANUP_PROMPT.md`, `review/repair_log.md`, `review/second_pass/qmarks.tsv`; `archive/vol2/tools/`, `archive/vol2/review/`; `docs/HISTORY.md`, `LEGACY_SCAN_WORKFLOW.md`, `REQUIREMENTS.md`, `LESSONS.md`, `docs/prompts/second_pass/VOL2.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; git log of `vol2`, `archive/vol2`, root `Rigveda_Samhita_Vol2_*` (commit hashes in the text). Checked now: line counts of the md files, `grep` counts of marks, `pdfinfo` page counts.

*Caveats.* The first translation sessions (before Oct 2 for pp. 1–257) are not in git; number of sessions, scans used and exact dates are unknown. "Scan B" of Oct 6 is not identified in the records. The Oct 27 pass is described from the state file, pass log and commit titles; the per-numeral reading lists in `archive/vol2/review/` were not re-checked. The model that did each stage is recorded only where a commit carries a co-author line; I did not rely on those.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol2/`, `vol2/review/`, `archive/vol2/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol2/contents_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol2/frontmatter_en.json` | 2026-11-28 | Contents data for Vols 2–26 (parsed Kannada contents, English drafts for Vols 2, 3); api_frontmatter works for legacy volumes |
| `vol2/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol2/review/accent_report.tsv` | 2026-11-17 | Vol 2 accents: compare tool for the old layout, report of 176 Rks (no text change) |
| `vol2/review/cleanup_proposal.md` | 2026-11-17 | Vol 2 clean-up: Step A1 proposal (counts, no text change) |
| `vol2/review/glosses_left.tsv` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol2/review/glosses_removed.tsv` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol2/review/preface_kn.md` | 2026-11-28 | Pīṭhike added: English+Kannada for Vols 12, 14, 15 (api_front.py); Kannada for Vols 2, 7, 8, 9, 25 (new tools/rv/kn_front.py) |
| `vol2/review/review_PDF1-100.json` | 2026-10-27 | Vol 2 pass: tools, review page PDF 1-100, first fixes pp. 1-21; runbook: Saṃhitā accents |
| `vol2/review/review_PDF101-200.json` | 2026-10-27 | Vol 2 numeral pass: PDF 142-170 references, varga headers, p. 155 grammar re-read |
| `vol2/review/review_PDF201-300.json` | 2026-10-27 | Vol 2 pass: review page PDF 201-300 |
