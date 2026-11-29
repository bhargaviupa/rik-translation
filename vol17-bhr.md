# Volume 17 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol17/` (STATUS.md, volcfg.json, parts/batch_costs.md and bhashya_costs.md, review/ with repair_log.md, structure_report.md, import_report.md, notes.tsv and the decision lists, data/), `docs/LESSONS.md` (items 42–54, 62), `docs/ERROR_KINDS.md`, `docs/REQUIREMENTS.md` (L row, K, U10), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md` and the git history of `vol17` (`git log` run now: 266 commits touching the folder, 168 of them window commits "printed pp."). "Checked now" marks what was measured again today. Where a record is missing it says so.*

## 0. What Volume 17 is

Maṇḍala 3 Sūktas 40–62 (to the end of Maṇḍala 3; 222 Ṛks) and Maṇḍala 4 Sūktas 1–18 (219 Ṛks), Third Aṣṭaka, Adhyāyas 3–5, of the 1949–52 Kannada edition of the Ṛgveda-saṃhitā with Sāyaṇa's bhāṣya and H. P. Venkata Rao's Kannada commentary; printed pp. 1–1007 (closing lines on p. 1007), plus the volume's Pīṭhike (preface). 41 sūktas, 441 Ṛks. It is the **pilot of the Batch API route** and the first volume in the "NOTE" form (no translator remarks in the English), and so the model volume for the release standard (REQUIREMENTS H: "pilot volume").

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol17_English_Translation.md` | English, about 3.91 MB, 35,341 lines (checked now) |
| `Rigveda_Samhita_Vol17_Kannada_Text.md` | the Kannada book by script, about 4.36 MB |
| `html/rig_17.md` | supplied text: `rig_17_1.md` (front matter + pp. 1–326), `rig_17_2.md` (327–676), `rig_17_3.md` (677–1007) merged; 93 pictures in `html/figures/` |
| `data/` | `source_fixes.tsv`, `import_fixes.json`, `decisions.tsv` (134 lines), `verse_decisions.tsv`, `units.jsonl`, `board_en.json`, `contents_en.tsv` |
| `review/` | `notes.tsv` (474 lines; one per `**NOTE**`), `inline_readings.tsv` (136), accent reports, reference lists, structure/import reports, review PDFs, bhāṣya reader sample |
| `bhashya_en/` | English of the bhāṣya of Sūkta 3.40 (2 files) |
| `parts/` | `batch_costs.md` (265 lines), `bhashya_costs.md` |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Tool and rules | Nov 11 03:11–04:36 | `api_batch.py`, NOTE convention, new layout, supplied text merged |
| 2. Pilot and translation by Batch API | Nov 11 04:49–08:44 | 163 windows of about 6 pages, $20.14 in all |
| 3. Structure repair and first PDFs | Nov 11 08:44–09:43 | 441 Ṛk headings checked; review PDFs 1,645 / 1,218 pp. |
| 4. Label check | Nov 12 | blocks under wrong labels (p. 856) |
| 5. New structure step ("Phase A") | Nov 13 | units, verse differences settled by the reference, user's decisions |
| 6. Editor's decisions and references | Nov 14–18 | 88 questions, 21 abbreviation forms, 96 reference forms |
| 7. Bhāṣya reader sample | Nov 18–19 | Sūkta 3.40 |
| 8. Shared passes and front matter | Nov 21–28 | pictures sheet, own preface, contents from the user's scan, p. ii |

## 2. Chronology

### 2.1 Nov 11 — tool, conventions, supplied text

- **03:11:** scaffold and `tools/rv/api_batch.py` (windows through the Message Batches API: `plan` is free, `submit` spends money; `status`; `collect` writes each window's `en.md`, logs real cost, runs the gates and commits in page order). Model `claude-sonnet-5-5`, effort medium, 6-page windows, API key `RIK_API_KEY`, budget $66 (STATUS).
- **03:33:** the user's three files merged losslessly (`merge_md.py`; 915 page splits identical); 93 pictures extracted; `<!-- page 1 -->` inserted before the opening "ॐ"; the splitter finds 976 of 1,007 printed pages.
- **03:42–04:36 — conventions decided by the user (LESSONS 42–45):** no translator remarks (the Vol 12 reading showed 1,918 "as supplied" remarks); one mark `**NOTE**` where the editor must decide, the question listed in `review/notes.tsv`; no Kannada script in the English; Pratipadārtha one word per line; the Sāyaṇa-bhāṣya block in Devanagari only, followed by an English Gist covering most of the block; the **grammar section rendered from the Kannada into Sanskrit** (Devanagari, one word per line; composed by the translator, no gate can check it); the heading of the edition's printed English set to "English translation (H. H. Wilson)" (to be confirmed).

### 2.2 Nov 11 04:49–08:44 — the Batch API run

- **Pilot (04:49):** pp. 1–32, 5 windows, **$0.36** (about $0.011 a page); three of five needed a small repair before the gates passed (LESSONS 46). A transliteration bug of `add_iast.py` (a label line after a block taken for an existing transliteration) surfaced in these pages; the pilot pages were reset and rebuilt at 04:57 (no new API call).
- **Stage pp. 33–280 (05:51–06:22):** **$7.73 against about $3 planned**: 33 of 40 windows failed a gate once and each retry was a full-price request (LESSONS 50). The user then ruled out retries (LESSONS 51: "retrying a whole window to fix one line is the wrong mechanism"); of the first $17.72, $8.71 had gone on retries. The tool was changed to repair by script: retyped quotations (logged), forgiving quotation markers in `convert.py`, stray Kannada words wrapped, unmatched quotations kept as transliteration only, `soften`, `autofix_inline`, `latin_fallback`.
- **Preface (07:10):** the volume's Pīṭhike (roman pp. to viii) translated and placed before p. 1 in both files (`api_front.py`, $0.12).
- **Stages pp. 281–529 ($5.83), 530–773 ($3.68):** committed 07:27–08:10; "a window is sent once" adopted at 08:10 (Nov 11: "too many retries").
- **Last stage pp. 774–1007 ($2.42):** 38 windows sent once, no retries, **about $0.010 a page**. Total **$20.14**, of which $8.71 retries (STATUS). Windows listed in `parts/batch_costs.md` with token counts per request (for example w0001 pp. 1–6 $0.113; w0132 pp. 132–137 $0.144, the dearest of those read).
- **Repairs recorded:** 135 inline quotations settled by script (`review/inline_readings.tsv`, 136 lines checked now); `## Sūkta 52` heading found twice, `## Maṇḍala 4` heading missing, four stray `[figure:]` lines removed after looking at the pictures (windows w0807, w0832, w0954).
- **08:44 — structure repair:** 441 Saṃhitā labels in the Kannada file = 441 Saṃhitā sub-headings = 441 `#### Ṛk N` headings in the English, numbered 1…n without a gap in each of the 41 sūktas. Reached by `batch.py rkheads`: 57 headings the model had left out put in (the repair log says 63 put in, 4 moved), 6 set to the right level, 5 given or corrected a number, 16 repeated headings marked "(continued)", and verses 3.55.19–21 (pp. 313–317) split from one unlabelled quotation into the normal layout. Only headings changed. Window gates had passed on all 163 windows while these faults were present (LESSONS 53–54: whole-volume structure check needed; `audit` now fails on such faults).
- **09:40–09:43:** Kannada headings added (`kn_headings.py`: 41 sūkta, 441 Ṛk headings); review PDFs built with `publish/volbook.py 17`: English **1,645 pages**, Kannada **1,218 pages**, no cover/portraits yet.

