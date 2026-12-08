# Vol 21 contents source (2026-11-28)
- `contents_scan.pdf`: 5 pages. Page 1 (no signature; heading ವಿಷಯಾನುಕ್ರಮಣಿಕೆ, Sūktas 29–47, pp. 1–180), page 2 (signature `vi`: pp. 191–391), page 3 (signature `v` as printed: pp. 498/411–583), page 4 (signature `vi`: pp. 586–731), page 5 (signature `vii`: pp. 739–828, then `ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು`; the scan carries that closing line again at the top of the last half, as the same page). The scan covers the whole contents; no printed page is missing from the PDF. The supplied text (`html/rig_21.md`, lines 212–362) is also complete to p. 828 (it does not stop at p. 779: the closing lines are there). Every line was compared with the scan, entries and page numbers all agree.
- Page signatures as printed are odd (`vi` on both page 2 and page 4, `v` on page 3, page 1 none): not used, left out.
- `contents_kn.md` = supplied text, structure cleaned (page signatures, stray `## V`, `## vi`, the bare `586` that stood before its heading, joined to its line), plus the edits below. Closing marker `<!-- end of contents -->` replaces the printed closing line. Sūkta numbers get the full stop after the numeral (as in Vol 4). Parser: 113 blocks = 66 sūktas (29–75, 1–19), 37 items, 10 headings; every item has a page; sūkta numbers in sequence.

## Corrections to the supplied (OCR) text, read on the scan (old → new; page of the scan)
1. `ಇಂಥೇ ರಾಜಾ` → `ಇಂಧೇ ರಾಜಾ` (Sūkta 8; p. vi, page 4; also the body)
2. `ಶ್ವಥದ್ವೃತ್ರಂ` → `ಶ್ನಥದ್ವೃತ್ರಂ` (Sūkta 60; page 2)
3. `ಧೃತವತೀ` → `ಘೃತವತೀ` (Sūkta 70; page 3; the body has both spellings, ಘೃತವತೀ in 4 places)
4. `ಬಹ್ನೀನಾಂ ಪಿತಾ` → `ಬಹ್ವೀನಾಂ ಪಿತಾ` (page 3; also the body)
5. `(ಆರ್ತಿ)` → `(ಆರ್ತ್ನೀ)` (page 3)
6. `ತೈ ಹ ಯತ್ಪಿತರಃ` → `ತ್ವೇ ಹ ಯತ್ಪಿತರಃ` (Sūkta 18; page 5; also the body)
7. `ಯಸ್ತಿಗೃಶೃಂಗಃ` → `ಯಸ್ತಿಗ್ಮಶೃಂಗಃ` (Sūkta 19; page 5; also the body)
8. `ತಶ್ಕಿತುಷೇ` → `ತಶ್ಚಿ ಕಿತುಷೇ` (Sūkta 66; page 3; the scan shows a space after ಚಿ; the body has `ತಚ್ಚಿಕಿತುಷೇ`: not changed from the body)
9. `ಏನಮಾಡಿದೇಶತಿ` → `ಏನಮಾದಿದೇಶತಿ` (Sūkta 56; page 2)
10. `ಅಥರ್ಯು೦` → `ಅಥರ್ಯುಂ` (p. 619 item; page 4)
11. `ರಥಗೋಪರ ವಿವರಣೆ` → `ರಥಗೋಪರನಿವರಣೆ` (p. 576; page 3; as printed, see misprints)
12. Numerals/full stops: `೬೧ ಸ್ತುಷೇ` style lines (OCR had no stop after the numeral) all given `೨೯.` etc.

