# The dataset, volume by volume (`python3 -m rv dataset …`)

*Kept by the agent of `docs/prompts/DATASET_ALL_VOLUMES_PROMPT.md`; a new agent continues from here. Every number is from
`python3 -m rv dataset-check N` (run after `python3 -m rv dataset <volumes in the table>`), on the day given in the log. "Ṛks expected" = the
reference text (`refs/mandala`) for the range of `volN/pubcfg.json`. "With English" = units that should have English (all kinds except verse,
Pada, bhāṣya block and the edition's own English) and have it. Order of work: 17 → 19, 20, 21, 11 → 18, 22–30 → 12–16 → 2–10 → 1.*

**Build all volumes of the table:** `python3 -m rv dataset 17 19 20 1`

| Vol | reader | Ṛks expected / found | units | with English | words | contents rows | open notes | state | what is missing and why |
|---|---|---|---|---|---|---|---|---|---|
| 17 | units | 441 / 441 | 3390 | 1626 of 1626 | 6304 | 313 | 471 | finished | Gist of 4.16.20 not in the supplied text (1 Ṛk). Units are those committed on Nov 29 (not rebuilt: the English file has changed since, 473 marks now; a rebuild gives the same counts but would drop 47 carried-out decisions of `data/import_fixes.json`, so it waits for whoever keeps that file). |
| 19 | units | 478 / 478 | 3592 | 1688 of 1688 | 6619 | 242 | 598 | finished | 5.24.1–2 and 5.24.3–4 are printed as one verse each (two units with `rk_to`). English heading "Ṛk 84" in 5.54 (misprinted verse number kept) placed as Ṛk 14 by position. |
| 20 | units | 469 / 469 | 4515 | 2644 of 2644 | 6598 | 338 | 408 | finished | No Pada label in the supplied text for 6.5.7, 6.10.5, 6.18.13, 6.19.1, 6.23.10; no gist for 6.6.7, 6.10.3, 6.12.1, 6.16.10, 6.23.10, 6.26.1. The Pariśiṣṭa after 5.87 (pp. 263 ff.) is in as prose (1,035 rows, not Ṛks). 29 parts have English but no Kannada label (list: `vol20/review/import_report.md`). |
| 21 | units | 641 / 641 | 4626 | 2065 of 2065 | 8936 | 128 | 364 | finished | No Pada label in the supplied text for 6.44.12, 6.46.12, 6.52.2. 33 parts have English but no Kannada label (mostly gists whose label is garbled; list: `vol21/review/import_report.md`). |
| 11 | units | 143 / 143 | 1307 | 735 of 735 | 2342 | 170 | 471 | finished | No word meanings for 1.145.4 in either file. 38 parts have English but no Kannada label (list: `vol11/review/import_report.md`). |
| 1 | prose | 18 / 13 | 4795 | 4733 of 4733 | 0 | 233 | 0 | prose only | Its nature: chapters. 1.1.3, 5, 6, 8, 9 have no heading of their own in the English file (their text stands under the Ṛk before). To be revisited last. |

## Next volume
18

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