### 2.3 Nov 12–14 — structure checks, new structure step, the editor's decisions

- **Nov 12:** `tools/rv/check_labels.py` (new) found three blocks under wrong labels at the start of Sūkta 8 (p. 856); repaired by hand, check reports 0 (LESSONS 62).
- **Nov 13 (commits co-authored by a different model, "Fable 5.2"):** "Phase A of the design" — `python3 -m rv structure|import|print` (`rv/structure.py`, `importer.py`, `printer.py`): the supplied text cut into units (2,946 units in the structure report; 3,390 pieces after import), every one of the 10,967 English paragraphs placed once (`review/import_report.md`: 188 paragraphs not placed and 188 placed more than once in that report, the cause listed there; the Sanskrit of the English file proved equal to the source in 1,316 units, differing in 4), the print made from the units. **Verse differences:** the reference text (`refs/mandala/`) is taken as the correct verse (the user, after checking six differing places against the printed book): Kannada verses corrected from the reference in 374 words in 257 verses (`review/kannada_verse_corrections.tsv`, 375 lines checked now); differences settled by script when the edition's own Pada-pāṭha or word meanings have the reference form (237 settled, 156 open at one point, then all by the rule); editor's decisions kept in `data/verse_decisions.tsv` and applied at every run; stray lines removed (42) and kept only as a record. Faults of the supplied text found by the structure step (labels misread "Bhāvārtha", misplaced passages, duplicate grammar lists, word meanings of 4.17.7 missing) were repaired as data (`data/source_fixes.tsv`, `import_fixes.json`), not in the old files.
- **Nov 14:** list of abbreviations needing the editor's decision (58 forms, 120 places); the user's first 66 answers recorded (`data/decisions.tsv`); the editor's decisions carried out (**88 questions, 47 paragraphs**, 21 abbreviation forms in 79 places) by agents applying packets.

