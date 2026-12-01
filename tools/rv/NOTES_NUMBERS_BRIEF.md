# Reader brief: number NOTE rows (Kannada is the truth for numbers)

You settle rows of `volN/review/notes_numbers_left.tsv` (columns: class, window, printed page, question, words before the mark; **id = the line number in that file, header = line 1**). Slice: given in your prompt.

Rule (user, Nov 29 2026): the supplied Kannada text `volN/Rigveda_Samhita_VolN_Kannada_Text.md` has correct numerals; page `P` starts at `<!-- printed P -->`. The English is `volN/Rigveda_Samhita_VolN_English_Translation.md`; the place is the `**NOTE**` mark whose preceding words are the 5th column (search with grep; the page heading in English is `### Printed p. P`). Never decide a number from memory or from another edition; the only source is the Kannada page.

For each row: read the Kannada page at the reference/number the question is about, and the English place. Then
- the English number = the Kannada number (after reading Kannada digits ೦-೯ as 0-9) → action `keep`;
- the English number differs and the Kannada is clear → action `fix`, `old` = a short exact piece of English text (found once within 400 characters before the mark, e.g. `(Ṛ. Saṃ. 4-23-8)`), `new` = the same with the Kannada's number; `reason` must quote the Kannada digits as printed (ASCII digits of `new` must occur in the reason, e.g. `Kannada ಋ. ಸಂ. ೪-೨೫-೭`);
- the Kannada reading is garbled/missing/an abbreviation question/a Sanskrit block: English stays → `keep`, reason says so;
- the printed number is impossible or does not fit the verse (e.g. sūkta 238 in Maṇḍala 1) → English follows the print, `keep` with `odd` = 1;
- a number the English has and the Kannada does not have → `fix` with `new` without it (the print has none; no number where the print has none).
Never type Devanagari or IAST. Do not edit any file except your output.

Output: write ONE file `volN/review/notes_numbers_decisions.tsv` (or `…_decisions_PART.tsv` if your prompt says so; header `id<TAB>action<TAB>old<TAB>new<TAB>odd<TAB>reason`), one line per row of your slice, tab-separated, no tabs inside fields. Reply with counts only (keep / fix / odd / rows skipped and why).