## Normalised only so that the tool can build the English (the user/dispatcher may reverse)
- Sūkta 62 (p. 425): printed `ಸೂಕ್ಕವು` (misprint of ಸೂಕ್ತವು); written `ಸೂಕ್ತವು` because the parser recognises a sūkta line only by the word ಸೂಕ್ತ.
- Sūkta 6 (p. 705): printed `ಎಬ ಆರನೆಯ` (ಎಂಬ without anusvāra); written `ಎಂಬ`.
- Sūkta 71 (p. 530): printed has no `ಎಂಬ` (`ಉದು ಷ್ಯ ದೇವಃ ಎಪ್ಪತ್ತೊಂದನೆಯ`); `ಎಂಬ` inserted so the incipit splits.
- Sūkta 29 (p. 1): printed `ಎಂಬ:` (colon); written `ಎಂಬ :` (space) for the same reason.
- Sūkta 14 (p. 759): printed `ಜಾತವೇದಸೇ—ಎಂಬ`; a space added after the dash. The dash is therefore inside the English incipit ⟦ಸಮಿಧಾ ಜಾತವೇದಸೇ—⟧.
- Sūkta 63 (p. 440): the printed footnote mark `೧` after `ಕ್ವ` (`ಕ್ವ ೧ ತ್ಯಾ ವಲ್ಲೂ`) is left out of the line.

## Misprints and doubts kept as printed (the user decides)
- Sūkta 61 (line 54): printed page `498`, then the item on the same sūkta `411` (the sequence 391 → 411 → 425 suggests a different number; the user decides); kept as printed. Only backward step in the pages.
- Line 73 (p. 562): `ವಿದರಣೆ` (for ವಿವರಣೆ), as printed.
- Line 78 (p. 576): `ರಥಗೋಪರನಿವರಣೆ`, as printed (probably ರಥಗೋಪನವಿವರಣೆ); the English row says "as printed".
- Line 12 (p. 45): the dash is printed `- -` (OCR `--`): kept `--`. Lines 31, 49, 57: `--` or short dashes as OCR gave them; not significant.
- Line 59 (Sūkta 63): `ವಲ್ಲೂ` read on the scan (the Sanskrit is valgū); the body also has `ವಲ್ಲೂ`; not changed.
- Line 64 (Sūkta 68): `ಶ್ರುಷ್ಟೀ ವಾಂ` read on the scan (could be ಶ್ರುಷ್ವೀ at this size); the body has `ಶ್ರುಷ್ಟೀ ವಾಂ`.
- Line 52 (p. 383): `ಜೋಷವಾಕಂ`: the scan could be read ಜೋಷವಾಳಂ; the body has `ಜೋಷವಾಕಂ`.
- Line 27 (p. 206): `ಚೋಷ್ಕೂ ಯತೇ` with a space as printed; the body has one word `ಚೋಷ್ಕೂಯತೇ`.
- Line 108 (Sūkta 12): `ಅಗನ್ಮ` vs the body's `ಆಗನ್ಮ`: the scan's first letter is read as ಅ.
- Page 3 has printed signature `v`; see above.
- Printer's colophon: none in the scan or the supplied contents (the scan ends at `ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು`). The title page of the supplied text gives `ಶ್ರೀ ಶಾರದಾ ಪ್ರೆಸ್, ಮೈಸೂರು` (Śrī Śāradā Press, Mysore) as press.

## English
- `contents_en.tsv`: one row per parsed block (113); `../contents_en.json` made by `python3 publish/tools/frontmatter/make_contents_en.py 21 --end 'end of contents'` ("written vol21/contents_en.json", no FAIL).
- Differences from the earlier `contents_en.json` (112 rows): the old one had 112 rows against 113 now (not traced which row is the extra one: the old one was made from the same lines by another route), and the old wording ended rows with the printed dashes and used "Etymology"; the new one follows the Vol 4 style ("Explanation of …", "Yāska's Nirukta on the Ṛk …", "Here ends …"). Incipit changes: 56 `ಏನಮಾದಿದೇಶತಿ`, 60 `ಶ್ನಥದ್ವೃತ್ರಂ`, 66 `ತಶ್ಚಿ ಕಿತುಷೇ`, 70 `ಘೃತವತೀ`, 8 `ಇಂಧೇ`, 18 `ತ್ವೇ ಹ`, 19 `ಯಸ್ತಿಗ್ಮಶೃಂಗಃ`; `ಬಹ್ವೀನಾಂ`, `ಅಥರ್ಯುಂ` also.