### 2.4 Nov 17–19 — references, bhāṣya reader

- **Nov 17–18:** the user's reading of reference abbreviations recorded one by one in about 30 small commits (e.g. "ಭಾ. ಉ." read as Chā. U.; "Ya Saṃ." = Yajurveda-saṃhitā; "Agni./Uṣas./Rodasī./Night." are deity names, not references); proposals for the remaining forms with evidence; **all high-confidence suggestions approved (96 forms); 52 Latin forms added to `rv/references.tsv` as decided mistakes**; Vol 17 re-imported; `refs_apply.py` uniform names (en deva 59, en latin 89, kn kannada 120).
- **Nov 18:** Sūkta 40 rendered into English as the pilot of the Sāyaṇa-bhāṣya reader (`publish/bhashya_book.py`; first a Sonnet draft, then a "Fable" agent, 109,163 tokens, 3 NOTE, 27 readings; citations trimmed Nov 19). The run for the other sūktas was stopped as the user asked (3 am IST Nov 19); Vols 11 and 16 were done instead.

### 2.5 Nov 21–28 — shared passes

- Nov 21: contact sheet of the 93 pictures (`figures_sheet.py`). Nov 24: word-meaning check (`review/pratipada_check_source.tsv`, 824 lines checked now). Nov 26: reference unification (en latin 15, kn kannada 19).
- Nov 28: own-preface skeleton; contents from the user's scan (Kannada transcription 299 blocks, English contents; 287 entries, 41 sūktas, pp. 1–1006 written into the md); **page ii of the Pīṭhike**, missing in the supplied text, added from the user's scan by two agreeing readings (`en_page.py`); Kannada book rebuilt with contents.

## 3. Tooling by purpose

| Purpose | Tools |
|---|---|
| Batch API route | `tools/rv/api_batch.py` (`plan`, `submit`, `status`, `collect`; `soften`, `autofix_inline`, `wrap_bare_kannada`, `latin_fallback`), `api_window.py`, `batch.py prep/rkheads/audit` |
| Gates | `check_inline.py`, `check_labels.py`, `batch.py check` (NOTE gate), `convert.py` |
| Structure ("rv") | `rv/structure.py`, `importer.py`, `printer.py`; `data/*.json/tsv` |
| Verse and references | `refs/mandala/`, `refs_apply.py`, `rv/references.tsv`, `rv/reference_approvals.tsv`, `pratipada_check.py` |
| Front matter | `api_front.py`, `en_page.py`, `contents_to_md.py`, `publish/frontmatter/embed.py` |
| Print | `publish/volbook.py`, `printfix.py`, `build_all.py` |

