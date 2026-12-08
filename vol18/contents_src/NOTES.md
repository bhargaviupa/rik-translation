# Vol 18 contents source (2026-11-28)
- `contents_scan.pdf`: the user's scan of the printed contents, 10 pages = printed pp. xvii–xxvi (sūktas IV.19–58 and V.1–8; the whole contents, from the heading `ವಿಷಯಾನುಕ್ರಮಣಿಕೆ` to the closing line and ornament on p. xxvi). Nothing of the contents is missing from the PDF. p. xvii carries no page signature.
- `contents_kn.md`: from the contents of `html/rig_18.md` (lines 685–1081, the later pages as HTML tables), compared line by line with the 10 scan pages (entries, every page number, every sūkta number); doubtful letters re-read at 300 dpi. Where the scan's type is ambiguous (the bold face shows ತ್ವ like ಶ್ವ, ಕ like ಕೆ) the reading follows the body of the volume (`Rigveda_Samhita_Vol18_Kannada_Text.md`), noted below. Page numbers: all 194 agree with the scan (the supplied OCR had none wrong).
- Entries: 248 blocks = 48 sūktas (19–58 of Maṇḍala IV, 1–8 of Maṇḍala V) + 194 items + 6 headings (end of 6th Adhyāya, 7th Adhyāya heading, end of 7th, 8th heading, end of Maṇḍala IV, Maṇḍala V). Pages 1–849.
- Printed lines that are not entries and are left out: column head `ಪುಟಸಂಖ್ಯೆ`, page signatures xvii–xxvi, `॥ ಶ್ರೀಃ ॥`, the ornaments, the closing line `ವಿಷಯಾನುಕ್ರಮಣಿಕೆ ಸಮಾಪ್ತವು.` (left out because the parser would take it for a second start; the old json had it as "End of the table of contents"). Closing marker `<!-- end of contents -->` is not print.
- Entries of three or more printed lines are written as ONE line in `contents_kn.md` (the parser joins at most two lines): line 18 (3 lines; the old json had it split in two rows, the first without a page), 59 (3), 210 (3; old json split in two rows, the first without a page), 264 (5 lines: the lead line and the long item, joined).
- No colophon in the scan. The supplied text's title page: "ಶ್ರೀ ಶಾರದಾ ಪ್ರೆಸ್, ಮೈಸೂರು" (Printed at Sree Sharada Press, Mysore, 1952); the preface is dated 12-11-52.

