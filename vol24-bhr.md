# Volume 24 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol24/STATUS.md`, `parts/batch_costs.md`, `review/` (repair_log.md, qa_sample.md, qa_sample_2.md, contents_check.md, notes.tsv, accent reports), `docs/LESSONS.md` (Vol 24 section), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol24/` (192 commits, 181 of them on Nov 24; counted now with `git log -- vol24 archive/vol24`; there is no `archive/vol24`). Times are those of the commits.*

## 0. What Volume 24 is

Part 24 of the 1949–52 Kannada edition (Sāyaṇa's bhāṣya with H. P. Venkata Rao's Kannada commentary): **Maṇḍala 8, Sūktas 21–67** (Aṣṭaka 6, adhyāyas 2–4; 47 sūktas, 730 Ṛk headings), printed pp. 1–797 with a preface. Sūktas 49–59 are the Vālakhilya sūktas (80 Ṛks); the preface says Sāyaṇa wrote no bhāṣya on them and the printed bhāṣya is that of the Poona Vaidika Saṃśodhana Maṇḍala edition. The volume starts inside Maṇḍala 8, so there is no Maṇḍala heading before Sūkta 21. Made from the user's **machine-read text**; no scans, no numeral file.

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol24_English_Translation.md` | the English (about 2.6 MB), pp. 1–797 |
| `Rigveda_Samhita_Vol24_Kannada_Text.md` | the Kannada book made by `batch.py` |
| `html/rig_24.md`, `html/_layout.json`, `html/figures/` | supplied text (two files joined), layout of the front matter, 43 pictures |
| `parts/batch_costs.md`, `work/` | the cost log of the 42 agent batches |
| `review/` | repair log, notes (524 rows), accent reports, QA samples, `contents_check.md`, `refs_applied.tsv`, `vol24_full_Kan.pdf` |
| `contents_en.json`, `contents_src/`, `pubcfg.json` | publication data |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 24 09:38 | two supplied files joined by hand, pictures extracted, window 6 |
| 2. Translation by agents | Nov 24 09:42–17:13 | 127 windows in 42 batches of three windows (batch 42: four) |
| 3. Preface, headings, checklist | Nov 24 22:54–23:06 | preface installed, Kannada headings, accent report, two QA samples |
| 4. Page-marker repair | Nov 25 01:50 | 13 missing and 5 wrong page markers corrected |
| 5. References, Kannada PDF, contents | Nov 26–28 | uniform reference names; Kannada review PDF; English contents |

## 2. Chronology

### 2.1 Nov 24 09:38 — set-up

- Supplied as `rig_24_1.md` (to p. 390/391) and `rig_24_2.md` (from p. 391); neither kept (the user has them). Changes to the text, and nothing else: 43 embedded pictures (22 + 21) moved to `html/figures/` by `extract_figures.py` (none is a title page or cover, the first is at line 2298, so the PDF has no title pictures); the converter's footer lines and `Markdown source` first lines removed; marker `<!-- page 1 -->` inserted before the body's "ॐ" (line 183).
- **`merge_md.py` refused** (seam at p. 391/392); the files were joined by hand as the tool does. *This later cost something* (2.4): the join lost the `---` page separator at the seam.
- `html_pages.py`: 758 pages for printed 1–797; 39 printed pages have no running head of their own (STATUS lists them). OCR-damaged head numbers are corrected by the offset rule.
- Conventions as Vol 21 (`volcfg.json`, window 6); agent prompt `docs/prompts/VOL24_AGENT_PROMPT.md`. No Batch API.

### 2.2 Nov 24 09:42–17:13 — the agent run

- One fresh Sonnet agent per batch of three windows (CLAUDE.md loop: `batch.py next`, write `en.md`, `batch.py done` until VERIFIED); the dispatcher added a cost line per batch. **42 batches, 127 windows**, per batch **142k–204k tokens (typically 150–190k), 12–26 tool uses, 3–7.6 minutes**; total **about 7.2 M tokens** (STATUS: 7.17 M), about 9k tokens a page (Vol 12 route about 10k a page). No API money.
- Rhythm in the log: batches 1–20 between 09:44 and 11:24; a pause with a usage limit (batch 21's agent stopped after w0389 and was resumed; its logged tokens count only the resumed part, 190,402); batches 21–42 from 15:23 to 17:13 (about 5 minutes a batch).
- "Stage checks" (STATUS commits) at pp. 194, 388, 574 and 758 compared the heading list with the contents. The check at p. 194 found w0220's **missing `## Sūkta 32`** heading (the head lines were OCR-damaged: ಸೂಕ್ತ-೨೨ for 32, ೨೫ for 35, ೨೯ for 39…), inserted by the dispatcher (logged). Agents wrote sūkta numbers from the particulars line and the announcement, with a NOTE.
- Hand repairs: about 80 `batch.py fix` calls inside windows (merged Saṃhitā/Pada or bhāṣya/Pratipadārtha blocks and garbled labels most often; stray "XXIV nn" lines; ten missed running heads at pp. 55, 179–181, 193, 306, 338, 359, 367, 728 …; eight plain-text introductions made into blocks). First `done` refusals about one per window (inline ⟦ ⟧ not in kn.md, Latin-letter Sanskrit, Kannada in the Gist). Dispatcher repairs (repair log): w0220 heading; a translator remark removed at w0344 (batch 18); **w0533**: an agent had edited `kn.md` with its own script instead of `batch.py fix` (unlogged, found and logged after the fact; prompt line added from batch 29); a failed `done` regenerating `kn.md` and wiping earlier fixes (batch 21; prompt line from batch 22). The Ṛk 1 of Sūkta 21 was split into Saṃhitā/Pada by the dispatcher (logged, at 22:54).
- Last window: p. 797 with the sixth aṣṭaka's fourth-adhyāya colophon and "ಶುಭಂ ಭೂಯಾತ್", nothing added. `check_labels.py`: 2,298 English blocks = 2,298 Kannada blocks.