## 4. Layers of review

| Layer | Scope | Effect |
|---|---|---|
| Script fixes at `collect` | every window | logged rows (135 inline readings) |
| Structure check by script | whole volume | 441 verses matched; 17 verse corrections left that would cross a line |
| `check_labels.py` | whole volume | 1 place repaired (p. 856) |
| Editor's answers | NOTE list, verses, abbreviations, references | 88 + 66 + 21 + 96 decisions as recorded |
| Reference corrector | whole volume | Nov 18, Nov 26 |

**Not checked by any gate** (STATUS): the translation itself, the Gists, the Sanskrit composed for the grammar sections; **not yet read against the Kannada by a second reader**; no QA sample; no scholar's sample.

## 5. The publication line

English review PDF `vol17/review/vol17_full_Eng.pdf`: first built Nov 11 (1,645 pp.); BUILD_STATUS Nov 28 01:59 UTC: **1,645 pp.**, `**NOTE**` 447 still printed, "bold sentences set plain 13". Kannada `vol17_full_Kan.pdf`: **1,102 pp.** (Nov 28). Also `Vol17_review_copy_English.pdf`, `…_Kannada.pdf`, a pictures PDF and the bhāṣya reader sample for Sūkta 40. Print: spaced Saṃhitā style; front matter is title and credits; cover, portraits and board page need the user's front-matter scans. No final copy.

## 6. Where Vol 17 stands, and what is open (Nov 29 2026)

- Text complete; `batch.py audit 17` passes (STATUS).
- **472 `**NOTE**` questions** in `notes.tsv` (decision column empty in the file; PUBLICATION_TODO U10 says 88 decided and 383 open, 6 answers wanted in script); no NOTE may be printed in a published book (REQUIREMENTS H2.1).
- Six printed page numbers without a heading (63, 321, 345, 749, 787, 971); verse numbers printed out of sequence (3.54.10, 3.55.15, 4.7.11); 20 verses with no number; the "H. H. Wilson" label unverified; page ii of the Pīṭhike recovered from the scan.
- Front matter except the Pīṭhike, contents and abbreviations not translated; accent pass and QA sample against the Kannada not done (STATUS 6); REQUIREMENTS names Vol 17 as the furthest toward a first release.

## 7. Lessons specific to Vol 17

LESSONS 46–54, 62: pilot cost $0.011/page but retries multiplied it (from about $3 to $7.73 in the second stage); retries of a whole window to fix one line are wrong (send once, repair by script, mark `**NOTE**`); the model drops or mangles Ṛk headings (57 of 441) and no window gate sees it; a new Maṇḍala needs its own heading; inline quotations are copied wrongly in 33 of 40 windows of a stage; whole-volume structure checks before "complete".

## 8. Sources used

`vol17/STATUS.md`, `volcfg.json`, `parts/*`, `review/repair_log.md`, `structure_report.md`, `import_report.md`, `notes.tsv`, `data/*`; `docs/LESSONS.md`, `ERROR_KINDS.md`, `REQUIREMENTS.md`; `PUBLICATION_TODO.md`; `publish/BUILD_STATUS.md`; `git log -- vol17`, commits 6e585f968, e7ae9eae7, c2a60e42f, f63d97e89, cc7cf02bd, 236c45ca9, f47144c14, 82e13bed9.

