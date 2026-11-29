# Volume 4 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol4/` (STATUS.md, README.md, vol4_state.md, vol4_runbook.md, parts/, review/, contents_src/NOTES.md), `archive/vol4/`, `docs/HISTORY.md`, `docs/LEGACY_SCAN_WORKFLOW.md`, `docs/parallel_pass/`, `docs/REQUIREMENTS.md` (Part L row, M5a), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol4/`, `archive/vol4/` and the old root files `Rigveda_Samhita_Vol4_*`. "Checked now" marks a figure I counted or measured today. Commit times are author times, not strictly ordered where branches were merged. Commits that appear under Vol 4 only because `publish/` build commits touched several volumes at once (Oct 8–25) are left out.*

## 0. What Volume 4 is

The fourth volume of the 1949–52 Kannada edition: **Maṇḍala 1, Sūktas 33–46** (the Third Adhyāya of the First Aṣṭaka), printed pp. 1–608 (the last page ends with the Sanskrit colophon and the Kannada closing sentences). Files in `vol4/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol4_English_Translation.md` | the English (11,604 lines, 2.13 MB; checked now) |
| `Rigveda_Samhita_Vol4_Kannada_Text.md` | the Kannada book from the supplied text, pages 2–608 (5 pages without a running head of their own are marked: 187, 227, 304, 326, 534; `review/kn_gaps.md`) |
| `html/rig_4_1.md`, `rig_4_2.md` | the user's supplied text: front matter and pp. 2–286, then pp. 287–608; 38 pictures in `html/figures/` |
| `contents_src/` | the user's scan of the original contents (3 pages, v–vii; page viii missing), the corrected Kannada transcription and English contents |
| `review/vol4_full.pdf`, `vol4_full_Kan.pdf` | English print review copy (920 pp.) and Kannada book (552 pp.) (`pdfinfo`, checked now) |
| `parts/`, `review/`, `archive/vol4/review/` | worker states v4a–d, w4a, w4b, wr; edit lists; the Ṛk 33 re-read ledger; repair log; glosses and refs lists; preface work |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. First translation from page scans | Oct 4 06:17 – 16:02 | all 14 sūktas, about 100 commits in one day |
| 2. First print build | Oct 5 | print PDF 872 pp. (HISTORY) |
| 3. Set-up of the numeral pass, re-read of Ṛk 33.1–33.6 | Oct 28 | better scan (7 parts, 701 PDF pages); first pages re-read in full |
| 4. Parallel pass | Oct 28–29 | workers v4a–d, then w4a, w4b and `wr`, scope "local corrections only" |
| 5. Pass closed, rebuilt | Oct 30 | `[?]` 2,136 → 151; PDF 920 pp. |
| 6. Glosses, names | Nov 17–18 | 82 `GLOSS` markers; names unified |
| 7. Supplied text, Kannada book | Nov 19, Nov 26 | whole volume supplied; Kannada Text by `kn_full.py` |
| 8. Contents, preface, Kannada PDF | Nov 28 | contents transcribed from the user's scan; preface by a direct request; Kannada book 552 pp. |

No Sonnet second pass against the supplied Kannada has been run for Vol 4 (T15: "Vols 2–4 not started"); the remark clean-up of M5a has not been applied to it either (no `removed_remarks.tsv`).

## 2. Chronology

### 2.1 Oct 4 — the first translation (from scans)

- **Source and method:** the old scan `Rig_Vol4.pdf` (printed page = PDF − 14), read as page images by the scan-period method (`docs/LEGACY_SCAN_WORKFLOW.md`; HISTORY: "Volume 4 (complete …) covered Suktas 33–46 (the Third Adhyaya)"). Lessons of Sūkta 33 recorded in HISTORY: the Pada-pāṭha is printed after the Saṃhitā on the next page, so a note on word-division waits until the Pada is viewed; never supply sūtra numbers from memory; the grammar tail is characterised, not transcribed; a helper strips only the final progress note when appending; Ṛgveda citations of the Special Topics are transcribed in three layers with a gloss "mine and tentative" and every reference numeral marked `[?]`.
- **Dated commits (git, 99 commits on Oct 4):** header and Sūkta 33 Ṛks 1–2 06:17 (`f57d58f4f`); Sūkta 33 Ṛk 14 06:37; Sūkta 34 close 09:34; Sūkta 35 Ṛk 10 10:39; Sūkta 36 Ṛks 17–20 11:00; Sūkta 38 Ṛk 12 14:27; Sūkta 40 14:48; Sūkta 42 Ṛk 8 15:10; Sūkta 44 Ṛk 10 15:30; Sūktas 33–45 complete 15:47; Sūkta 46 and "Volume 4 complete (pp. 600–608)" 16:00 (`f42e34b78`); docx 16:02 (`8e95997a1`). Each commit updated the progress note, the position in the old CLAUDE.md and the docx.
- **Weakness recorded later:** 2,136 `[?]` in the file when the numeral pass began (HANDOVER); the closing "Progress note" of the file still says "Volume 5 has not been started".

