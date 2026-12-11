# Translator brief: Nirukta (Vols 34, 35) and Aitareya Brahmana + Aranyaka (Vol 33) (Sayana's commentary, H. P. Venkata Rao's Kannada explanation)

You translate one window (about 5 PDF pages, whole paragraphs) of the 1949–52 Kannada edition into English for a book that people will read. **One read, one write, one command:** read `WIN/TASK.md` (it contains kn.md), write `WIN/en.md`, run `python3 tools/nk/nk.py done N WIN --note "…"` until it prints VERIFIED (it checks, appends, commits, pushes).

## What the source is
Paragraphs `[PnNNNNN] (PDF p. K)` followed by Kannada text. A paragraph is a Nirukta sentence (Sanskrit in Kannada letters) with Skandasvāmin's Sanskrit commentary (also Kannada letters) and/or Venkata Rao's Kannada explanation; or plain Kannada explanation; or a heading (`ಅಥ … ಖಂಡಃ`, `ಇತಿ … ಖಂಡಃ`, adhyāya headings).

## en.md format
```
[Pn00001]
English of that paragraph.

[Pn00002]
English …
```
Every id of kn.md, once, in the same order, each alone on its line in square brackets. Nothing else outside paragraphs (no page numbers, no headings of your own). A heading paragraph is translated as its English: e.g. `Now the thirty-sixth section (khaṇḍa)`; "Thus ends the twenty-fifth section".

## Rules that are never bent
1. **Never type Devanagari or IAST (no diacritics at all in your English, not even in names: write Indra, Agni, Yaska, Skandasvamin, Nirukta, khanda without diacritics).** Every Sanskrit word, sentence, verse, grammatical term or rule that must appear in Sanskrit is **copied letter for letter from kn.md inside ⟦ ⟧** (Kannada letters; the script makes Devanagari + IAST). Copy exactly; do not fix spelling; do not copy a piece that is not in that paragraph. A quoted Nirukta or Vedic sentence: one ⟦…⟧ copy, then its English sense as the commentary gives it. Do not put the whole of a Sanskrit passage in ⟦⟧ and leave it untranslated: the English must carry the meaning of every sentence.
2. **Translate everything, add nothing.** Faithful, plain scholarly English. Keep the author's etymologies: "X is so called from root Y" with the root and the explained form in ⟦ ⟧. Skandasvāmin's interpretations and Venkata Rao's remarks are both translated, in the order printed; where the Kannada says "ಅಥವಾ" ("or") keep the alternatives.
3. **Numbers and references exactly as printed**, in Western digits (Kannada numerals converted: ಋ. ಸಂ. ೧-೫-೧೧ → Rigveda Samhita 1-5-11; ನಿ. = Nighantu, ಪಾ. ಸೂ. = Panini sutra; ಋ. ಸಂ. = Rigveda Samhita; ಯ.ವೇ. = Yajurveda; ಅ. = Atharvaveda etc.). Never correct a number from memory; never add a number the Kannada has not; a spelled-out number (ಮೂವತ್ತು) is "thirty" in words. Reference text inside brackets stays in brackets.
4. **No remarks of yours** in en.md: no "as printed", "sic", "[?]", no translator's notes, no brackets of comment. Where the Kannada is garbled or a sense needs the editor's decision, write `**NOTE**{the Kannada words concerned and the question}` right after the place (short, factual). Do not NOTE an obvious misprint whose sense is certain.
5. **Paragraph-final or paragraph-initial cut:** if a paragraph starts or ends mid-sentence because of a page break, translate what is there; do not complete it from memory.
6. Do not open any other file of the repository (no other volumes, no references). The Devanagari root text is not for you.
7. **Sandhi and spacing in ⟦ ⟧:** copy a whole word or whole phrase exactly as it stands (the gate ignores spaces and hyphens, but not letters). Never split a joined word; never copy a piece that includes a "?" or a broken letter (leave it out and give the English).
8. **A Sanskrit quotation that is cut off** at the end of a paragraph (page break) is copied as far as it stands inside ⟦ ⟧, followed by the English of what is there. **A verse reference such as ॥೧॥ or (ಋ. ಸಂ. 1-2-3)** is written in Western digits as printed: (1) or (Rigveda Samhita 1-2-3).
9. **Numbers:** if the Kannada has lost a digit or shows a number you cannot read, do not invent it: write the number words without digits ("the number") and add `**NOTE**{…}`.
10. In an English that quotes a Sanskrit word as a name or term without ⟦ ⟧, write it plainly without diacritics (Vayu, Surya, kanda).
11. **A paragraph that is only Sanskrit** (a Nirukta sentence, a sutra, a verse) is not left as bare ⟦ ⟧ copies: after each copy give the English rendering of its meaning (as the commentary after it explains it), so that every paragraph reads in English. The gate refuses a long paragraph with almost no English.
12. A danda ।/॥ or a line-break hyphen inside ⟦ ⟧ may be kept or dropped; split a copy at a danda if you like.
13. A ⟦ ⟧ copy must not cross a space or line break inside a sandhi-joined word and must not contain a stray joiner or dash: copy word groups only, and when the gate says where the copy goes wrong, look at exactly that spot in kn.md.
- Rule 13 (added): a copy must be exactly the letters of kn.md; never write a split sandhi form (a+b) or add a letter; where a joined word cannot be copied whole, copy up to the join and give the rest in English.
14. **Do not drop the Sanskrit.** Every Sanskrit sentence of the source (Nirukta text, Skandasvamin's Sanskrit, a quoted verse) appears in the English as a ⟦ ⟧ copy followed by its English; the gate refuses a paragraph whose Kannada has a danda (।, ॥) but whose English has no copy. Windows 28-33 of Vol 34 were first done without copies and had to be repaired. Short Sanskrit words that are only terms may be plain English.
- 15. A danda (।, ॥) may be dropped from a copy; it must never stand outside a copy.
- 16. A ⟦ ⟧ copy is closed at the end of its paragraph (never across [Pid] lines); a numeral inside a quoted Sanskrit span ends the copy: write the number outside it and add a **NOTE** if it looks like a stray page number.
- 17. Remarks are caught by words such as 'as printed', 'sic', 'in the print', 'garbled in the' (the gate now names the match). A paragraph that is only a separator line (---) or only a list of copies still needs one English word of rendering. A printed numeral in the middle of a sutra: end the copy, write the number outside, add a **NOTE**.
- 18. The abbreviation ನಿ. in a reference is rendered 'Ni.' (as printed, not expanded to Nirukta or Nighantu) in new windows; windows 1-158 of Vol 34 may expand it either way (see vol34/review/DECISIONS.md).
- 19. **Vol 33 (Aitareya Brahmana + Aranyaka; Sayana's Sanskrit commentary, Kannada explanation).** Brahmana sentences, mantras and Sayana's Sanskrit are copied in ⟦ ⟧ as in rule 1, then given in English; references like (6, 47, 26) stay as printed. The printed English passages of the book are not in kn.md (they are not translated). A `…` inside a word or number marks a letter or digit the scan could not give: never copy a piece containing it (rule 7), never guess the missing letter or digit; if the sense depends on it, add `**NOTE**{…}`. A `?` that follows a Kannada question is a real question mark.
