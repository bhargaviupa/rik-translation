# The dataset, volume by volume (`python3 -m rv dataset …`)

*Kept by the agent of `docs/prompts/DATASET_ALL_VOLUMES_PROMPT.md`; a new agent continues from here. Every number is from
`python3 -m rv dataset-check N` (run after `python3 -m rv dataset <volumes in the table>`), on the day given in the log. "Ṛks expected" = the
reference text (`refs/mandala`) for the range of `volN/pubcfg.json`. "With English" = units that should have English (all kinds except verse,
Pada, bhāṣya block and the edition's own English) and have it. Order of work: 17 → 19, 20, 21, 11 → 18, 22–30 → 12–16 → 2–10 → 1.*

**Build all volumes of the table:** `python3 -m rv dataset 17 19 20 21 11 18 22 23 24 25 26 1`

| Vol | reader | Ṛks expected / found | units | with English | words | contents rows | open notes | state | what is missing and why |
|---|---|---|---|---|---|---|---|---|---|
| 17 | units | 441 / 441 | 3390 | 1626 of 1626 | 6304 | 313 | 471 | finished | Gist of 4.16.20 not in the supplied text (1 Ṛk). Units are those committed on Nov 29 (not rebuilt: the English file has changed since, 473 marks now; a rebuild gives the same counts but would drop 47 carried-out decisions of `data/import_fixes.json`, so it waits for whoever keeps that file). |
| 19 | units | 478 / 478 | 3592 | 1688 of 1688 | 6619 | 242 | 598 | finished | 5.24.1–2 and 5.24.3–4 are printed as one verse each (two units with `rk_to`). English heading "Ṛk 84" in 5.54 (misprinted verse number kept) placed as Ṛk 14 by position. |
| 20 | units | 469 / 469 | 4310 | 2439 of 2439 | 6598 | 338 | 408 | finished | No Pada label in the supplied text for 6.5.7, 6.10.5, 6.18.13, 6.19.1, 6.23.10; no gist for 6.6.7, 6.10.3, 6.12.1, 6.16.10, 6.23.10, 6.26.1. The Pariśiṣṭa after 5.87 (pp. 263 ff.) is in as prose rows (not Ṛks); the introduction to Maṇḍala 6 is a unit of its own. 29 parts have English but no Kannada label (list: `vol20/review/import_report.md`). |
| 21 | units | 641 / 641 | 4627 | 2066 of 2066 | 8936 | 128 | 364 | finished | No Pada label in the supplied text for 6.44.12, 6.46.12, 6.52.2. The introduction to Maṇḍala 7 is a unit of its own. 33 parts have English but no Kannada label (mostly gists whose label is garbled; list: `vol21/review/import_report.md`). |
| 11 | units | 143 / 143 | 1307 | 735 of 735 | 2342 | 170 | 471 | finished | No word meanings for 1.145.4 in either file. 38 parts have English but no Kannada label (list: `vol11/review/import_report.md`). |
| 18 | units | 455 / 455 | 3390 | 1569 of 1570 | 6364 | 258 | 332 | finished | 5.4.11 carries the number 10 a second time in both files (renumbered from the verse). Special Topics of 4.23.2 has Kannada and no English (not translated). The introduction to Maṇḍala 5 is a unit of its own. 19 parts have English but no Kannada label. |
| 22 | units | 471 / 471 | 3420 | 1536 of 1536 | 6894 | 129 | 82 | finished | No gist for 7.48.3 in either file. Both files head 7.38 as "Sūkta 38 (Maṇḍala 2)" (a misread running head): repaired by the tool. Two Ṛk headings renumbered from the verse. |
| 23 | units | 699 / 699 | 5023 | 2226 of 2231 | 8138 | 99 | 175 | finished | 7.104.20 has only its verse and the edition's English in the supplied text (no Pada, bhāṣya, word meanings, gist); no Pada label for 8.19.18, no bhāṣya for 8.19.37, no word meanings and gist for 8.4.9. Kannada without English (not translated): gist of 8.3.24, 8.5.10; word meanings and gist of 8.19.20. One verse does not look like the reference verse of its number (`vol23/review/source_faults.tsv`). |
| 24 | units | 730 / 730 | 5211 | 2295 of 2295 | 8412 | 78 | 521 | finished | No Pada label in the supplied text for 8.21.8, 8.35.16; no bhāṣya label for 8.21.4, 8.21.8. 23 parts have English but no Kannada label. One verse does not look like the reference verse of its number. |
| 25 | units | 794 / 794 | 5734 | 2556 of 2558 | 7741 | 135 | 352 | finished | Word meanings and gist of 8.84.5 have Kannada and no English (not translated). The introduction to Maṇḍala 9 is a unit of its own. |
| 26 | units | 636 / 635 | 4562 | 2020 of 2026 | 7705 | 1010 | 962 | finished | **9.90.5 is not in the supplied text** (printed p. 645 is missing: `vol26/STATUS.md`, the known gap); for the same reason the English of 9.90.6 stands under Ṛk 4 of the English file (its headings stop at 4) and the units of 9.90.6 and the gist of 9.90.4 have no English. Verse, Pada and bhāṣya of 9.97.32 not found in the supplied text (English has its word meanings and gist). No word meanings and gist for 9.78.4, 9.93.3, 9.97.12; word meanings of 9.49.3 and 9.98.4 not in the English. In 9.78 the English has "Ṛk 5" twice (both placed in Ṛk 5). Headings made from the verses (file without headings). |
| 1 | prose | 18 / 13 | 4795 | 4733 of 4733 | 0 | 233 | 0 | prose only | Its nature: chapters. 1.1.3, 5, 6, 8, 9 have no heading of their own in the English file (their text stands under the Ṛk before). To be revisited last. |

## Next volume
27

## Log of tool changes
- **Dec 1 2026 — why half of the units of Vols 19, 20, 21 had no address.** The Kannada files of Vols 14, 19, 20, 21 and 26 have no
  `## ಸೂಕ್ತ` / `#### ಋಕ್` headings at all (only part labels); `rv structure` therefore put every part under "front", and `rv import` then made a
  second set of units, without Kannada, from the English file's headings. Repair in `rv/structure.py` (`add_headings`, used only when a file has no
  Ṛk heading; Vol 17's result is byte-identical with and without the change): the headings are found from the verses — each block under a Saṃhitā
  label is matched to the reference verses in order (rapidfuzz), a continuation after a page break opens nothing, a verse without a label is found
  by its letters, two verses printed as one become one Ṛk unit with `rk_to`, the sūkta begins at its title line ("…ನೆಯ ಸೂಕ್ತವು").
- **Dec 1 2026 — `rv/importer.py`:** an English Ṛk heading with a number the volume has not ("Ṛk 84") is placed at the Ṛk standing there, if
  that Ṛk has units and no heading of its own; units made by the importer inherit `rk_to`.
- **Dec 1 2026 — `rv/dataset.py`:** unit ids made unique (`~2`); column `rk_to`; one page per volume (`volN.html`) and a light `index.html`
  (`rv/dataset_index.html`); new verb `python3 -m rv dataset-check N …`. Pages checked in Chromium (Playwright) at 390 px and 1280 px: no console
  error, no sideways scroll (two were found and repaired in `rv/dataset_site.html`: the Words table and long transliterated words in the reader).
- **Dec 1 2026 — the Pariśiṣṭa (Vol 20, after 5.87).** Its mantras carried Ṛk numbers 1–16 in the English and no heading in the Kannada, so they fell into the units of 5.87 (7 "extra" Ṛks 5.87.10–16, and the Kannada of the whole section inside 5.87.9). `rv structure` and `rv import` now open one unit of kind `appendix` at the heading "ಪರಿಶಿಷ್ಟಮಂತ್ರಗಳು" / "**Pariśiṣṭa Mantras**" that runs to the next sūkta; the dataset shows it as prose rows (group "Pariśiṣṭa after Maṇḍala 5 · Sūkta 87"). Vol 17 unchanged by the tool, Vol 19 identical.
- **Dec 1 2026 — `rv/structure.py`:** a sūkta's own title line standing directly under its heading no longer opens the introduction of the *next* sūkta (in Vol 21 the whole of 6.29 had gone into the introduction of 6.30). Vol 17 unchanged, Vols 19 and 20 identical.
- **Dec 1 2026 — the introduction to a Maṇḍala inside a volume (Vols 15, 17, 18, 20, 21, 23, 25, 27).** It stood in the Special Topics of the last Ṛk before it (Kannada) and, in the English, under a sūkta number of the old Maṇḍala with the new Maṇḍala ("5.58.11" in Vol 18). Now one unit of kind `mandala` (id `18.5.000.00.mandala`), opened at the line "…ನೆಯ ಮಂಡಲವು" in the Kannada and at `## Maṇḍala N` or "The Fifth Maṇḍala." in the English. On Vol 17 (measured, not committed) this gives the same 3,348 addressed units and 2,069 units with English against 2,068.
- **Dec 1 2026 — headings repaired from the reference (`structure.fix_headings`, volumes that have headings):** a Ṛk heading whose number is already used in the sūkta, or whose verse is not the verse of that number, takes the next number when the verse under it is that reference verse (5.4.11 printed as 10 in Vol 18); a sūkta or Maṇḍala heading with a Maṇḍala the volume has not takes the Maṇḍala before it. `rv import`: the same Ṛk number a second time with a verse of its own is the next Ṛk.
- **Dec 1 2026 — `rv/importer.py`:** a sūkta heading of the English file with a Maṇḍala the volume has not takes the Maṇḍala before it; a `## Maṇḍala N` heading for the Maṇḍala already running opens nothing (Vol 22: 8 "extra" Ṛks 2.38.1–8 gone).
- **Dec 1 2026 — `rv/structure.py`:** a line "…ನೆಯ ಮಂಡಲವು" opens the Maṇḍala introduction only when no Ṛk heading follows it before the next sūkta heading (in Vol 23 the line also stands inside 7.104, and 7.104.21–25 had lost their sūkta).
- **Dec 1 2026 — `rv/importer.py`, report only:** "not placed" counted every paragraph that a list form of an abbreviation had changed (71 in Vol 25); it now counts before those changes. The units are the same.
- **Dec 1 2026 — `rv/importer.py`:** the rule for a repeated Ṛk number applies only when the next Ṛk is in the units (9.78 has five verses; the second "Ṛk 5" of the English stays in 5).
