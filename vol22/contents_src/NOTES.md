# Vol 22 contents source (2026-11-28)
- `contents_scan.pdf`: 5 pages, printed pp. xvii–xxi (Sūktas 20–80; Adhyāyas 3, 4, 5 of the Fifth Aṣṭaka, Maṇḍala 7). p. xvii has no signature in print; p. xxi ends with "ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು". The scan covers the whole contents (the supplied text also reaches p. 596, not only 539); no printed page is missing from the PDF. Pages xvii–xx have blurred/bold print (xviii, xix lower half, xx worst): single digits there were checked at 300 dpi.
- `contents_kn.md`: supplied text (`html/rig_22.md`, pdf pp. 22–26) compared line by line with the scan. The first line (`## ವಿಷಯಾನುಕ್ರಮಣಿಕೆ`) is the title; page signatures, `ಪುಟಸಂಖ್ಯೆ`, `॥ ಶ್ರೀಃ ॥`, ornaments and "ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು" are left out. No colophon in the scan or the supplied contents.
- Sūkta numbers are printed without a full stop in this volume; kept so.
- Lines 103–104 (the printed 3-line entry on the Aśvins' helps, p. 486) are joined to 2 lines because the parser joins only two lines (line 103 = first two printed lines, 104 = third, with page 486).
- Lines 83–84 (the printed 2-line entry ತ್ರ್ಯಂಬಕಂ … ಅದರ / ವಿನಿಯೋಗ … 395): as printed.

## Corrections to the supplied text (2)
- `ಕಲಿ, ವಿಮದ` → `ಕಲಿ. ವಿಮದ` (line 103, p. xxi: the print has a full stop).
- `ಇರುವ ಸಾಹಚರ್ಯ 335` → `ಇರುವ ಸಾಹಚ 335` (line 76, p. xx): the scan prints `ಸಾಹಚ` (the word is cut off in print; very probably `ಸಾಹಚರ್ಯ`). Kept as printed; the English row reads "The companionship between Indra and the Maruts."

## Misprints / doubts, kept as printed or supplied (the user decides)
- Line 60, Sūkta 49 (p. xix): printed **920**, expected 290 (between 284 and 291). The supplied text had 290; the scan clearly shows 920 (a 9 for a 2, wrongly set). Now 920 as printed (the parser does not test sūkta lines; every other page number is in order).
- Line 19, Sūkta 32 (p. xvii): first letter of the incipit reads `ನೋ` in the supplied text and (as far as the print allows) in the scan; the body of the volume (Sāyaṇa's introduction) has `ಮೋ ಷು ತ್ವಾ` (RV 7.32). Not changed; the user decides whether it is a misprint.
- Line 25 (p. xviii, "142"): the last digit is blurred in the scan (looks like 14ᵃ, a smudged 2); read 142 as in the supplied text and the sequence.
- Line 28 (p. xviii, "158"): the middle digit is partly blurred (5 or 6); read 158 as in the supplied text (148 → 158 → 167).
- Line 68 (Sūkta 52, p. xx): `ಅದಿತಯಃ` in the supplied text; the scan reads `ಅದಿತೆಯಃ`/`ಅದಿತಯಃ` (vowel sign blurred); kept as supplied.
- Pages xviii–xx are of poor print quality; letters read from the scan agree with the supplied text except as listed.
- Page range of the entries: 1–596; the body of the volume has 600 printed pages.
- `contents_en.tsv`: English, one row per parsed line (116 blocks); `../contents_en.json` made by `python3 publish/tools/frontmatter/make_contents_en.py 22 --end 'end of contents'`.
