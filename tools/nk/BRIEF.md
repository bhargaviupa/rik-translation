# Translator brief: Nirukta (Yāska, with Skandasvāmin's commentary and H. P. Venkata Rao's Kannada explanation)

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
