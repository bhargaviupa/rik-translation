# Volume 26 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol26/STATUS.md`, `vol26/review/repair_log.md`, `vol26/parts/batch_costs.md`, `vol26/html/_layout.json`, `vol26/scan_config.json`, `docs/SCAN_PIPELINE.md`, `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol26/` (245 commits, Nov 25–28 2026; `git log --reverse` run for this report). Dates and counts are those of the records; where a record is missing it says so. Only the file sizes and the `**NOTE**` line count (section 6) were measured again for this report.*

## 0. What Volume 26 is

Part 26 of the 1949–52 Kannada edition (Aṣṭaka 7, adhyāyas 1–4): **Maṇḍala 9, Sūktas 44–100**, preceded by the editor's introduction to the maṇḍala on Soma (printed pp. 1–98). Printed pp. 1–894; the text ends with Ṛk 9 of 9.100, the colophon of the fourth adhyāya and "ಶುಭಂ ಭೂಯಾತ್". Unlike Vols 27–30, the source is **mixed**: machine-read text for pp. 1–808 and a **scan transcription for pp. 810–894** (85 pages). Files in `vol26/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol26_English_Translation.md` | the English (3,063,131 bytes, checked now); ends `Done through printed p. 894` |
| `Rigveda_Samhita_Vol26_Kannada_Text.md` | the Kannada book (3,323,499 bytes) |
| `html/rig_26.md`, `html/rig_26.machine_read.md`, `html/_layout.json`, `html/figures/` | the final source, the original machine-read form, the page layout record, 105 pictures |
| `scan_config.json`, `work/scan_pages/` (85 page files) | the scan-reading set-up for pp. 810–894 |
| `review/` | `notes.tsv` (962 rows), `repair_log.md`, scan-repair lists (`votes_open*.tsv`, `ocr_numbers.tsv`, `wordfix_applied.tsv`, `heads_applied.tsv`, `settled_applied.tsv`), `decided_by_default.tsv`, `kn_misprints.tsv`, `abbreviation_guesses.tsv`, `number_questions.tsv`, accent reports, `vol26_full_Kan.pdf` |
| `contents.json`, `contents_en.json`, `frontmatter_en.json`, `pubcfg.json` | front-matter and print settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Source made | Nov 25 03:59–05:36 | pp. 810–894 read from the scan (85 pages) and joined to the user's machine-read pp. 1–808 as `rig_26.md`; Wikisource blocks filled in |
| 2. Preparation for the agent route | Nov 25 05:49–05:58 | Sanskrit blocks of pp. 99–808 replaced from Wikisource; `volcfg`, STATUS, cost log |
| 3. Translation by agents | Nov 25 06:00 – Nov 26 13:37 | 49 batches, 146 windows, printed pp. 1–894 |
| 4. Scan part settled (in parallel, on `main`) | Nov 25 13:41 – Nov 26 06:44 | the doubtful readings of pp. 810–894 settled by OCR, crops, two readers and the user |
| 5. Merge and repair | Nov 26 15:51 – 16:24 | the settled readings carried into the volume files; preface installed; user's decisions applied |
| 6. NOTE questions settled | Nov 27 08:19–08:40 | 962 `notes.tsv` rows decided; word meanings corrected against the Pada; reference names unified |
| 7. Kannada book and contents | Nov 28 | Kannada review PDF (948 pp.); English contents written into the md |

## 2. Chronology

### 2.1 Nov 25 — making the source (a scan-based tail)

- **Inputs** (`vol26/html/_layout.json`, `STATUS.md`): the user's machine-read files for pp. 1–377 (`rig_26_1.md`) and 378–808 (`rig_26_2.md`); for the last 85 printed pages (810–894) no machine-read text existed, so they were **transcribed from the scan PDF** (`vol26/scans/Rig_Vol26_part2.pdf`, PDF pages 1001–1085, offset 191; `scan_config.json`).
- **03:59–04:24** (commits `0c679c01a` … `0ad9f5f3d`): the scan transcription was built in backup commits of 12–13 pages each, then "all 85 pages transcribed and assembled" into `rig_26_part2.md`. The transcription carried `[?]` marks wherever the reader was in doubt (132 lines of `rig_26.md` in the end).
- **04:51** (`be7ae967e`): `tools/rv/ws_fill.py` filled the Saṃhitā, Pada and Sāyaṇa blocks of those pages from the Wikisource index (`review/ws_fill_log*.tsv`).
- **05:36** (`ad5549eb5`): the final source `vol26/html/rig_26.md` (machine-read pp. 1–808 + scan part pp. 810–894), the layout file and 105 pictures extracted (two of them the title page and cover).
- **05:49** (`da734cc29`): the Saṃhitā/Pada/Sāyaṇa blocks of pp. 99–808 replaced from Wikisource, by the tool `blocks_to_markers` (list `review/blocks_to_markers.tsv`); Sūktas 9.90, 9.91, 9.96 and 9.97 keep the machine-read blocks; pp. 1–98 keep the Sanskrit as the machine read it. **05:58**: the volume prepared for the agent route (`volcfg.json` "as Vol 21", STATUS, cost log).
- **Gaps of the source recorded:** 20 printed pages without text (list in `review/kn_gaps.md`); 21 pages without a running head (STATUS lists them). Two heads were renumbered wrongly by the offset rule (lines 2465 and 6816), so the English headings "Printed p. 42/45" and "154/157" each hold two printed pages with a break one page off; put right later inside three windows by `batch.py fix`.

