# Volume 25 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol25/STATUS.md`, `CONTINUE_PROMPT_HTML.md`, `parts/batch_costs.md`, `review/` (repair_log.md, CHECK_FOR_USER.md, the applied-readings tsv files, notes.tsv, qa_pages.txt), `docs/SCAN_PIPELINE.md`, `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol25/` (342 commits; counted now with `git log -- vol25 archive/vol25`; there is no `archive/vol25`). Times are those of the commits; the session clocks of different branches differ.*

## 0. What Volume 25 is

Part 25 of the 1949–52 Kannada edition: **Maṇḍala 8 Sūktas 68–103 and Maṇḍala 9 Sūktas 1–43** (Aṣṭaka 6, adhyāyas 5–8; 79 sūktas, 794 Ṛks by the Kannada headings). Printed pp. 1–878 (PDF page = printed + 12; front matter PDF pp. 1–12 = cover, title, portrait, preface, contents). Unlike Vols 23–24 this volume has **no machine-read text**: its Kannada text was made by agents reading page scans (`docs/SCAN_PIPELINE.md` was written from this volume and Vol 26 part 2). The Saṃhitā, Pada and Sāyaṇa-bhāṣya blocks were filled from the Wikisource index.

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol25_English_Translation.md` | the English (about 2.9 MB), pp. 1–878 plus preface |
| `Rigveda_Samhita_Vol25_Kannada_Text.md` | the Kannada book made by `batch.py` (also a whole-volume file by `kn_full.py`, Nov 26) |
| `html/rig_25.md` | the final source text (878 pages, Wikisource blocks filled, 0 `[?]` by grep now) |
| `work/scan_pages/` (890 page files), `scan_config.json` | the raw page transcriptions |
| `review/` | `repair_log.md`, `CHECK_FOR_USER.md`, `questions.tsv`, `reread_applied.tsv` (1,030 lines), `user_decisions_applied.tsv` (327), `wordfix_applied.tsv`, `heads_applied.tsv`, `votes_open*.tsv`, `ocr_numbers.tsv`, `notes.tsv` (353), accent reports, `qa_pages.txt`, `vol25_full_Kan.pdf` |
| `contents_src/`, `contents_en.json`, `pubcfg.json` | contents scan and data (Nov 28), publication settings |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Page-scan transcription | Nov 24 (about 10:49–23:41) | agents read PDF pp. 13–889 (877 pages) from half-page images, 6 pages per agent; 81 backup commits |
| 2. Assembly and Wikisource fill | Nov 25 | page files assembled; `ws_fill.py` filled Saṃhitā/Pada/bhāṣya blocks for 79 sūktas; last page (p. 878) added |
| 3. Repair of the 1,451 `[?]` marks | Nov 25–26 | OCR vote, crop readings by two independent readers, Wikisource word check, then the user's readings |
| 4. Set-up and translation by agents | Nov 26 09:04–18:44 | 50 batches of three windows (preface included) |
| 5. Finishing | Nov 27 | preface installed after the user's yes; merge to `main`; Kannada headings; accent report; QA page list |
| 6. Publication work | Nov 28 | Kannada review PDF (1,087 pp.), contents scan and English contents |

## 2. Chronology

### 2.1 Nov 24 — first reading of the scan

- Source: `Rig_Vol25.pdf` (scans in `vol25/scans/`, not kept in the repository now) plus a one-page tail file for printed p. 878 (the user's `Rig_Veda_Samhita_Part_25.pdf`). A pilot on pp. 322–333 (PDF numbers) came first (first backup commit Nov 24 10:49).
- Agents wrote the Kannada prose of every page, 6 pages per agent, from two half-page images; `[?]` was the only safeguard; the Sanskrit blocks were marked, not read. Committed as "scan transcription backup" up to PDF 889 (Nov 24 23:41: all pages).
- The **repair log of Nov 24** shows the quality of that pass as reported by the agents themselves: spellings normalised to the neighbour page (ಎಲ್ಲೈ→ಎಲೈ, ಸೋಮು→ಸೋಮ, by `sed` on pp. 826–831), head digits written by analogy (pp. 38/40/42, 736–740), batches that "skimmed rather than read" (PDF 442–447 re-read once, 472–498, 538–543, 850–855, 862–879), a page whose head showed 293 where the sequence had 298 (the print's misprint, kept), another with 339 for 338, PDF 586 a full-page picture. Some agent-read Sanskrit introductions (PDF 170, 635, 879) were replaced by bhāṣya markers.

### 2.2 Nov 25 — assembly, Wikisource fill, first questions

- `tools/rv/scan_assemble.py` assembled the page files into `html/rig_25.md` (PDF 13–889) with cover and title pictures; `tools/rv/ws_fill.py` filled the Saṃhitā, Pada and bhāṣya blocks from the Wikisource index (78 of 79 sūktas, then all 79 after eight partial sūktas were repaired; accent signs stripped). The last page (printed p. 878) was transcribed by the dispatcher and the duplicate colophon removed.
- `review/questions.tsv` (via `scan_questions.py`): **all 1,451 `[?]` as questions: 195 head digits, 358 numbers, 898 words**. A pilot re-read applied 1 certain answer; `scan_heads.py` settled 6 heads by their neighbours; Tesseract was a second reader of numbers and heads (`scan_ocr.py`, `ocr_numbers.tsv`); **128 number/head readings confirmed by the OCR vote** (user: "a-ok"); `scan_wordfix.py` settled words against Wikisource (69 words: 19 corrected, 50 confirmed). Front matter (PDF 1–12) transcribed by two agents; preface counts confirmed from the Wikisource index.

### 2.3 Nov 26 — crop readings, votes, the user's readings

- Enlarged strips of each doubtful line were cut (`scan_crops.py`) and read by independent readers, pass A and pass B for numbers, passes WA/WB for words; `scan_vote.py`: **298 numbers/heads settled** by the first reader, two crop readings and the OCR (59 open); **630 of 796 words** settled where two readings agreed (385 where the crop reader agreed first); then **359 `[?]` left (232 words, 103 numbers, 24 heads)**, 350 after the head titles, and 342 after 8 heads set from neighbours at the user's word (`head_anomalies.tsv`: 41 unmarked heads that disagree with their neighbours; 25 clear ones corrected).
- 05:55 the process was written down as **`docs/SCAN_PIPELINE.md`** and `tools/rv/scan_repair.py` (`init/status/step1/crops/vote/rebuild`): the lesson recorded is that the careless first pass cost "about 6 million tokens" of repair, several times what careful reading would have cost (LESSONS, SCAN_PIPELINE; the accuracy of the first pass was never measured). `CHECK_FOR_USER.md` listed the 350 doubtful places by page.
- Several marks were decided by the user: PDF p. 4 (portrait plate) ignored, the Vol 1 page used; preface count ೧೧೦೮ as printed; preface date 1953. Then the user's readings of the crops were applied in groups (PDF pp. 35–150: 16 marks; 153–173: 7; 174–187: 14; 189–261: 24; 267–345: 30; 346–757: about 145; p. 748; 14 late readings; the last readings PDF 758–890 at 16:20): **no `[?]` left in the text** (commit 21e0d0e50). `user_decisions_applied.tsv` has 327 lines. Some Maṇḍala digits and a sūkta number were corrected as scan-reading errors (Sūktas 71, 79, 8.74; logged).
- STATUS still carries an older line "321 `[?]` remain in the text (218 words, 101 numbers, 2 head digits)" next to "0 `[?]` in the source text"; the first is from before the last readings and is stale.

### 2.4 Nov 26 — translation by agents (09:04–18:44)

- 09:04 translation prepared (`batch.py new`, `volcfg.json` to the Vol 29 conventions, `CONTINUE_PROMPT_HTML.md`). The preface was translated by one agent (81,481 tokens; installed later). One shared-tool change at once: `batch.py check` for a scan-read volume (`"scan_read": true`) lets each `[?]` of `kn.md` be matched by its own **NOTE** instead of failing; `audit` equal-count rule relaxed the same way.
- **50 batches** (three windows each) from p. 1 to p. 878 (`parts/batch_costs.md`): first batch 154,517 tokens, typical 135–163k, last batch 110,893; **about 4.85 M agent tokens in all, 5.5–9.5k per printed page**. A first window stopped at the `[?]` gate (110,642 tokens) and was finished by the dispatcher. The translation ran while the user's readings were still being applied; the English took them in: 16 NOTEs resolved at 16:28 and the late readings merged.
- Shared tools fixed during the run (LESSONS): `html_to_kn.py` (an Anuvāda without a dash or heading word stays plain text; "xxv. NN" signatures are stray lines), `kn2deva` mapping ಁ (candrabindu), `scan_wordfix.py` deleting three characters after each word (found in Vol 26) and the `[?]` gate for scan volumes. Repairs by the dispatcher: Ṛk headings at p. 176; the Maṇḍala digit of Sūktas 71 and 79; sūkta 74. The colophon (Sāyaṇa's verse, "समाप्तं च षष्ठाष्टकम्", ॐ तत्सत्, the closing verse, शुभं भूयात्) is in the file as plain `⟦ ⟧` lines.
- The last window (pp. 876–878) was committed at 18:44; STATUS "Translation finished through printed p. 878"; `check_labels` 2,462 English = 2,462 Kannada blocks.

### 2.5 Nov 27–28

- Nov 27 08:37 the preface installed in the English file "user's yes"; 08:40 merged into `main` (branch `claude/wonderful-bardeen-h655ql`); 08:46 Kannada headings inserted (79 sūktas, 794 Ṛks, equal to the Wikisource index); 08:47 accent report with pages and the QA page list (`qa_pages.txt`: 12 stratified and 12 Special-Topics pages). No QA report (`qa_sample.md`) exists in `vol25/review/`, so the sample was listed but not run in the records.
- Nov 28: Kannada review PDF; contents scans of Vols 21–25 (`contents_src/`); English contents in the md (`4cf5b5878`, then placed after the Preface).

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Scan reading and assembly | agents with the Read tool on JPG strips, `scan_assemble.py`, `ws_fill.py`, `scan_pilot.py`, `scan_ocr.py` |
| Marks as questions and votes | `scan_questions.py`, `scan_reread.py` (plan/check/apply, stale-id guard), `scan_crops.py`, `scan_vote.py`, `scan_heads.py`, `scan_wordfix.py`, `scan_repair.py` (wrapper) |
| Translation | `batch.py next/done/audit/fix/check`, agent prompt, `batch_costs.md` |
| Checks | `check_labels.py`, `kn_headings.py`, `accent_volume.py`, `refs_apply.py` |
| Print | `publish/build_all.py --kan`, `contents_to_md.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Agent's own `[?]` | 877 pages | 1,451 marks (and unmarked errors reported in the repair log) |
| Tesseract OCR as second reader | numbers and heads | 128 readings confirmed |
| Wikisource word check | `[?]` words | 69 (and later more) settled |
| Two independent crop readers + vote | numbers 298, words 630 | applied only where readings agree |
| The user's readings of crops | the remaining about 340 | `[?]` to 0; 327 lines logged |
| Gates per window | 150 windows | `[?]`/NOTE conflict fixed in shared tools |