## Corrections to the supplied text (old → new, line of contents_kn.md, printed page)
1. ಅವಾಸ್ಯಜಂತ → ಅವಾಸೃಜಂತ (2, xvii; body has ಅವಾಸೃಜಂತ)
2. ತುರ್ವಿತಿ → ತುರ್ವೀತಿ (9, xvii)
3. ಕನೈಯ → ಕನ್ಯೆಯ (10, xvii)
4. ಪೌರ್ಣಮಾನಿಯ → ಪೌರ್ಣಮಾಸಿಯ (6, xvii)
5. ಆಗ್ರು → ಅಗ್ರು (10, xvii; the bold initial is the same letter as in ಅಗ್ರೂ line 72)
6. ಧಾಯಾಮಂತ್ರದ → ಧಾಯ್ಯಾಮಂತ್ರದ (21, xvii)
7. ಉಕ್ಕದ → ಉಕ್ಥದ (39, xviii)
8. ಆ ಯಾಶ್ವಿಂದ್ರಃ → ಆ ಯಾತ್ವಿಂದ್ರಃ (34, xviii; ತ್ವ/ಶ್ವ ambiguous in the type, body ಆ ಯಾತ್ವಿಂದ್ರ)
9. ಕೆಕ್ಷೀವಾನ್ → ಕಕ್ಷೀವಾನ್ (53, xviii; ಕ/ಕೆ ambiguous in the bold type, body ಕಕ್ಷೀವಾನ್)
10. ಆ ಶೂ ನ ಇಂದ್ರ → ಆ ತೂ ನ ಇಂದ್ರ (78, xix)
11. ಕನೀನಿಕ → ಕನೀನಿಕೆ (81, xix)
12. ಅನಶ್ಲೋ → ಅನಶ್ವೋ (91, xx)
13. ಉತೋ ಹಿ ನಾಂ → ಉತೋ ಹಿ ವಾಂ (95, xx)
14. ದಧಿಕ್ರಾತ್ವ ಇದು → ದಧಿಕ್ರಾವ್ಣ ಇದು (102, xx)
15. ಪುರುಮಾಳ್ಯ … ಅಜಮೀಳ್ವರ → ಪುರುಮೀಳ್ಹ … ಅಜಮೀಳ್ಹರ (118, xxi)
16. ಪೂರ್ವೆತಿಹಾಸ → ಪೂರ್ವೇತಿಹಾಸ (129, xxi)
17. ಇದಂ ವಾಮಾಸ್ಯೆ → ಇದಂ ವಾಮಾಸ್ಯೇ (134, xxi)
18. ಇದಮು ತೃಪ್ತುರುತಮಂ → ಇದಮು ತ್ಯತ್ಪುರುತಮಂ (146, xxii)
19. ನವಗ್ಯ, ದಶಗ್ಯ → ನವಗ್ವ, ದಶಗ್ವ (150, xxii)
20. ಸವಿತೃವೇದತೆಯ → ಸವಿತೃದೇವತೆಯ (157, xxii)
21. ತಾದಾತ್ಮ → ತಾದಾತ್ಮ್ಯ (159, xxii) and ತಾದಾತ್ಮಭಾವ → ತಾದಾತ್ಮ್ಯಭಾವ (168, xxiii)
22. ಆದಿತಿಯು → ಅದಿತಿಯು (171, xxiii)
23. ಚತ್ವಾರಿಕೃಂಗಾಃ → ಚತ್ವಾರಿಶೃಂಗಾಃ (197, xxiv; the other occurrence, line 196, was already ಶೃ)
24. ಮಂಡಲದ್ರವ್ಯವಾದ → ಮಂಡಲದ್ರಷ್ಟೃವಾದ (203, xxiv)
25. ಆಧ್ಯಗ್ನಿಃ → ಅಬೋಧ್ಯಗ್ನಿಃ, and the sūkta number `೧.` added (218, xxiv)
26. ಕಾರಂ ಮಾತಾ ಯುವತಿಃ → `೨.` ಕುಮಾರಂ ಮಾತಾ ಯುವತಿಃ (number added; 223, xxiv)
27. ಹವ್ಯನಾಳಗ್ನಿರಜರಃ → ಹವ್ಯವಾಳಗ್ನಿರಜರಃ (245, xxv; body ಹವ್ಯವಾಳ)
28. ಯತ್ರ ವೇತ್ತ → ಯತ್ರ ವೇತ್ಥ (254, xxv)
29. ಶ್ವಾಮಗ್ನ ಋತಾಯವಃ → ತ್ವಾಮಗ್ನ ಋತಾಯವಃ (261, xxvi); ಶ್ವಾಮಗ್ನೇ ಮಾನುಷೀಃ → ತ್ವಾಮಗ್ನೇ ಮಾನುಷೀಃ (263, xxvi) (ತ್ವ/ಶ್ವ ambiguous in the type; body has ತ್ವಾಮಗ್ನ ಋತಾಯವಃ, ತ್ವಾಮಗ್ನೇ ಮಾನುಷೀಃ)
30. Word spaces closed where the print has none: ಪತ್ನಿ ಯಾದ (20), ಅಗ್ನಿ ಯು (141), ಅಗ್ನಿ ಯ (187), ಅಗ್ನಿ ದೇವತೆಯ (208); and `ಸಹರಕ್ಷ(ರಕ್ಷೋಹಾಗ್ನಿ)`, `ಕವ್ಯವಾಹನನೆಂದೂ,ಯಜ್ಞಾದಿ` spaced (264).
31. Removed: the stray word `ಪ್ರಕಟಿಸಿರಿ` (supplied text, after p. xxvi's head; not in the scan; the old json had it as the entry "Publish (it)").
Total: 29 numbered corrections (about 33 words) plus items 30–31.

## Misprints kept as printed (the user decides)
- Line 165 (p. xxiii): printed page **389** for the entry "Roth and Max-Muller on the original form of Aditi"; between 588 and 590, so expected 589 (the parser's one backward step).
- Line 199 (p. xxiv): `ನಿರ್ವಡನವು` printed (expected ನಿರ್ವಚನವು, as in lines 186, 195, 196).
- Line 200 (p. xxiv): `ದಿಶೇಷಾರ್ಥವಿವರಣೆ` printed (expected ವಿಶೇಷಾರ್ಥವಿವರಣೆ).
- Line 78 (p. xix): the sūkta line ends `ಸೂಕ್ತವು--` (two hyphens in the supplied text; the print has a dash).
- Not misprints, as printed: ಮೂವತೊಂಭತ್ತನೆಯ (39th, line 100), ನಲವತ್ತ ಮೂರನೆಯ (line 117, with a space), ಅಗ್ರು (line 10, p. xvii) against ಅಗ್ರೂ (line 72, p. xix); pages 469, 469 (lines 128–129) and 805, 805 and 683, 683 repeat legitimately (two entries on one page); ವಿಲ್ಸನ್ (line 230) against Wilson (line 110), Roth, Max-Muller in Latin letters as printed.

## Doubts (readings, not wrong numbers)
- The type of the scan shows ತ್ವ and ಶ್ವ alike and ಕ like ಕೆ; the readings of lines 34, 53, 261, 263 follow the body of the volume (see corrections 8, 9, 29).
- Line 5 (and the title of §19): `ಸೂಕ್ಷ್ಮಪರಿಚಯ` (as in Vol 17's contents), read at 300 dpi.
- Line 148 `೧೬` (sixteen): the digits are printed as `೧೬`; read as 16.
- Line 175 `೭೨` (72nd sūkta of Maṇḍala X): read as 72 (the Ṛgveda has X.72 on the creation).
- Sūkta incipits that are shorter forms of the body's first words (the body prints the full verse): ತದ್ದೇವಸ್ಯ ಸವಿತುಃ (body ತದ್ದೇವಸ್ಯ ಸವಿತುರ್ವಾರ್ಯಂ), ನಕಿರಿಂದ್ರ ತ್ವತ್, ಕ ಉ ಶ್ರವತ್ಕತಮಃ, ಪ್ರ ಋಭುಭ್ಯೋ ದೂತಂ, ದಧಿಕ್ರಾವ್ಣ ಇದು: kept as printed; every other incipit occurs in the body.

## Differences of `contents_en.json` from the old one (old: 252 rows from the supplied text, in git)
- 248 rows now. Removed: "Publish (it)" (the stray ಪ್ರಕಟಿಸಿರಿ), "End of the table of contents" (closing line, not an entry), and the second half of two split entries (old 708 and 962 became one row each with the first line: now lines 18 and 210), plus the two sūkta-and-first-item merges: old 971 "The first sūkta ⟦ಆಧ್ಯಗ್ನಿಃ⟧: the application…" is now a sūkta row (218) and an item row (219).
- The old json's entries without a page (the 3 the dispatcher counted: the heads of the split 3-line entries, old src 707 and 961, and one more) are now complete entries; every entry has a page.
- Incipits: ⟦ಅವಾಸ್ಯಜಂತ⟧ → ಅವಾಸೃಜಂತ; ⟦ಆ ಯಾಶ್ವಿಂದ್ರಃ⟧ → ಆ ಯಾತ್ವಿಂದ್ರಃ; ⟦ಆ ಶೂ ನ ಇಂದ್ರ⟧ → ಆ ತೂ ನ ಇಂದ್ರ; ⟦ಅನಶ್ಲೋ ಜಾತಃ⟧ → ಅನಶ್ವೋ ಜಾತಃ; ⟦ಉತೋ ಹಿ ನಾಂ⟧ → ಉತೋ ಹಿ ವಾಂ; ⟦ದಧಿಕ್ರಾತ್ವ ಇದು⟧ → ದಧಿಕ್ರಾವ್ಣ ಇದು; ⟦ಇದಂ ವಾಮಾಸ್ಯೆ⟧ → ಇದಂ ವಾಮಾಸ್ಯೇ; ⟦ಇದಮು ತೃಪ್ತುರುತಮಂ⟧ → ಇದಮು ತ್ಯತ್ಪುರುತಮಂ; ⟦ಆಧ್ಯಗ್ನಿಃ⟧ → ಅಬೋಧ್ಯಗ್ನಿಃ; ⟦ಕಾರಂ ಮಾತಾ ಯುವತಿಃ⟧ → ಕುಮಾರಂ ಮಾತಾ ಯುವತಿಃ; ⟦ಶ್ವಾಮಗ್ನ ಋತಾಯವಃ⟧ → ತ್ವಾಮಗ್ನ ಋತಾಯವಃ.
- Words: ⟦ಕನೀನಿಕ⟧ → ⟦ಕನೀನಿಕೆ⟧; ⟦ನವಗ್ಯ⟧/⟦ದಶಗ್ಯ⟧ → ⟦ನವಗ್ವ⟧/⟦ದಶಗ್ವ⟧; ⟦ಚತ್ವಾರಿಕೃಂಗಾಃ⟧ → ⟦ಚತ್ವಾರಿಶೃಂಗಾಃ⟧; ⟦ಯತ್ರ ವೇತ್ತ ವನಸ್ಪತೇ⟧ → ⟦ಯತ್ರ ವೇತ್ಥ ವನಸ್ಪತೇ⟧; ⟦ಶ್ವಾಮಗ್ನೇ ಮಾನುಷೀಃ⟧ → ⟦ತ್ವಾಮಗ್ನೇ ಮಾನುಷೀಃ⟧; ⟦ಹವ್ಯನಾಳಗ್ನಿರಜರಃ⟧ → ⟦ಹವ್ಯವಾಳಗ್ನಿರಜರಃ⟧. Purumīḷha/Ajamīḷha (ಪುರುಮೀಳ್ಹ, ಅಜಮೀಳ್ಹ) now read from the print (the supplied text had ಪುರುಮಾಳ್ಯ, ಅಜಮೀಳ್ವ).
- English: names of the seer "Āgru" → "Agru" (line 10, as printed), "Kakṣīvān" now ⟦ಕಕ್ಷೀವಾನ್⟧ (was plain), "Dhāyyā"; the old rows 1068 (long entry) now keeps ⟦ಸಹರಕ್ಷ⟧ and ⟦ರಕ್ಷೋಹಾಗ್ನಿ⟧ as two words; "The sixth adhyāya is concluded", "The seventh adhyāya is concluded.", "Here the fourth maṇḍala ends" reworded to "The Sixth Adhyāya ends." etc.; sūktas of the Fifth Maṇḍala are now numbered rows ("2. The second sūkta, beginning ⟦…⟧") like the others (old: "The second sūkta, beginning …—"); the English of entries is otherwise re-written to the style of Vols 4/28–30 ("seer", "Adhyāya", "Aṣṭaka"), not word-for-word the old.

## For the dispatcher
- Sūkta rows of the Fifth Maṇḍala carry Kannada numbers ೧–೮ (printed `೧.`–`೮.`); the English rows say "1. The first sūkta…" through the tool; the print has no "Maṇḍala V" in the number, so the heading row "The Fifth Maṇḍala." (line 202) carries that.
- The scan has no 6th-Adhyāya heading before sūkta 19 (the volume begins in the middle of the 6th Adhyāya); only its end line.
