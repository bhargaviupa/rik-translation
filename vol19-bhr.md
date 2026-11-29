# Volume 19 — how the translation job was done (chronological report)

*Written Nov 29 2026 from `vol19/` (STATUS.md, `parts/batch_costs.md`, `parts/preface_en.md`, `review/repair_log.md`, `review/*.tsv` and reports), the git history of `vol19/` (about 207 commits, Nov 17–28; `git log --reverse -- vol19`; no `archive/vol19`), `docs/LESSONS.md` (Nov 17–18 entries for Vol 19), `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`. Model: `vol1-bhr.md`. "Checked now" marks a command run for this report.*

## 0. What Volume 19 is

Volume 19 of the 1949–52 Kannada edition: **Maṇḍala 5, Sūktas 9–62**, Aṣṭaka 4, Adhyāyas 1–3; printed pp. 1–852 (colophon and closing lines `॥ ಮಂಗಳಂ ॥` at p. 852). The preface (Pīṭhike) is signed 18-5-1953. A new-style volume, made **from the user's machine-read text by Sonnet agents, not by the Batch API** (the API budget route was used for Vols 17, 18 before; for Vols 19–21 the agent loop of `CLAUDE.md` was used). Files in `vol19/`:

| File | What it is |
|---|---|
| `Rigveda_Samhita_Vol19_English_Translation.md` | the English (30,638 lines, 2.86 MB checked now; 605 `**NOTE**`, no `**GLOSS**`; 850 `### Printed p.` headings) |
| `Rigveda_Samhita_Vol19_Kannada_Text.md` | the Kannada text made by script (3.29 MB) |
| `html/rig_19.md` | the supplied text (two files merged), 80 pictures extracted |
| `parts/batch_costs.md`, `parts/preface_en.md` | cost log, the preface draft |
| `data/units.jsonl`, `review/` | units made by `rv structure` + `rv import`, reports and lists, `vol19_full_Kan.pdf` |
| `volcfg.json`, `pubcfg.json`, `contents*.json`, `own_preface.json`, `frontmatter_en.json` | configuration and front-matter data |

## 1. The job at a glance

| Phase | When | What |
|---|---|---|
| 1. Set-up | Nov 17 | supplied text merged, config, prompt (agent route) |
| 2. Translation by agents | Nov 17 10:52 – Nov 19 01:09 | 46 agent runs, pp. 1–852 |
| 3. Tool fixes during the run | Nov 17–19 | page splitter, Anuvāda lines, `check_labels`, gates, typed-IAST repair |
| 4. Preface | Nov 19 | translated by an agent, installed before p. 1 |
| 5. Shared clean-ups | Nov 24–26 | word-meaning check report, reference names unified, units rebuilt |
| 6. Front matter and Kannada book | Nov 28 | own-preface skeleton, contents data, English contents in the md, Kannada PDF |
| 7. Finishing checklist, QA sample, English print PDF | not done | see section 6 |

## 2. Chronology