Not done: the QA sample (only the page list exists); the user's list of 337 NOTE marks (353 rows in `notes.tsv`, each a place where the print is damaged or disagrees with itself); a check of the unmarked scan errors that agents did not mark (the first pass's accuracy was never measured); the missing real p. 298 (the scan holds a duplicate of p. 293).

## 5. The publication line

Kannada review book only: `vol25/review/vol25_full_Kan.pdf`, **1,087 pages** (Nov 28; passes). No English print build; cover and title pictures are in `html/figures/` (`fig1_title.png`, `fig2_cover.png`), the portrait page is the Vol 1 page. Press and year unknown (T23).

## 6. Where Vol 25 stands (Nov 29 2026)

English complete (pp. 1–878 with preface), on `main`; 337 NOTE marks and a few GLOSS marks; 0 `[?]`; `votes_open.tsv` kept (60 lines). Open: printed p. 298 (a duplicate of p. 293 in the scan); the NOTE list; finishing checklist steps 2–9 as STATUS lists them (refs_fix, QA by a different model, front matter and English PDF, review lists, metrics, retrospective) — the Nov 27 commits cover part; stale STATUS lines noted above.

## 7. Lessons specific to Vol 25

1. A careless first pass over scans multiplies the cost: about 6 M tokens to settle the marks, against 4.85 M for the whole translation.
2. Do not trust normalised spellings or inferred head digits; copy letters as printed, mark every doubt.
3. Two readings that agree are strong, not proof; digits stay the weak point; use independent sources (index counts, contents pages).
4. A `[?]` gate must fit the NOTE style for scan-read volumes (`scan_read`).
5. `kn2deva` must cover ಁ.

