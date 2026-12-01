# Volume 21 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol21/` (STATUS.md, `parts/batch_costs.md`, `review/repair_log.md`, `review/contents_check.md`, `review/import_report.md`, `data/source_fixes.tsv`, `review/*.tsv`), the git history of `vol21/` (about 210 commits, Nov 18–28; `git log --reverse -- vol21`; no `archive/vol21`), `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `root_tasks_bhr.md`, `publish/BUILD_STATUS.md`. Model: `vol1-bhr.md`. "Checked now" marks a command run for this report.*

## 0. What Volume 21 is

Volume 21 (Jayachamarajendra Vedaratnamala no. 21; editor-translator H. P. Venkata Rao, Sree Sharada Press, Mysore, 1953): **Maṇḍala 6, Sūktas 29–75 and Maṇḍala 7, Sūktas 1–19**, Aṣṭaka 4 adhyāyas 7–8 and Aṣṭaka 5 adhyāyas 1–2; printed pp. 1–841 (preface and contents before p. 1; the text ends with `॥ ಮಂಗಳಂ ॥`). A new-style volume made from the user's machine-read text by Sonnet agents, as Vol 20, on the branch `claude/elegant-rubin-ivuybj`, merged to `main` on Nov 19. Files in `vol21/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol21_English_Translation.md` | the English (36,387 lines, 2.97 MB checked now; 375 `**NOTE**`, 164 `**GLOSS**`; 833 `### Printed p.` headings) |
| `Rigveda_Samhita_Vol21_Kannada_Text.md` | the Kannada text made by script (3.06 MB) |
| `html/rig_21.md` | the supplied text (two files, 94 pictures extracted) |
| `data/source_fixes.tsv`, `data/units.jsonl` | the logged corrections of the Kannada text (274 rows), the units |
| `review/` | repair log, notes list, check lists, import/structure reports, preface draft, `vol21_full_Eng.pdf`, `vol21_full_Kan.pdf` |
| `volcfg.json`, `pubcfg.json`, `contents*.json`, `frontmatter_en.json`, `own_preface.json` | configuration, front-matter data |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 18 | prompt (Vol 20's as template), supplied text merged, config |
| 2. Translation by agents | Nov 18 08:51 – Nov 19 03:44 | 44 batches of three windows, pp. 1–841 |
| 3. Preface and first PDFs | Nov 19 | preface translated and installed; front matter from the md; PDFs built |
| 4. Word-meaning corrections | Nov 24 | 59 + 215 certain Pratipadārtha corrections applied |
| 5. Print rules and reference names | Nov 26 | rebuilt through the shared print step; references unified |
| 6. Front pages, contents | Nov 28 | contents from the user's scans, English contents in the md |
| 7. Finishing checklist, QA sample, second reading | not done | see section 6 |

## 2. Chronology

### 2.1 Nov 18 — set-up
- 08:41 prompt for the dispatcher session (no `vol21/CONTINUE_PROMPT_HTML.md` existed; the Vol 20 one was the template); 08:48 set-up commit: supplied text `rig_21_1.md` (to p. 388) and `rig_21_2.md` (from p. 389), supplied Nov 18, merged losslessly by `merge_md.py` (776 pages in the inputs = 776 merged); footer lines (`Pages: 400/400`, `₹0`, `Pages: 454/454`) and the second file's `Markdown source` marker removed; **94 pictures** moved to `html/figures/`; `<!-- page 1 -->` inserted before the body title page (line 366). The two input files are not kept in the repository.
- `html_pages.py` finds 777 pages, printed 1–841; 64 printed pages have no running head of their own (listed in STATUS; not a fault, lesson 67); ten running-head numbers misread by OCR were corrected by the offset rule (e.g. `828`→629, `68`→668). Front matter (lines 1–365): title pages, publisher's dedication, board of scholars, preface (ends about line 210), table of contents; no list of abbreviations.

### 2.2 Nov 18–19 — the run
- Batches of three windows from `Vol 21: printed pp. 1-6` (Nov 18 08:51) through pp. 839–841 (Nov 19 03:44); `a43959588` "translation finished through printed p. 841". 44 batches are in `parts/batch_costs.md`; **only 36 of 44 rows carry a figure for tokens and minutes — the last eight rows (pp. 697–841) read "pending"**, so no token total is recorded for Vol 21 (STATUS leaves its Metrics table empty).
- Verified by `done` (VERIFIED for every window), `audit` (passes at p. 841), `check_labels.py 21` (0 blocks under another section's label; 2,075 English blocks, 2,076 Kannada blocks) and `rv import` (372 NOTE marks = 372 rows in `review/notes.tsv` at that time).
- Hand repairs in `review/repair_log.md` (16 lines): w0121 (pp. 121–128: `kn.md` and `pages.json` edited by a Python script instead of `batch.py fix`: p. 123 marker corrected from 124; Saṃhitā of Ṛk 19 wrapped in a block); w0527 (Sūkta 71 Gist: "Vaiselevadeva-śastra" corrected to "Vaiśvadeva-śastra", spelling only); w0592/w0607 (a first `fix` removed two Sanskrit lines with a figure caption, a second restored them; p. 613 appended to `pages.json`); w0614 and w0635 (translator remarks removed from Gists).
- Script gaps seen again and again (STATUS, LESSONS): a garbled label before Pada/bhāṣya, Pratipadārtha lines inside the bhāṣya block, unblocked Anuvāda/particulars, stray `XXI nn` lines, running heads inside blocks (pp. 123/124, 153, 336, 431, 585, 629, 656, 804–807 and others).
- Open at the end: 164 `**GLOSS**` markers (quotations without a Kannada meaning, to be filled from our own edition); 5 Sanskrit blocks differing from the source (`import_report.md`: 21.6.030.03, 21.6.065.03, 21.7.001.21 samhita; 21.7.018.14 pada; 21.7.019.11 samhita); `rv structure` found no reference verses for Maṇḍalas 6–7 (not investigated); accent NOMATCH lines need `--api`.

### 2.3 Nov 19 — preface, front matter, first PDFs
- 03:46 preface draft (`review/preface_en_draft.md`; editor's ಪೀಠಿಕೆ, source lines 128–206, translated by one Sonnet agent); 05:19 branch merged into `main` (`36e1e00d1`); 05:21 preface installed before p. 1 in both files with 3 NOTE rows (Sanskrit via kn2deva + `add_iast --inline-only`).
- 05:29 print PDFs built with `volbook.py` (English **1,600 pp.**, Kannada); 07:51 front matter from the supplied md (cover, title pictures, board of ten members as in Vol 18, contents parsed: 66 sūkta entries); 07:54 the contents translated (112 entries) and PDFs rebuilt: English **1,606 pp.**, Kannada **979 pp.** `contents_fixes.json`: p. 586 given to an item whose number the OCR had put on a separate line. Page numbers were not compared with a scan (none supplied; `contents_check.md`).

### 2.4 Nov 24 — word-meaning corrections applied (the one volume of 18–21 where this was done)
- `tools/rv/pratipada_apply.py` (new, Nov 24, commit `c9b94f4af`, tested on a copy of Vol 21: 59 applied, 0 new mismatches) corrected **certain one-letter Pratipadārtha errors**, each confirmed by the supplied Pada block and the Wikisource Pada: **59** in `html/rig_21.md` (`c6ed91f39`; check: 3,076 ok, +59) and **215** in the Kannada text file (`4c582e678`; 8,404 ok, +215). Every change is a row of `data/source_fixes.tsv` (274 rows, all by `pratipada_apply.py`, 2026-11-24). This is an application of the user's Nov 23 rule that the supplied Kannada may be corrected where the reading is certain.

### 2.5 Nov 25–28 — print rules, references, contents
- Nov 26: PDF rules of Vol 1 made general (`printfix.py`, footer, `pdf_check.py`); **Vol 21 English review copies were rebuilt first as the test volume** (with Vol 1; commits `63ad1ee7e`, `90877db86`, `1afadd757`); `build_all.py` and `BUILD_STATUS.md` followed. Reference names unified (`refs_applied.tsv`, 98 rows: en deva 26, en latin 34, kn kannada 33, and the earlier 1/1/1/1); units rebuilt by `rv structure` + `rv import` (`import_report.md`: 11,553 of 12,110 English paragraphs placed; 3 placed more than once).
- Nov 28: contents with a "↑ Contents" back-link on every heading; **a stray numeral in the Sūkta 63 incipit removed in `contents_en.json`** by the user's word (the supplied md unchanged); Kannada book rebuilt with contents links (`59389454c`); English contents section (103 entries, 66 sūktas, pp. 1–828) written into the md after the Preface (`48d834b7e`, `c5c6c8dc0`).
- `BUILD_STATUS.md` (Nov 28 01:59): English **1,586 pp.** (passes; NOTE 348, GLOSS 164, "as printed" 1, "as supplied" 1 still printed) and Kannada **892 pp.**

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Prepare text | `merge_md.py` (lossless here), `extract_figures.py`, `html_pages.py`, `html_to_kn.py` |
| Translate and gate | `batch.py` (next/done/audit/fix), `BRIEF.md`, `check_labels.py` |
| Source corrections | `pratipada_check.py` (`review/pratipada_check.tsv` 1,623 rows, `pratipada_check_source.tsv` 1,841), `pratipada_apply.py` |
| Structure and lists | `rv structure`/`rv import`, `source_faults.tsv` (642 rows), `notes.tsv` (376), `accent_report*.tsv` |
| References | `refs_apply.py` + `rv/references.tsv` |
| Front matter | `contents_parse.py`, `api_front.py`, `contents_to_md.py`, own-preface skeleton |
| Print | `publish/volbook.py`, `printfix.py`, `build_all.py` |

## 4. The layers of review

| Layer | What | Effect |
|---|---|---|
| 1. Window gates | script | structure of every window |
| 2. Stage checks | `audit`, `check_labels.py 21`, `rv import` | 0 misplaced blocks; 5 Sanskrit blocks differ from source |
| 3. Word-meaning check | Pratipadārtha against the supplied and Wikisource Pada | 59 + 215 corrections applied, 0 new mismatches |
| 4. Reference unification | `refs_apply.py` | numbers proven unchanged |
| 5. Print-rule reading | the user's reviews of Vol 1 and the Vol 21 builds | rules A4 1–19 built in `printfix.py` |

**Not done:** QA sample by reading, the finishing checklist, the second reading, application of the accent report, decisions on the 375 NOTEs.

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Nov 19 05:29 | first review PDFs (no front matter scans) | 1,600 (English) |
| Nov 19 07:54 | with cover, title, board, contents | 1,606 / 979 |
| Nov 26 | rebuilt for the new print rules | not recorded |
| Nov 28 | `build_all.py` | 1,586 / 892 |

`REVIEW COPY`; no final copy.

## 6. Where Vol 21 stands and what is open (Nov 29 2026)

- Translation complete, pp. 1–841; **375 NOTE and 164 GLOSS marks** open (checked now); no QA by reading is recorded.
- STATUS.md sections "Outputs", "Publication", "Metrics", "Lessons" and "Pointers" are still the unfilled template; no agent token total.
- Missing: abbreviations list (none in the print), a scan for the contents page numbers, the preface's notes, the 5 differing Sanskrit blocks, `rv structure` reference data for Maṇḍalas 6–7.
- The two input files are not in the repository (the user has them).
- Sanskrit layers not replaced from Wikisource (K9).

## 7. Lessons specific to Vol 21

1. The Vol 20 prompt served as the template; a missing per-volume prompt cost no time (CLAUDE.md rule 7 avoids per-volume prompts).
2. A source-correction tool (`pratipada_apply.py`) may be tested on one volume and applied the same day when its check shows no new mismatch.
3. A volume made early is useful as the print-rule test volume (Vol 21 was rebuilt with Vol 1 on Nov 26).
4. Record agent tokens when the batch is closed; the last eight rows stayed "pending".

## 8. Sources used

`vol21/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/contents_check.md`, `review/import_report.md`, `data/source_fixes.tsv`; `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `root_tasks_bhr.md`, `publish/BUILD_STATUS.md`; git log of `vol21/`.

*Caveats.* STATUS.md was written only in part; later events come from commit messages and the repair log. The page count of the Nov 26 rebuild is not in the files read. Counts of NOTE and GLOSS are from the English file by grep (`**NOTE**` 375 includes the 3 preface rows).

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol21/`, `vol21/review/`, `archive/vol21/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol21/contents_src/` | 2026-11-28 | English contents section written into the md for Vol 23 |
| `vol21/review/accent_flags.tsv` | 2026-11-18 | Vol 21: printed pp. 39-44 |
| `vol21/review/accent_report_cumulative.tsv` | 2026-11-18 | Vol 21: printed pp. 1-6 |
| `vol21/review/kannada_verse_corrections.tsv` | 2026-11-18 | Vol 21: stage check 1 (pp. 1-194): reports; batch cost log |
| `vol21/review/stray_lines_removed.tsv` | 2026-11-18 | Vol 21: stage check 1 (pp. 1-194): reports; batch cost log |
| `vol21/review/structure_report.md` | 2026-11-18 | Vol 21: stage check 1 (pp. 1-194): reports; batch cost log |
| `vol21/review/verse_misreadings_settled.tsv` | 2026-11-18 | Vol 21: stage check 1 (pp. 1-194): reports; batch cost log |