### 2.2 Nov 25 06:00 – Nov 26 13:37 — translation by Sonnet agents

- **Route:** no Batch API ("the user has little API credit", `docs/prompts/VOL26_AGENT_PROMPT.md`): the dispatcher started one fresh Sonnet agent per batch of three windows of six pages (`tools/rv/batch.py next/done`), as for Vols 20, 21, 24, 29. **49 agent batches, 146 windows** (146 window commits "Vol 26: printed pp. …" counted in git).
- **Pace:** window commits begin Nov 25 06:00 (pp. 1–6) and stop for the day at 13:44 (pp. 69–75: 15 commits); the run continued Nov 26 from 06:28 (pp. 76–81) to 13:37 (pp. 892–894). Per-batch tokens are in `parts/batch_costs.md` (e.g. 192,257 for pp. 1–18, 126,801 for the last two windows); STATUS gives **8,495,998 agent tokens in all, about 9.5k a page**. Batch 16 may be counted twice (a resumed agent's two notices); batch 39 was started twice because the first agent was refused by a subscription error before doing anything.
- **Stage checks** every ten batches; one hand repair before batch 7 (a remark in w0100 removed).
- **Problems met and how settled** (STATUS "Status", `repair_log.md`, `docs/LESSONS.md` Vol 26 lessons):
  - w0100: the Kannada candrabindu `ಁ` (U+0C81) in a Wikisource-filled Saṃhitā block stopped the gate; `publish/tools/translit/kannada_to_deva.py` now starts its range at U+0C81 (one line).
  - w0107 (pp. 107–112): an agent wrote the Saṃhitā/Pada form for Pratipadārtha lemmas that the print gives damaged; later found by comparison with the printed form: **12 lemmas** restored (5 damaged ones with a NOTE).
  - w0725 (Sūkta 96 Ṛk 16–17): after a VERIFY FAIL the agent itself removed 12 stray Ṛk headings and labels and committed (`6b0cd3563`, against its instructions; the dispatcher checked the diff: no text lost).
  - w0806: the scan part's own `[?]` counted as open doubts by the gate; `batch.py` got `"doubt_check": "kn_only"` in `volcfg.json`; one agent removed the mark of one word to pass, restored by the dispatcher.
  - An instruction of batches 4–16 not to remove `[figure: …]` lines was wrong (it stopped batch 16 at an ornament on p. 279) and was withdrawn.
  - pp. 810–894: the agents translated the **older reading** of the scan, because the doubt marks were being settled on `main` while the run went on (section 2.3).

### 2.3 Nov 25 13:41 – Nov 26 06:44 — settling the scan part (other session, on `main`)

Following `docs/SCAN_PIPELINE.md` (made from Vol 25 and this volume's part 2; first commit of the tool `47956f5a6`, Nov 26 05:55): `scan_wordfix.py` (words with `[?]` settled by the Wikisource words of the page's sūkta ±1: 7 settled), `scan_heads.py` (6 running heads settled from their neighbours; 4 left), OCR second reading with crops and a vote (20 numbers/heads confirmed, 20 words by a second word pass; 39 `[?]` left on Nov 26 02:49), then the user's own readings of the page images (20 marks settled Nov 26 06:08; p1012, p1033, p1035 and p1045 read by the user; p1071 last). **0 `[?]` left on Nov 26 06:44** (`8a774e994`). A lesson recorded: where the print is damaged the OCR is garbled too (50 of 102 marks could not be found by crops) and one reading is not enough for a digit.

### 2.4 Nov 26 15:51 – 16:24 — carrying the settled readings into the translation

The run had read the source before the settling. A dispatcher session merged `main` into the branch (`64c88ff80`) and, "repair by script" at the user's word, carried the settled readings into the volume files: Kannada file 187 replacements by unique context; English 17 values corrected (2 printed-English words, 10 references, 5 Pratipadārtha lemmas); `notes.tsv` decision column filled for 152 of 210 questions of these pages (`review/settled_applied.tsv`). Found on the way: **`tools/rv/scan_wordfix.py` had deleted the three characters after every word it settled**; in this volume 7 places of the source (restored, `data/source_fixes.tsv`); Vol 25 had 69 such words (not repaired in this session). Also on Nov 26: the user's decisions applied (heading `Sūkta 22` → `Sūkta 72` on p. 430, a damaged head line; p. 884 word `ವಸತೀವರಿ…`); the **preface** (source lines 1–542) translated by one Sonnet agent and installed before p. 1 by `api_front.py --rebuild/--install` (18 NOTE, 5 GLOSS rows added, no API call).

### 2.5 Nov 27 — NOTE questions settled without the user

User's word (Nov 27): "most of NOTE can be addressed by you". All **962 rows** of `review/notes.tsv` now carry a decision (commits `e3aabc693`, `cafebe6e8`, `af6a0266e`, `abd962bda`): 153 by the user's readings/decisions of Nov 26; **154 word-meaning entries** corrected against the Pada by `pratipada_apply.py` (103 by the tool as it was, 51 after it learnt the commentary's spelling) and then **200 more** to the Saṃhitā/Pada form (user's rule) — in source, Kannada and English; 27 printed-English words; 72 reference names by the user's list (`refs_applied.tsv`); 10 varga numbers closed; **358 closed by the default rule** (English kept; `decided_by_default.tsv`, `kn_misprints.tsv`). For the user: `abbreviation_guesses.tsv` (54 places: 22 settled by the list, 29 best guesses, 3 open) and `number_questions.tsv` (42 reference numbers that look wrong; none changed).

### 2.6 Nov 28 — Kannada book and contents

`pubcfg_kan.py` and `build_all.py --kan` built Kannada review PDFs for all volumes (Nov 28 01:37–02:10); the Kannada book of Vol 26 got its printed contents page (`16aa3b63f`, 06:26). Later the same day the English contents (132 entries, 54 sūktas, pp. 1–885) were written into the md as the standard "Table of Contents" section after the Preface (repair-log lines of Nov 28). `english_md`/`frontmatter_en.json` for Vol 26 were set (`140015e18`).

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Source and layout | `html_pages.py` (873 pages for printed 1–894), `extract_figures.py`, `ws_fill.py` and `blocks_to_markers` (Wikisource blocks) |
| Scan part (pp. 810–894) | `scan_repair.py` (`step1`, `crops`, `vote`, `rebuild`), `scan_ocr`, `scan_crops`, `scan_wordfix.py`, `scan_heads.py` |
| Translation loop | `batch.py next/done/fix/audit`, `check_labels.py`, `docs/prompts/VOL26_AGENT_PROMPT.md` |
| Word-meaning check | `pratipada_check.py`, `pratipada_apply.py` (rows in `data/source_fixes.tsv`: 103 + 52 words on Nov 27) |
| NOTE settling | `notes_resolve.py` (664 rows by default, 93 to `kn_misprints.tsv`, 571 to `decided_by_default.tsv`) |
| References | `refs_apply.py` with `rv/references.tsv` (en 13/35 and kn 37 places on Nov 27, per `repair_log.md`) |
| Print | `volbook.py`, `pubcfg_kan.py`, `build_all.py`, `contents_to_md.py` |

## 4. Layers of review

| Layer | Who / what | Effect |
|---|---|---|
| 1. Gates of `batch.py done` | script, every window | VERIFIED before commit |
| 2. Scan reading of pp. 810–894 | agent readers, OCR, two-reader vote | 132 `[?]` settled to 0 |
| 3. The user's readings | page images, Nov 26 | 20 marks, 4 pages of references |
| 4. Word-meaning corrections | `pratipada_apply.py` against Pada | 154 + 200 entries |
| 5. NOTE decisions | user's rules + default rule | 962 rows decided |
| 6. Reference names | `refs_apply.py` | by the one list |

**Not done:** no QA sample by Opus agents (other volumes have them; `review/` holds none for Vol 26); no second reading of pp. 810–894 after the translation (STATUS open item 3).

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 28 06:30 | `vol26_full_Kan.pdf` (Kannada review book, `publish/BUILD_STATUS.md`) | 948 |
| — | English review PDF | not built (no English row of Vol 26 in `BUILD_STATUS.md`) |

Press and year of the title page are missing (PUBLICATION_TODO T23 lists Vol 26).

## 6. Where Vol 26 stands, and what is open (Nov 29 2026)

- Translation complete to p. 894; the English file carries 909 lines with `**NOTE**` (checked now; STATUS gave 939 NOTE and 151 GLOSS before the Nov 27 settling).
- Open (STATUS): Ṛk 5 of Sūkta 78 doubled (p. 496, a Wikisource bhāṣya ending with the first line of the next Ṛk); **Sūktas 90–91, pp. 644–650** — the supplied text lacks Ṛk 4's Bhāvārtha and English and all of Ṛk 5 (p. 645), so Ṛk 6 of Sūkta 90 stands under the heading of Sūkta 91; one lemma glued to its meaning in w0594 (batch 33 may have done it for others); the NOTE on the Pratipadārtha word `ಅಸದಃ` (w0206, Sūkta 62 Ṛk 7) is worded wrongly; four quotations on pp. 814–850 still lack a word that carried a `[?]`; Vol 25 is still not repaired for the `scan_wordfix` fault.
- Not done: finishing checklist (HANDBOOK §11), English review PDF, front matter beyond the preface.

## 7. Lessons specific to the volume

1. A long run on its own branch must merge `main` at every stage check, not only at the start (the scan part was settled meanwhile; the repair cost an hour of dispatcher work).
2. A tool that edits text by offsets can silently delete characters (`scan_wordfix.py`, three characters after each word); check any bulk edit by a diff of the characters.
3. Where the print is damaged, OCR and crops fail together; page-level reading and a second reader are needed for digits.
4. The agent route cost about 9.5k tokens a page here, the same as Vol 29 (about 10k).

## 8. Sources used

`vol26/STATUS.md`, `repair_log.md`, `parts/batch_costs.md`, `html/_layout.json`, `scan_config.json`, `review/*.tsv`; `docs/SCAN_PIPELINE.md`, `docs/LESSONS.md` (Vol 26 lessons, lines 178, 214–219, 228), `PUBLICATION_TODO.md` (T23, T24, Nov 26 entry), `publish/BUILD_STATUS.md`; git log of `vol26/`.

*Caveats.* Commit times are those of the repository and may differ from wall-clock work (the first agent batch and the scan reading overlap in time). Costs of the scan reading (readers' tokens) are not recorded in the volume. The user's decisions are quoted from the repair log and STATUS. Page counts of the PDF are from `BUILD_STATUS.md`, not re-measured.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol26/`, `vol26/review/`, `archive/vol26/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol26/CONTINUE_PROMPT_HTML.md` | 2026-11-26 | Vol 26: cost of batch 16; the agent prompt as vol26/CONTINUE_PROMPT_HTML.md |
| `vol26/review/CHECK_FOR_USER.md` | 2026-11-26 | Vol 26 part 2: 6 references cleared (user: ok); review/CHECK_FOR_USER.md with images for the 12 marks left (p1012, p1033, p1035, p1045, p1071 word) |
| `vol26/review/accent_flags.tsv` | 2026-11-26 | Vol 26: printed pp. 644-651 |
| `vol26/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol26/review/accent_report_cumulative.tsv` | 2026-11-25 | Vol 26: printed pp. 1-6 |
| `vol26/review/check_images/` | 2026-11-26 | Vol 26 part 2: 6 references cleared (user: ok); review/CHECK_FOR_USER.md with images for the 12 marks left (p1012, p1033, p1035, p1045, p1071 word) |
| `vol26/review/crops_read/` | 2026-11-26 | Vol 26 part 2: numbers/heads/words settled by agreement of readers; 39 [?] left (20 words, 18 numbers, 1 head); text and filled file rebuilt |
| `vol26/review/kn_full_notes.md` | 2026-11-26 | Kannada Text files for Vols 3, 4, 22 (partial), 25, 26 by tools/rv/kn_full.py |
| `vol26/review/pratipada_check_source.tsv` | 2026-11-27 | Vol 26: NOTE questions settled (154 word-meaning corrections against the Pada, 30 printed-English words, the rest by the default rule); pratipada_appl |
| `vol26/review/reread/` | 2026-11-26 | Vol 26 part 2: numbers/heads/words settled by agreement of readers; 39 [?] left (20 words, 18 numbers, 1 head); text and filled file rebuilt |
| `vol26/review/reread_applied.tsv` | 2026-11-26 | Vol 26 part 2: OCR second reading; 20 numbers/heads confirmed; questions.tsv |
| `vol26/review/user_decisions_applied.tsv` | 2026-11-26 | Vol 26 part 2: 20 marks settled by the user's decisions; 18 [?] left (17 references, 1 mark) |
| `vol26/review/votes_open_words.tsv` | 2026-11-26 | Vol 26 part 2: votes applied (33 numbers/heads, 44 words); page-level jobs for the rest |
| `vol26/review/ws_fill_log_rig_26.tsv` | 2026-11-25 | Vol 26 part 2: Saṃhitā, Pada and Sāyaṇa-bhāṣya blocks filled from the Wikisource index (vol26/html/rig_26_part2.filled.md); ws_fill.py: --start, parti |
| `vol26/review/ws_fill_log_rig_26_part2_final.tsv` | 2026-11-25 | Vol 26 part 2: Saṃhitā, Pada and Sāyaṇa-bhāṣya blocks filled from the Wikisource index (vol26/html/rig_26_part2.filled.md); ws_fill.py: --start, parti |