## 8. Sources used

`vol25/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/CHECK_FOR_USER.md`, `review/*applied.tsv`, `docs/SCAN_PIPELINE.md`, `docs/LESSONS.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`, git log of `vol25/` (including the 81 "scan transcription backup" commits).

*Caveats.* The scan PDF and the page images are not in the repository; the number of transcription agents and their tokens are not recorded for Nov 24 (only the "about 6 M" repair figure from LESSONS); the clock times of Nov 24 and Nov 26 commits come from different sessions; the time of the user's readings is known only from the commits applying them.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol25/`, `vol25/review/`, `archive/vol25/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol25/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol25/review/accent_report_cumulative.tsv` | 2026-11-26 | Vol 25: printed pp. 1-6 |
| `vol25/review/accent_report_pages.tsv` | 2026-11-27 | Vol 25 finishing: accent report with pages, QA page list |
| `vol25/review/crops_read/` | 2026-11-26 | Vol 25: words settled by two crop readings (630 of 796); ** markup removed; text rebuilt. 359 [?] left (232 words, 103 numbers, 24 heads) |
| `vol25/review/doubts.tsv` | 2026-11-26 | Vol 25: printed pp. 19-24 |
| `vol25/review/kn_full_notes.md` | 2026-11-26 | Kannada Text files for Vols 3, 4, 22 (partial), 25, 26 by tools/rv/kn_full.py |
| `vol25/review/kn_gaps.md` | 2026-11-26 | Kannada Text files for Vols 3, 4, 22 (partial), 25, 26 by tools/rv/kn_full.py |
| `vol25/review/preface_en.md` | 2026-11-26 | Vol 25: preface translated (vol25/review/preface_en.md; not yet installed into the English file) |
| `vol25/review/preface_kn.md` | 2026-11-25 | Vol 25: front matter (PDF pp. 1-12: cover, title, portrait, preface, contents) transcribed and assembled; scan_assemble --body-from |
| `vol25/review/votes_open_words.tsv` | 2026-11-26 | Vol 25: words settled by two crop readings (630 of 796); ** markup removed; text rebuilt. 359 [?] left (232 words, 103 numbers, 24 heads) |
| `vol25/review/word_queue.json` | 2026-11-26 | Vol 25: 385 doubtful words cleared where the crop reader agreed (reread_applied.tsv); word second-pass queue; scan_vote --words, scan_crops --ids |
| `vol25/review/ws_fill_log.tsv` | 2026-11-25 | Vol 25: tools/rv/ws_fill.py fills the Saṃhitā, Pada and bhāṣya blocks from the Wikisource index (78 of 79 sūktas; vol25/html/rig_25.filled.md, ws_fill |
| `vol25/review/ws_fill_log_rig_25.tsv` | 2026-11-25 | Vol 25: tools/rv/ws_fill.py fills the Saṃhitā, Pada and bhāṣya blocks from the Wikisource index (78 of 79 sūktas; vol25/html/rig_25.filled.md, ws_fill |
