# Vol 24 contents source (2026-11-28)
- `contents_scan.pdf`: 3 pages, printed pp. (unnumbered title page), iv, v. Page 1 = title "ಋಗ್ವೇದಸಂಹಿತೆಯ ಇಪ್ಪತ್ತನಾಲ್ಕನೆಯ ಭಾಗದ ವಿಷಯಾನುಕ್ರಮಣಿಕೆ", Sūktas 21–32 (pp. 2–236); p. iv = rest of Sūkta 32 to Sūkta 48 (pp. 238–560); p. v = Vālakhilya Sūktas and Sūktas 60–67 (pp. 567–781), ending "ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು." All printed pages of the contents are in the scan; none is "not compared".
- `contents_kn.md`: the contents of `html/rig_24.md` (lines 42–141; the supplied text has the whole contents, not only a late part), compared line by line with the scan (every page number agrees). Left out as not entries: title lines, column heads `ಅಧ್ಯಾಯ` / `ಪುಟಸಂಖ್ಯೆ`, page marks iv, v, the sub-heading "ಎಂಟನೆಯ ಮಂಡಲದ ಸೂಕ್ತಗಳು.", and the closing print line "ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು." (it would be read as a second start by the parser). `## ನಾಲ್ಕನೆಯ ಅಧ್ಯಾಯವು.` made a heading like the other adhyāya headings. Closing marker `<!-- end of contents -->` is not print.
- Corrections to the supplied text (old -> new, read on the scan; where marked also the body):
  1. `ಅಂತರಾಭರಃ` -> `ಆಂತರಾಭರಃ` (p. iv, line 24; scan shows a long initial vowel; the body commentary has `ಅಂತರಾಭರಃ`: user may check)
  2. `ಯಥಾ ಮನ್ ವಿವಸ್ವತಿ` -> `ಯಥಾ ಮನೌ ವಿವಸ್ವತಿ` (p. v; also body)
  3. `ಯುಮೃತ್ತಿಜೋ` -> `ಯುಮೃತ್ವಿಜೋ` (p. v; conjunct read ತ್ವಿ; see doubt below)
  4. `ಸ ಪೂರ್ವೋ ಮಹಾನಾಂ` -> `ಸ ಪೂರ್ವ್ಯೋ ಮಹಾನಾಂ` (p. v; also body)
  5. `ಉತ್ತಾ ಮಂದಂತು` -> `ಉತ್ತ್ವಾ ಮಂದಂತು` (p. v; also body)
  6. `ಬೇಕನಾಟನ್` -> `ಬೇಕನಾಟಾನ್` (p. v; also body)
  7. heading `ವಾಲಿಬಿಲ್ಯಸೂಕ್ತಗಳು.` -> `ವಾಲಖಿಲ್ಯಸೂಕ್ತಗಳು.` (p. v)
  8. `ಸೂಕ್ತವು - 189` -> `ಸೂಕ್ತವು— 189` (Sūkta 29, p. iv; dash only)
- Page-number notes (as printed, not changed): Sūkta 28's sub-entry (Marut groups) and Sūkta 29 both print 189. Pages never go backwards.
- Doubts for the user:
  - Sūkta 58 incipit prints `ಯುಮೃತ್ವಿಜೋ` (read on the scan, with the ು); the body has `ಯಮೃತ್ವಿಜೋ`. Kept as read on the scan, possibly a printer's slip.
  - Sūkta 67 incipit: the scan's first glyph looks like ಕ್ಯ but is the print's rough type; the body has `ತ್ಯಾನ್ನು`; kept `ತ್ಯಾನ್ನು`.
  - Line 48 `ಋಷಿದೇವತಾಭಂದಸ್ಸುಗಳು` (ಭ for ಛ): kept as read on the scan and in the supplied text (the print's ಛ and ಭ are hard to tell apart).
  - Line 24 initial vowel (see correction 1).
- Colophon: none in the scan or the supplied contents (the printer's name is not on these pages).
- `contents_en.tsv`: English, one row per parsed block; `../contents_en.json` made by `python3 publish/tools/frontmatter/make_contents_en.py 24 --end 'end of contents'`.