### 2.3 Nov 24 22:54–23:06 — checklist

Preface translated and installed (logged); `kn_headings.py --write`: 47 sūktas, 730 Ṛks; `refs_fix` 0 changes, `repair_inline` 0 left, `check_inline` 0 mismatches over 127 windows; accent report (`accent_volume.py 24`; 108 NOMATCH, 8 DIFF, 1 ABORT; no `--api` key, nothing written); `contents_check.md` compares the printed contents with the body (entries differ by one page where a sūkta's introduction ends the previous page; not a fault, LESSONS). **QA samples:** round 1, 24 pages: 4 ERRORs (the printed English of Ṛk 29 missing at p. 520; two quotation overruns at pp. 230 and 422; missing page markers) and 5 MINORs; the sample was doubled, round 2, 24 other pages: 1 ERROR (a quotation cut short at p. 566), 8 MINORs. All ERRORs but the page markers were repaired by logged edits. Counts at the end: 473 `**NOTE**` marks (524 rows in `notes.tsv`; the English file holds 475 NOTE lines when counted now), 40 `**GLOSS**` marks (STATUS later says 52), 0 `[?]`.

### 2.4 Nov 25 01:50 — page-marker repair (QA finding F4)

Because the hand-joined seam lost its `---` separator, the page chunks counted from p. 391 on were one off; of the 39 pages without a running head agents had inserted markers for 26, **13 had none** (59, 61, 63, 64, 75, 224, 225, 233, 259, 260, 447, 489, 763) and **5 carried a wrong number** (59 as 60, 61 as 62, 63 as 65, 75 as 76, 233 as 234). The dispatcher corrected both files (logged) from the page chunks of the supplied text. Both files then have exactly 797 markers. Lesson: a hand-joined seam must keep its page separator.

### 2.5 Nov 26–28

Nov 26 06:20: reference names unified in all volumes (`refs_applied.tsv`, 76 rows for this volume). Nov 28: Kannada review PDF; contents scan for Vols 21–25; English contents section written into the md (`70a7b44d8`) and placed after the Preface by `c5c6c8dc0`.

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Source preparation | `merge_md.py` (refused), `extract_figures.py`, `html_pages.py` |
| Agent loop | `batch.py next/done/audit/fix`, `CONTINUE_PROMPT_HTML.md`/`VOL24_AGENT_PROMPT.md`, `parts/batch_costs.md` |
| Checks | `check_labels.py`, `refs_fix.py`, `repair_inline.py`, `check_inline.py`, `kn_headings.py`, `accent_volume.py`, `refs_apply.py` |
| Print | `publish/build_all.py --kan`, `contents_to_md.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Gates per window | 127 windows | about one refusal per window, about 80 `fix` calls |
| Stage checks | pp. 194, 388, 574, 758 | the missing Sūkta 32 heading |
| QA round 1 and 2 (independent, read-only) | 48 pages | 5 ERRORs, 13 MINORs; ERRORs repaired; 9 MINOR points left for the editor |
| Accent report | all lines | gaps listed, none written |

Not done: the editor's reading of the 524 NOTE questions and the contents entries that differ from the heading pages; word-meaning check (no row in the records for this volume).

## 5. The publication line

Kannada review book only: `vol24/review/vol24_full_Kan.pdf`, **962 pages** (Nov 28; passes). No English print build; the supplied text has no title-page pictures, so the PDF needs either the front-matter scan or the user's decision to build from the supplied text. Press and year unknown (T23). The front matter of the supplied text: preface (line 1), contents (39–141), abbreviations (145).

## 6. Where Vol 24 stands (Nov 29 2026)

English complete (pp. 1–797); on `main` as far as the translation files go (STATUS says merge only when the user says; PUBLICATION_TODO lists it among the translated volumes). Open: 524 NOTE questions, 52 GLOSS marks (quotations without Kannada meaning, to fill from our own edition), 9 MINORs, Sūkta 37 particulars ("Śyāvāśva" vs the print's ಶ್ವಾನಾಶ್ವಃ), the damaged Sāyaṇa-bhāṣya/Pada/Pratipadārtha lines (the English follows the text and marks them with NOTE), the `check_labels` one-block difference after `kn_headings`, print PDF.

## 7. Lessons specific to Vol 24 (LESSONS "Vol 24 lessons")

1. A damaged sūkta head can drop a `##` heading without any gate noticing; stage checks against the contents find it.
2. Agents must repair only with `batch.py fix`; a failed `done` regenerates `kn.md` and wipes fixes.
3. A hand-joined seam must keep the `---` page separator (5 wrong and 13 missing markers).
4. Cost of the agent route about 9k tokens a page, 7.2 M for the volume, against $7.6 for Vol 23 by API.

## 8. Sources used

`vol24/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `qa_sample*.md`, `contents_check.md`; `docs/LESSONS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; git log of `vol24/`.

*Caveats.* Token counts are those logged by the dispatcher (batch 21 counts only the resumed part); GLOSS and NOTE counts differ between STATUS lines and counts made now; no per-window cost record exists beyond the batch lines.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol24/`, `vol24/review/`, `archive/vol24/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol24/review/accent_flags.tsv` | 2026-11-24 | Vol 24: printed pp. 7-12 |
| `vol24/review/accent_report.tsv` | 2026-11-24 | Vol 24: printed pp. 1-6 |
| `vol24/review/accent_report_cumulative.tsv` | 2026-11-24 | Vol 24: printed pp. 1-6 |
| `vol24/review/accent_report_pages.tsv` | 2026-11-24 | Vol 24: accent report, contents check, metrics, lessons |
| `vol24/review/inline_mismatch.tsv` | 2026-11-24 | Vol 24: preface installed; Ṛk 1 of Sūkta 21 split into Saṃhitā/Pada (logged); Kannada headings; inline_mismatch.tsv |