*Caveats.* Cost figures are STATUS's and the batch cost log's, not re-added; note counts differ between STATUS (472), `notes.tsv` (473 data rows checked now) and BUILD_STATUS (447 printed). The Nov 11 timestamps compress the whole run (163 windows) into about four hours of repository time. Page counts of the PDFs are from BUILD_STATUS and STATUS, not rebuilt.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol17/`, `vol17/review/`, `archive/vol17/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol17/contents_src/` | 2026-11-28 | Vol 17: contents from the user's scan (Kannada transcription 299 blocks, English contents, config) |
| `vol17/own_preface.json` | 2026-11-28 | Own preface per volume: own_preface.py skeleton, own_preface.json per volume, set after the contents of the English PDF; U6/F15 updated |
| `vol17/pubcfg.json` | 2026-11-11 | Vol 17: Kannada headings, print settings; builder works without front-matter scans |
| `vol17/review/Rigveda_Bhashya_Reader_Vol17_S40.md` | 2026-11-18 | Add bhāṣya-reader builder (publish/bhashya_book.py) and Vol 17 Sūkta 40 sample |
| `vol17/review/Rigveda_Bhashya_Reader_Vol17_S40.pdf` | 2026-11-18 | Bhāṣya reader: PDF reading copy (--pdf); Sūkta 3.40 sample with the English of the bhāṣya; questions list |
| `vol17/review/Vol17_pictures.pdf` | 2026-11-17 | Cross-reference list of all volumes (CROSS_REFERENCES.tsv/.md, tools/rv/crossrefs.py); labelled glosses of Vols 2-8 replaced by the marker GLOSS (682; |
| `vol17/review/Vol17_review_copy_Kannada.pdf` | 2026-11-13 | rv: step A gaps closed on Vol 17 (Kannada book, front matter in the A2 order, footer particulars, one list of abbreviations, stray lines set aside) |
| `vol17/review/Vol17_working_copy_English.md` | 2026-11-11 | Vol 17 scaffold (waiting for the supplied text); tools/rv/api_batch.py: windows through the Message Batches API (plan is free, submit spends); batch.p |
| `vol17/review/abbreviations_to_decide.tsv` | 2026-11-14 | Vol 17: list of abbreviations that need the editor's decision (58 forms, 120 places) |
| `vol17/review/accent_flags.tsv` | 2026-11-11 | Vol 17: printed pp. 33-38 |
| `vol17/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol17/review/accent_report_cumulative.tsv` | 2026-11-11 | NOTE convention for Vol 17 on (no translator remarks in the English text; **NOTE** marks with questions in review/notes.tsv): batch.py gates and log,  |
| `vol17/review/bhashya_notes.tsv` | 2026-11-18 | Bhāṣya reader: PDF reading copy (--pdf); Sūkta 3.40 sample with the English of the bhāṣya; questions list |
| `vol17/review/bhashya_readings.tsv` | 2026-11-18 | Bhāṣya run: final brief (readings log, web for readings, copied references), run-status script, dispatcher runbook |
| `vol17/review/page_ii/` | 2026-11-28 | Preface pages from the user's scans: Vol 17 p. ii and Vol 7 p. iii added in Kannada and English (two agreeing readings; tools/rv/en_page.py) |
| `vol17/review/preface_cost.md` | 2026-11-28 | Preface pages from the user's scans: Vol 17 p. ii and Vol 7 p. iii added in Kannada and English (two agreeing readings; tools/rv/en_page.py) |
| `vol17/review/reference_decisions_pending.tsv` | 2026-11-18 | Reference corrector for all volumes: tools/rv/refs_apply.py and the agent reference-corrector |
| `vol17/review/reference_proposals.tsv` | 2026-11-18 | Reference corrector for all volumes: tools/rv/refs_apply.py and the agent reference-corrector |
| `vol17/review/references_report.md` | 2026-11-13 | rv: step A gaps closed on Vol 17 (Kannada book, front matter in the A2 order, footer particulars, one list of abbreviations, stray lines set aside) |
| `vol17/review/refs_applied.tsv` | 2026-11-18 | Vol 17: reference names made uniform by the one list (refs_apply: en deva 59, en latin 89, kn kannada 120) |
| `vol17/review/source_faults.tsv` | 2026-11-13 | rv: Phase A of the design built and run on Vol 17 (structure by script, import of the existing English, print from the units) |
| `vol17/review/stray_lines_removed.tsv` | 2026-11-13 | Stray lines are removed and kept only as a record, not in the editor's list (user, Nov 13) |
| `vol17/review/verse_misreadings_settled.tsv` | 2026-11-13 | source_faults.tsv holds only the open verse differences; the 136 settled by script are kept as a record apart (user, Nov 13 2026) |
