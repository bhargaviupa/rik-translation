# Volume 20 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol20/` (STATUS.md, `parts/batch_costs.md`, `review/repair_log.md`, `review/*.tsv` and reports), the git history of `vol20/` (about 205 commits, Nov 18–28; `git log --reverse -- vol20`; no `archive/vol20`), `docs/LESSONS.md` (Nov 18 entries for Vol 20), `PUBLICATION_TODO.md` (entry of Nov 19), `root_tasks_bhr.md`, `publish/BUILD_STATUS.md`. Model: `vol1-bhr.md`. "Checked now" marks a command run for this report.*

## 0. What Volume 20 is

Volume 20 of the 1949–52 Kannada edition: **Maṇḍala 5, Sūktas 63–87 (to the end of Maṇḍala 5, with the Pariśiṣṭa/Śrī-sūkta appendix) and Maṇḍala 6, Sūktas 1–28**, Fourth Aṣṭaka, Adhyāyas 5–6; printed pp. 1–844 (colophon of the sixth adhyāya and the closing lines "ಶುಭಂ ಭೂಯಾತ್ | ಮಂಗಳಂ" at p. 844). The preface is dated 30-3-1953. A new-style volume made from the user's machine-read text by Sonnet agents (not by the Batch API). Files in `vol20/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol20_English_Translation.md` | the English (30,680 lines, 2.97 MB checked now; 412 `**NOTE**`, 150 `**GLOSS**`; 848 `### Printed p.` headings) |
| `Rigveda_Samhita_Vol20_Kannada_Text.md` | the Kannada text made by script (3.31 MB) |
| `html/rig_20.md` | the supplied text (two files, 68 pictures extracted) |
| `parts/batch_costs.md` | agent cost log |
| `data/units.jsonl`, `review/` | units, import/structure reports, lists, review PDFs |
| `volcfg.json`, `pubcfg.json`, `contents_en.json`, `contents_src/`, `own_preface.json` | configuration, front-matter data (contents from the user's scans) |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 18 | prompt, supplied text prepared by hand-concatenation, config, STATUS |
| 2. Translation by agents | Nov 18 06:34 – Nov 19 01:23 | 48 logged agent batches of three windows, pp. 1–844 |
| 3. Preface and review PDFs | Nov 19 | preface translated and installed; English and Kannada review PDFs |
| 4. Shared clean-ups | Nov 24–26 | word-meaning report, reference names, units rebuilt |
| 5. Contents from the user's scans | Nov 28 | Kannada transcription, English contents, Kannada book rebuilt |
| 6. Finishing checklist, QA sample, second reading | not done | see section 6 |

## 2. Chronology

### 2.1 Nov 18 — set-up
- 06:24: prompt for the translation session (`CONTINUE_PROMPT_HTML.md`: agent route, **`**GLOSS**` marker for quoted passages with no Kannada meaning**, as decided by the user on Nov 17); the small tool fixes of the Vol 19 session (page heads, Anuvāda lines, `check_labels`) brought to `main` first.
- 06:29 supplied text prepared: `rig_20_1.md` + `rig_20_2.md` (supplied Nov 18); 68 pictures (23 + 45) extracted; footer lines removed; `<!-- page 1 -->` inserted at line 744. **`merge_md.py` refused** at the seam of pp. 378–381 (each file alone splits pp. 378 and 381 as heads; the merged file reads 379/380 as pages and merges 378/381 into the page before: the splitter's neighbour rule), so the two files were concatenated by hand with the same one-blank-line join; the merged file splits into 814 pages, printed 1–844. Tool TODO recorded (STATUS): `merge_md.py` should accept such a seam.
- The sūkta numbers printed in a few heading lines are OCR-damaged (e.g. "೬೦" for 70, "೨" for 22); translators write what the text prints and mark a NOTE. Pages without running head of their own: 30 of 844 (30, 38, 140, 162, 188, 214, 223, 314, 324, 339, 340, 366, 378, 381, 384, 385, 416, 442, 446, 458, 468, 504, 590, 608, 612, 636, 647, 732, 764, 806). Page 339 has no text in the supplied md.

### 2.2 Nov 18–19 — the run
- Batches of three windows, one agent each; commits `Vol 20: printed pp. …` from 06:34 on Nov 18 (pp. 1–6) through Nov 19 01:22 (pp. 841–844); "translation complete through printed p. 844" at Nov 19 01:23 (`f5d56bc83`).
- **Cost** (`parts/batch_costs.md`): 48 logged batches; figures exist for 46 (batches 36 and 37 have none); the STATUS total is **about 7,991,122 agent tokens** and the sum of the 46 rows is the same figure (checked now); 140k–185k tokens a batch, 4.6–6.3 minutes each, about 9–10k tokens a page.
- Hand repairs (`review/repair_log.md`, 16 lines, and `batch.py fix` logs): `##` headings inside windows changed to bold (pp. 1–6, 266–271; LESSONS: `##` is reserved for sūktas/maṇḍalas; BRIEF.md TODO); a stray Saṃhitā label (pp. 278–283); the Sūkta 86 heading (pp. 241/242); a page heading between label and block (pp. 432–437); two translator remarks removed (pp. 459–477); Gist and Pratipadārtha wording (pp. 676–681, 792–797); w0521's `kn.md` repaired by script instead of `batch.py fix` (logged after the fact).
- Recurring tool gap left unchanged (STATUS, LESSONS Nov 18): a garbled Pratipadārtha/Bhāvārtha label leaves those lines inside the `>` bhāṣya block (about a dozen windows: w0045, w0075, w0087, w0093, …), repaired each time by the agent.
- Stage check: `audit 20` passes; all 25 + 28 sūkta headings in order; Ṛk headings gap-free in each Maṇḍala 6 sūkta; `check_labels.py 20`: 1,518 English blocks against 1,519 Kannada blocks, 0 unmatched, 0 misplaced (the extra Kannada block is unexplained); 399 NOTE and 139 GLOSS marks then (412 and 150 now).
- One passage flagged by the agent itself: in w0645 (pp. 645–651, Indra etymologies and Nirukta 10-8) much Sanskrit was left unquoted; to be checked by the editor.

### 2.3 Nov 19 — preface and first PDFs
- 05:25 the preface was translated by an agent and installed before printed p. 1 (`84f589ec8`, checked by `api_front.py --rebuild`; PUBLICATION_TODO records 13 notes).
- 05:29 review PDFs with `publish/volbook.py 20`: English **1,450 pp.**, Kannada **937 pp.** (PUBLICATION_TODO), front matter = title page and credits only; `pubcfg.json` with imprint and year patterned on Vol 18 and the preface date, placeholders until the user decides. Merged to `main` the same day (together with the Vol 20 PDFs from the branch `serene-ride`, `root_tasks_bhr.md`).

### 2.4 Nov 24–28 — shared work
- Nov 24: word-meaning report `review/pratipada_check_source.tsv` (1,436 rows) made for Vols 12, 14–20; not applied to Vol 20.
- Nov 26: reference names unified (`refs_applied.tsv`, 150 rows); units rebuilt by `rv structure` + `rv import` for Vols 11, 19, 20, 21. For Vol 20 `rv structure` was recorded as "not usable on this volume (0 sūktas matched)" at the end of translation; `data/units.jsonl` exists now.
- Nov 28: contents from the user's scans (Kannada transcription, English contents, config; `89eda7b26`), Kannada book rebuilt with the contents pages (`62121f5a4`), own-preface skeleton, English contents section written into the md after the Preface (`bd35abeda`, `c5c6c8dc0`).
- Nov 28 01:59 builds in `BUILD_STATUS.md`: English **1,450 pp.** (NOTE 400, GLOSS 148 still printed, "as supplied" 2) and Kannada **847 pp.**

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Prepare text | `extract_figures.py`, `html_pages.py`, `html_to_kn.py`; the files joined by hand because `merge_md.py` refused |
| Translate and gate | `batch.py` (next/done/audit/fix), `BRIEF.md`, `check_labels.py` |
| Structure | `rv structure`, `rv import` (`structure_report.md`, `import_report.md`) |
| Lists | `source_faults.tsv` (470 rows), `notes.tsv` (413), `stray_lines_removed.tsv` (11), `refs_applied.tsv` (150), accent reports |
| Front matter | `api_front.py`, `contents_to_md.py`, scan transcription of the contents |
| Print | `publish/volbook.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | What | Effect |
|---|---|---|
| 1. Window gates and `VERIFIED` | script, every window | structure of every window |
| 2. Stage check | `audit`, `check_labels.py 20` | 0 misplaced; all sūkta and Ṛk headings present |
| 3. Reference unification | `refs_apply.py` | 150 changes, numbers proven unchanged |
| 4. Import proofs | `rv import` | reports only |

**Not done:** the finishing checklist (accent application, Kannada headings, QA sample), any QA by reading, the second reading, front-matter translation of board and abbreviations, notes for the Pariśiṣṭa, the decisions on 412 NOTE questions.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Nov 19 | English and Kannada review PDFs (title and credits only) | 1,450 / 937 |
| Nov 28 | `vol20_full_Eng.pdf` / `vol20_full_Kan.pdf` through `build_all.py` | 1,450 / 847 |

No final copy; imprint and year are placeholders.

## 6. Where Vol 20 stands and what is open (Nov 29 2026)

- Translation complete, pp. 1–844. **412 `**NOTE**` and 150 `**GLOSS**` marks** (checked now) are open; a final copy is not printed while a marker remains (`docs/GLOSS_PROMPT.md`: the glosses are to be filled from our own edition's translation of the quoted Ṛk once the table exists; not started).
- Open items in STATUS: the preface notes (a decision of Nov 19: installed, with 13 notes); w0645 to be checked against the Kannada; `merge_md.py` TODO for seams.
- Page 339 has no text in the supplied md; 30 pages without own running head (not a fault).
- Front matter in English (board of scholars, abbreviations) is not translated in the volume's own records; the contents come from the user's scans.
- Sanskrit layers not replaced from Wikisource (K9); the word-meaning report not applied.

## 7. Lessons specific to Vol 20

1. **A merged file can be refused for a good reason:** the splitter's neighbour rule fails when a seam falls on a page that each file reads differently; hand concatenation worked, the tool should accept it.
2. `##` is reserved for sūktas and maṇḍalas; a window that writes `##` sub-headings fails verify.
3. A garbled label leaves following lines inside the bhāṣya block; the pattern recurred in Vols 19, 20, 21 (twice is a pattern, CLAUDE.md rule 7).
4. Gloss markers must be set at translation time: Vol 20 was the first agent volume told to write `**GLOSS**` instead of its own gloss (150 now).
5. `batch.py new` writes the source range in printed pages (`@1-844`): set by hand from `html_pages.py` (LESSONS).

## 8. Sources used

`vol20/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/*.tsv`, `pubcfg.json`; `docs/LESSONS.md`, `docs/GLOSS_PROMPT.md`, `PUBLICATION_TODO.md`, `root_tasks_bhr.md`, `publish/BUILD_STATUS.md`; git log of `vol20/`.

*Caveats.* `vol20/STATUS.md` was last written Nov 19. The Nov 19 PDF page count (1,450 / 937) is from PUBLICATION_TODO; the Kannada count differs from Nov 28 (847) because of later print rules and contents. Token totals are agent tokens as reported to the dispatcher.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol20/`, `vol20/review/`, `archive/vol20/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol20/review/accent_flags.tsv` | 2026-11-18 | Vol 20: printed pp. 32-38 |
| `vol20/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol20/review/accent_report_cumulative.tsv` | 2026-11-18 | Vol 20: printed pp. 1-6 |
| `vol20/review/kannada_verse_corrections.tsv` | 2026-11-18 | Vol 20: stage check at p. 172, STATUS, cost log |
| `vol20/review/verse_misreadings_settled.tsv` | 2026-11-18 | Vol 20: stage check at p. 172, STATUS, cost log |