### 2.1 Nov 17 — set-up and the first batches
- 10:39–10:44: prompt for the translation session (`CONTINUE_PROMPT_HTML.md`: agent route, checks by the new `structure` and `import` steps, setting for the heading of the edition's English); supplied text `rig_19_1.md` + `rig_19_2.md` (supplied Nov 17) merged by `merge_md.py` (809 page splits identical before and after); 80 pictures extracted; `<!-- page 1 -->` inserted at line 486. `volcfg.json`: `source` `rig_19.md@1-852`, window 6, `mandalas` [5], `printed_english_label` "English translation".
- 10:52 first batch (pp. 1–7, one window, stopped on a heading fault, 112,531 tokens), then agents of three windows each. Method (`CLAUDE.md`): per window `batch.py next 19`, read TASK.md, write `en.md`, `batch.py done 19 WIN` until `VERIFIED`; the dispatcher logs each batch's tokens in `parts/batch_costs.md`.
- Splitter problem found at pp. 20/22 (LESSONS Nov 17): two bad running heads read "೨೦"/"೨೨" for 90/92 confirmed each other, so text of Sūkta 18 was stitched into two windows as junk; the agent cut it with `batch.py fix`; `html_pages.py` fixed the same day (commit `35c780d4c`).

### 2.2 Nov 17–19 — the run
- 46 logged agent batches, pp. 1–852, commits `Vol 19: printed pp. …` (three per batch) and `batch cost log`. Totals of `parts/batch_costs.md` (summed now): **46 batches, 8,266,681 agent tokens**, typically 140k–205k per batch of three windows (4.0–7.6 minutes each); about 9–11k tokens a page. Batch 40's token count was **not reported**: that agent was stopped by the usage limit after two windows (STATUS).
- Days: Nov 17 (batches 1–4 up to p. 94, afternoon), Nov 18 (about 128 commits: pp. 95–746, `Nov 18 06:16` to `09:40` and later), Nov 19 (30 commits: pp. 747–852, finishing at 01:09; commit `c7b490a92` "translation finished").
- Page-marker gaps: the splitter finds 829 of 852 printed pages; 23 pages have no head of their own (4, 10, 35, 48, 97, 134, 162, 213, 245, 258, 349, 404, 417, 516, 525, 528, 564, 600, 722, 764, 782, 791, 808); the final audit counts 850 page headings; **pp. 245 and 525** (adhyāya end and title pages) have no marker.
- Gates and tool changes made during the run (LESSONS Nov 17–18; STATUS): `html_pages.py` (bad heads two apart; the OCR title variant "ಸಾಯಣಭಾಷ್ಯಸಂಹಿತಾ" with anusvara, 17 pages merged into the page before); `html_to_kn.py` (a line starting `ಅನುವಾದವು—` in the bhāṣya section ends the block: 5 sūktas had Anuvāda and particulars inside the bhāṣya block); `check_labels.py` (Kannada blocks joined over blank lines; false alarm at pp. 121 and 126 where a Pada stands as two blocks; Vol 19 ends with 1,576 English / 1,576 Kannada blocks, 0 misplaced); `batch.py` gates for remarks ("breaks off here", "[N] [Vol …") and for typed IAST in quotation marks.
- Hand-fixes outside the script (STATUS): a sūkta introduction left as plain text instead of a bhāṣya block (about ten sūktas), a garbled line in place of a Bhāvārtha/Pada label, a running head with damaged letters inside a page; all by the agents with `batch.py fix`, logged in `review/repair_log.md` (19 lines).
- **Typed IAST (rule 1):** in the early windows translators typed 133 Sanskrit words in Latin letters inside double quotes; **81 repaired** by `tools/rv/typed_iast_repair.py 19 --write` (Nov 18, pp. 50–105, 443–446), **52 left** for the editor; none new after the gate.
- Final stage check (Nov 19): `audit` PASS, Ṛk headings 1…n in every sūkta 9–62 **except** Sūkta 24 (two Saṃhitā blocks printed for pairs of Ṛks, headed Ṛk 1 and Ṛk 3) and Sūkta 54 (Ṛk 14 headed "Ṛk 84" as printed, NOTE). 604 NOTE marks then (605 now, after the preface).

### 2.3 Nov 19 — preface and first PDF set-up
- 05:19 preface (supplied lines 119–176) translated by a Sonnet agent (`parts/preface_en.md`) and installed before printed p. 1 in both files (a logged repair, with a NOTE row); `pubcfg.json` written for the full English PDF (05:27; imprint "Śrī Jayacāmarājendra Vedaratna-mālā, Mysore, 1953"; year and press are placeholders).
- A sample English PDF of pp. 1–214 had been built Nov 18; **no full English PDF of Vol 19 is listed in `publish/BUILD_STATUS.md`** (checked now: only `vol19_full_Kan.pdf`).

### 2.4 Nov 24–28 — shared work
- Nov 24: the word-meaning report (`review/pratipada_check_source.tsv`, 1,039 rows) made for Vols 12, 14–20; not applied to Vol 19.
- Nov 26: reference names unified (`refs_applied.tsv`, 100 rows; en deva 11, en latin 44, kn kannada 34, plus 5 + 5 for the A. Ve./Tā. Brā./Īśa. step); **units rebuilt** by `rv structure` + `rv import` for Vols 11, 19, 20, 21 (`import_report.md`: of 10,484 English paragraphs 9,678 placed in a unit, 806 not placed; Sanskrit of the English differs from the source in 16 places; 1,656 parts have no Kannada label and 1,152 units have no English, which the report calls a fault of the supplied text's labels).
- Nov 28: own-preface skeleton; Kannada PDF rebuilt with the contents page (863 pp. in BUILD_STATUS, built 06:30); English contents (171 entries, 52 sūktas, pp. 1–848) written into the md as a standard section after the Preface by `contents_to_md.py` (the `repair_log.md` carries three such entries, Nov 28).

## 3. Tooling, by purpose

| Purpose | Tools |
|---|---|
| Prepare text | `merge_md.py`, `extract_figures.py`, `html_pages.py`, `html_to_kn.py` |
| Translate and gate | `batch.py` (next/done/audit/check/fix), `tools/rv/BRIEF.md`, `check_labels.py`, `typed_iast_repair.py` |
| Structure and checks | `rv structure`, `rv import` (`data/units.jsonl`, `structure_report.md`, `import_report.md`), `accent` reports, `pratipada_check.py` |
| Sanity lists | `source_faults.tsv` (476 rows), `stray_lines_removed.tsv` (9), `notes.tsv` (606 rows), `kannada_verse_corrections.tsv` and `verse_misreadings_settled.tsv` (header only) |
| References | `refs_apply.py` + `rv/references.tsv` |
| Print | `publish/volbook.py`, `printfix.py`, `build_all.py`, `contents_kan.py`, `contents_to_md.py` |

## 4. The layers of review

| Layer | What | Effect |
|---|---|---|
| 1. Window gates and `VERIFIED` | script, every window | the structure of every window |
| 2. Stage check | `audit`, `check_labels.py 19` | 0 misplaced blocks, Ṛk headings gap-free except Sūktas 24, 54 |
| 3. Typed-IAST repair | script | 81 repaired, 52 left |
| 4. Import proofs | `rv import` | 16 Sanskrit blocks differ from the source; reports only |
| 5. Reference unification | `refs_apply.py` | numbers proven unchanged |

**Not done:** the finishing checklist (HANDBOOK §11: Kannada headings, accent application, QA sample), any QA by reading, the second reading, an English print PDF, the word-meaning corrections (1,039-row report not applied), the user's decisions on the 605 NOTEs.

## 5. The publication line

| Date | What | Pages |
|---|---|---|
| Nov 18 | sample English PDF, pp. 1–214 of the translation | not recorded |
| Nov 28 06:30 | `vol19_full_Kan.pdf` (Kannada book with the contents page) | **863** |

No full English review PDF is on record.

## 6. Where Vol 19 stands and what is open (Nov 29 2026)

- Translation finished through p. 852; the volume has the **most NOTE marks of Vols 18–21** (605, none decided; PUBLICATION_TODO lists Vols 11, 17, 18 for U10 but not Vol 19).
- No `**GLOSS**` markers: the GLOSS convention was introduced for Vol 20 (prompt of Nov 18) and Vol 19 was in translation "in another session" when the gloss session ran, so it was not touched (`docs/GLOSS_PROMPT.md`); quoted-passage glosses written by the translators stand unmarked.
- Open from STATUS: 52 typed-IAST words; machine-read misprints in Pratipadārtha/Bhāvārtha translated by sense without a NOTE in several windows ("collect at the second reading"); accent steps left 1–6 unmatched lines per window (need `--api`); `rv structure` matched 0 sūktas at the time.
- Pages 245 and 525 have no marker; 23 pages lack running heads (not a fault).
- Front matter in English (board, abbreviations) and a full English PDF are not recorded; the Kannada book exists.
- Sanskrit layers not replaced from Wikisource (K9).

## 7. Lessons specific to Vol 19

1. Two wrong running heads two apart can confirm each other and swallow two pages (Nov 17).
2. An OCR variant of the running-head title hid 17 pages in the splitter; heads must be matched by pattern (the same later hid 43 pages in Vol 30).
3. A check can raise a false alarm for a layout it did not consider (Pada in two blocks).
4. The agent route cost about 9–11k tokens a page, near the Vol 12 measurement (10k).
5. Typed Latin Sanskrit in quotation marks escaped the gates until a gate was added on Nov 18.

## 8. Sources used

`vol19/STATUS.md`, `parts/batch_costs.md`, `review/repair_log.md`, `review/import_report.md`, `review/structure_report.md`, `review/*.tsv`, `pubcfg.json`; `docs/LESSONS.md`, `docs/GLOSS_PROMPT.md`, `PUBLICATION_TODO.md`, `publish/BUILD_STATUS.md`; git log of `vol19/`.

*Caveats.* `vol19/STATUS.md` was last written on Nov 19 and its Open items list only the preface (since done). Token totals are agent tokens as reported to the dispatcher; batch 40 is missing from them. Whether an English PDF was built after Nov 19 is not in the files read.

## 9. Other files in the volume's folders not described above

*Added Nov 29 2026 by listing the folders (`vol19/`, `vol19/review/`, `archive/vol19/`) and quoting the commit that first added each file; the file itself was not read for this list.*

| File | First added | Commit subject |
|---|---|---|
| `vol19/contents_en.json` | 2026-11-28 | contents_to_md: use the scan transcription whenever present; Vol 18 section rewritten from it |
| `vol19/review/accent_flags.tsv` | 2026-11-17 | Vol 19: printed pp. 15-20 |
| `vol19/review/accent_report.tsv` | 2026-11-05 | Vol 14: printed pp. 767-769 |
| `vol19/review/accent_report_cumulative.tsv` | 2026-11-17 | Vol 19: printed pp. 1-7 |