### 2.2 Oct 5 — first print build

All five volumes were built with the pilot toolchain on Oct 5 (`b91cd66d4`, 08:36): Vol 4 **872 pp.** and Vol 5 1,031 pp. (HISTORY) with `publish/build_vol45.py 4 full` and the cleaner `publish/vol45_clean.py`; Ṛk counts checked per sūkta "against the author's tallies" (the sūkta's printed counts). docx rebuilt Oct 5 03:49 and 16:10.

### 2.3 Oct 28 — set-up and the first full re-read

- **Set-up (Oct 28 04:20, `7171b79f3`):** folder `vol4/` (README, state, runbook, log, tools), set to the better scan in seven parts (701 PDF pages; 09:37 `1634d1eed`); page map: printed = PDF − 14 for PDF 15–101, **PDF 102 a pixel-identical duplicate of PDF 101** (`tools/pages.py` `DUP`). Extra runbook steps to reduce `[?]` (zoom workflow, glyph rule, cross-checks) were added at 05:22. A remote branch with old-scan work on PDF 1–22 was merged at 09:38 (`221ea1991`).
- **Rule of the day (user, Oct 28):** "No OCR for any reading": numbers and words come only from crops actually viewed; OCR may at most help locate a line (runbook).
- **Re-read of Ṛk 33.1–33.6 (pp. 2–33):** a full re-read found **10 unmarked errors** in Ṛks 33.1–33.2 (pp. 2–10; commit `af6c0ae27`, 14:31) and a ledger for Ṛk 33.1–33.4 was kept (`review/reread_33_ledger.tsv`, checked now: 17 rows — 7 Sanskrit words, 4 numerals, 2 false statements about the print, 1 translation, 1 Sanskrit citation, 1 false `[sic]` on a correctly spelled English word, 1 printed misprint not noted). Examples recorded: Ṛk 33.1 anuvāka range "33 to 37" → "31 to 35"; bhāṣya *gantum upāyam* → *gavānayanakṣamam upāyam* ("able to bring the cows"); *prāpnuvāma* → *prāpnavāma*; "exilarates [sic]" → "exhilarates" (the print is spelled correctly); a claimed check of Pāṇini 3-4-101 that the print does not support. Saṃhitā accents were done for Ṛk 33.1–33.6 with every mark read on a native-resolution crop (underline = anudātta, short stroke above = svarita) with `[accent ?]` at 33.1 and 33.2.

### 2.4 Oct 28–29 — the parallel pass

- **First run (Oct 28–29):** from Ṛk 33.7 the volume was split between **v4a** (pp. 33–175, done through Ṛk 34.9, p. 116), **v4b** (pp. 176–338, through 37.10, p. 281), **v4c** (pp. 339–492, through 40.7, p. 406) and **v4d** (pp. 493–608, through 46.1); all four were paused by the user on Oct 29 (about 04:40 UTC) and merged into `main` at their pause points (`6fcc3aa38`, `5b9a29ec7`, `289ef0190`, `a264aa97d`, 04:48–04:49). After the merge `[?]` stood at 976 (from 2,136).
- **Rules added on the way (user):** scope = local corrections only: numerals, `[?]`, clear misreadings, Saṃhitā accents, no re-transcription of the bhāṣya, no rewriting of Pratipadārtha/Bhāvārtha/Special Topics/grammar (Oct 29, `01838b1f3` made Vol 3 follow Vol 4); image budget: each page once at about 120 dpi, zoom only doubtful digits; later "view only lines with `[?]`, `[accent ?]` or a bare `?`, plus every Saṃhitā verse line" (short-session mode, template v2).
- **Second run (Oct 29):** **w4a** (Ṛk 34.10–end of Sūkta 35, then 37.11–end of Sūkta 38; about 116 pp.) and **w4b** (Ṛk 40.8–end of Sūkta 43, then 46.2–end; about 122 pp.) from new branches `claude/pass2-vol4-a` and `-b`; w4b finished at 15:34 ("range done", `668819a6d`); w4a's branch merged at 15:08 (`518e75f50`). `wr` cleaned bare-`?` references (7 lines in Vol 4). The pass notes per worker are `parts/v4a_state.md` … `w4b_state.md`, `wr_state.md`; the edit lists (`edits_v4a.txt` … `edits_wr.txt`) are in `archive/vol4/review/`.

### 2.5 Oct 30 — closed

`vol4_state.md` records "pass complete, merged into `main`" (`2ebb8d97d`): numerals, `[?]`, clear misreadings and Saṃhitā accents for printed pp. 1–608. **`[?]` 2,136 → 151; `[accent ?]` 103 left;** 139 lines with a bare `?` of which about 120 are ordinary English questions. Print PDF rebuilt with `build_vol45.py 4 full`: **920 pp.**, no dotted circles, no Ṛk-count mismatches, first-person residual 0 after five phrases were added to `publish/voice.py`; docx rebuilt (`bcbdb2423`, 15:54). Open items listed in the state file: numbers kept "as printed" (42.3 Pā. 8-2-89 for 5-2-89; 42.7 Pā. 6-1-137 for 6-1-173; 42.9 Pā. 7-4-101 for 6-4-101; 46.14 Uṇ. 1-157; 46.15 Paribhāṣā 92); Ṛk 33.6 sūtra 1-1-53 or 1-1-59; Ṛk 38.11 and 38.15 `U. Sū. 4-6-28`; Ṛk 43.1 `U. Sū. 2-169` (6 or 7); `[accent ?]` at 35.5, 35.7, 35.11, 40.8, 41.2, 41.7, 41.9, 46.4.

### 2.6 Nov 8–19 — records, glosses, names, supplied text

- Nov 8: scans purged from git history (originals held by the user); Nov 13: built files out of the folders, scan-period scripts moved to `archive/vol4/`.
- Nov 17–18: 33 + 49 = 82 labelled glosses replaced by `**GLOSS**` (`glosses_removed.tsv`; 31 labelled lines left in `glosses_left.tsv`); reference names unified (en deva 250, en latin 1,227, twin 255, `ba45a26b2`; `refs_applied.tsv` 1,735 lines, checked now).
- **Nov 19 (`181b48f8b`):** the user supplied the whole volume's text (file 1: front matter and pp. 2–286, heads Sūktas 33–37; file 2: pp. 287–608, ending "ಶುಭಂ ಭೂಯಾತ್ / ಮಂಗಳಂ"); 15 page numbers have no running head of their own; 38 pictures moved to `html/figures/`.

### 2.7 Nov 24–28 — preparation, Kannada book, front matter

- Nov 24: `docs/prompts/second_pass/VOL4.md` made; not run.
- **Nov 26 (`7a435b5ca`):** Kannada Text made by `tools/rv/kn_full.py` (pages 2–608, five pages marked as having no head of their own; reference names in it not yet unified). The all-volume clean-up run of the same morning (dry-run count of Nov 26 for Vol 4: 366 remark lines) was stopped at the user's word; the commit that undid it names Vols 2 and 3 only, and `vol4/review/` has no `removed_remarks.tsv`, so no remark removal is recorded for Vol 4.
- **Nov 28:** Pīṭhike translated by `en_front.py` with one direct Sonnet request (in 12,123 / out 3,378 tokens, $0.058, `review/preface_cost.md`); the contents were transcribed from the user's scan of the original (80 lines; 9 corrections of the machine text read on the scan, listed in `contents_src/NOTES.md`; scan page viii missing, so the end of Sūkta 45 and Sūkta 46 stand as supplied), the English contents written into the md (79 entries, 14 sūktas, pp. 1–573; `repair_log.md`), and the Kannada book built (**552 pp.**, `029b60e5f`).

## 3. Tooling, by purpose

| Purpose | Tools (where) | Used in |
|---|---|---|
| Reading scans, numerals | `view.py`, `crop.py`, `zoom.py`, `montage.py`, `pages.py`, `apply.py`, `qctx.py`, `hedge.py` (`archive/vol4/`, copied from Vol 3) | Oct 28–29 |
| Accents | `samcrop.py`, `accent.py`, `sam.py`; the shared reference text `refs/mandala/` | Oct 28–29 |
| Parallel pass | `docs/parallel_pass/` (HANDOVER, SHORT_SESSIONS, `audit.py`, worker templates) | Oct 28–29 |
| Print build | `publish/build_vol45.py`, `vol45_clean.py`, `voice.py` | Oct 5, Oct 30 |
| Clean-up, names | `gloss_marker.py`, `refs_apply.py` | Nov 17–18 |
| Supplied text | `html_pages.py`, `extract_figures.py`, `kn_full.py` | Nov 19–26 |
| Front matter | `en_front.py`, `make_contents_en.py`, `contents_to_md.py`, `publish/volbook.py`, `build_all.py` | Nov 28 |

## 4. Layers of review

| Layer | Who / what | Scope | Effect |
|---|---|---|---|
| 1 | translator's own care (Oct 4) | whole volume | draft, 2,136 `[?]` |
| 2 | full re-read of Ṛk 33.1–33.6 (Oct 28) | pp. 2–33 | 10 unmarked errors in pp. 2–10; ledger of 17 rows |
| 3 | parallel numeral/`[?]`/accent pass, 7 workers | pp. 33–608 | `[?]` 2,136 → 976 → 151 |
| 4 | contents compared line by line with the user's scan (Nov 28) | contents | 9 corrections |

Not done: a check against the supplied Kannada text; replacement of Saṃhitā accents from the reference; generic-remark removal; the user's numeral reading (the model read every crop itself in this pass).

## 5. The publication line

| Date | Build | Pages |
|---|---|---|
| Oct 5 | first print PDF | 872 |
| Oct 30 | after the pass, 0 dotted circles | 920 |
| Nov 28 | `build_all.py`: `[?]` 203, `[sic]` 127, 36 page headings of the original in the body, 423 "original p. N" | 920 |
| Nov 28 | Kannada book (the BUILD_STATUS row of 01:59 UTC says 539; rebuilt 08:56 with the contents) | 552 |

## 6. Where Vol 4 stands (Nov 29 2026)

Counts checked now in the md: `[?]` 140, `[sic]` 68, `GLOSS` 82, `NOTE` 0, `[accent ?]` 103. Open: the `[accent ?]` and the "as printed" numbers listed above; the old progress note's wrong "Volume 5 not started"; `GLOSS` markers (no final copy); page headings of the original still in the English PDF; the missing contents page viii.

## 7. Lessons from Vol 4

1. A full re-read of the first pages found unmarked errors the `[?]` marks could not show, and a false remark ("checked against the standard numbering", a `[sic]` that was not a misprint) is worse than a `[?]`.
2. OCR may locate, not read (user, Oct 28).
3. Narrow the pass scope before splitting it among workers (Oct 29).
4. Paused workers must leave a state file with the resume point (`parts/*_state.md`).

## 8. Sources used

Header list plus `vol4/parts/*`, `vol4/review/reread_33_ledger.tsv`, `preface_cost.md`, `kn_gaps.md`, `repair_log.md`, `contents_src/NOTES.md`; the git log of `vol4`, `archive/vol4`, `docs/parallel_pass` (hashes in the text).

*Caveats.* The first translation of Oct 4 is known from commit titles and times only. The "872 pp." Oct 5 figure is from HISTORY, not a measured build. `vol4_pass_log.md` begins with a note that the pass closed and then holds log lines from Vol 11's pass (copied template), so it was not used. The numbers of the Oct 28 ledger are from the TSV as it stands.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol4/`, `vol4/review/`, `archive/vol4/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol4/pubcfg.json` | 2026-11-28 | Kannada PDFs for all volumes: pubcfg_kan.py + kan_titles.tsv (19 kannada_only configs), build_all.py --kan, volbook: list of works from the Kannada te |
| `vol4/review/kn_full_notes.md` | 2026-11-26 | Kannada Text files for Vols 3, 4, 22 (partial), 25, 26 by tools/rv/kn_full.py |
