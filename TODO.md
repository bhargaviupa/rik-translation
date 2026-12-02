# To do — open points that are parked on purpose

*One list at the root, so that nothing parked is forgotten. Each point says what is done for now and what remains. Add to it; do not let it grow stale: strike a point when it is settled and say where.*

**Publication of all volumes has its own list: `PUBLICATION_TODO.md`.**

## Text

1. ~~Verse differences between the reference and the Kannada edition~~ **Settled Nov 13 2026 (user):** the reference is the correct source. The user checked six differing places of Vol 17 against the printed book and all six agreed with the reference. Every difference of the supplied verse is taken as a misreading of the machine text; the reference is printed without a footnote. A footnote appears only where the editor records that the printed book really differs (`volN/data/verse_decisions.tsv`). Record of all 393 places of Vol 17: `vol17/review/verse_misreadings_settled.tsv`. **The Kannada book's verse is corrected from the reference too** (user, Nov 13 2026): only the differing words are replaced, written in the edition's spelling habit; Vol 17: 374 words in 257 verses, every one listed in `vol17/review/kannada_verse_corrections.tsv`. *Left as supplied:* 17 places where the correction would move words across a line of the verse, and the places where the supplied verse lacks a word.
2. **Spelling of the printed verse.** The reference writes इन्द्र and final म् where the edition writes इंद्र and ं, so the verse differs in spelling from the Pada-pāṭha and bhāṣya under it. *For now:* the reference as it stands. *Remains:* the user's decision whether to adapt it to the edition's habit.
3. **Other disagreements between the verse and the Pada-pāṭha, word meanings or bhāṣya** (requirement F1, second half). *For now:* listed only. *Remains:* decide whether any are printed.
4. **Questions for the editor.** Vol 17: 471 in all (`vol17/review/notes.tsv`). The user answered 67 on Nov 14 2026 (checked to about p. 120) and gave the rule that a word not matching the verse follows the verse. State in `vol17/data/decisions.tsv`: 88 decided and carried out (47 paragraphs changed), 6 answered in Latin letters and awaiting the word in script (rows 6, 11, 13, 16, 21, 60), 1 answer lost to the spreadsheet (row 15), 31 covered by the rule but not carried out (the verse's form could not be confirmed from the reference), the rest open. A published book may carry none.
5. ~~Faults found by the new structure step in Vol 17's English~~ **Repaired Nov 13 2026** (`vol17/review/repair_log.md`, last entry): two misread Bhāvārtha labels restored, two misplaced passages moved, three duplicate grammar lists set aside, word meanings of 4.17.7 supplied. *Remains:* the supplied word meanings of 4.17.7 have not been read a second time; the three set-aside grammar lists await the user's word (keep out, or print).
6. **Abbreviations.** The user decided 21 forms on Nov 14 2026 (Kṛ. U./Saṃ./Ā. are Tai. U./Saṃ./Ā.; the other proposed corrections accepted); they are in `rv/references.tsv` and are applied at every import (Vol 17: 79 places). *Remains:* the forms still listed in `vol17/review/abbreviations_to_decide.tsv` (mostly single occurrences: shortened forms, works to add to the list, garbled forms).
7. **Vol 16:** about 70 places with broken punctuation left by the removal of "as supplied" comments on Nov 12 2026. Repair, or undo that step.

## Book

8. **Layout of the pages before the preface** (user, Nov 13 2026: "it may change again later").
   *For now:* the order of requirement A2 as built in `rv/printer.py` (`front_matter`): cover, king, guru, board of scholars, present day, translation credentials, copyright and thanks, contents.
   *Remains:* the final layout and wording; the pictures and texts only the user can supply (present king and guru, credentials picture, publisher, ISBN, thanks, the user's preface); checking the typeset portrait captions against Vol 1 pp. 4–5.
9. **Length.** Volumes are not split for now; several exceed what print-on-demand printers accept (Vol 17 English review copy: about 1,780 pages). Returns when a printer and page size are chosen.
10. ~~The print's ornament line ("— : 0 : —")~~ **Settled Nov 13 2026 (user: "strays — remove"):** stray lines, the ornament line among them, are removed from both books; they are not a list for the editor, only a record (`volN/review/stray_lines_removed.tsv`).
11. **Heading of the edition's English:** "English translation", no name, until it is verified whether the text is H. H. Wilson's or adapted from it.

## Before anything is published

- **Human reading** (requirement Part J): decide who the scholar is and the size of the scholar's sample; who reads the composed Sanskrit of the grammar sections (HR3: the editor alone, or a named Sanskrit reader); whether J3.4 (the editor's decision is final, the scholar's and proof reader's findings are proposals) and J3.5 (doubled sample after an error) are accepted; how many questions a week the editor can answer, which sets the release date.
12. **Rights** (requirement H1): the Kannada edition; the reference text of the verses ("personal study only"); portraits and cover; the statement of how the translation was made.
13. **A scholar's sample** of every volume; the release standard of requirement H2.

## Building (design, `docs/DESIGN.md` §12)

14. Opus as second reader: measure on the 72 pages of `vol12/review/reader_test/`.
15. Steps B, D, E, F, G of the design: translation in the new form, editor's decisions and the release gate, the older volumes, the scan-based volumes (need the user's machine-read text for Vols 1–4, 6–10, 13), tidy-up (`OPERATING.md`, short `CLAUDE.md`).
16. ~~Move the review PDFs that still sit in `publish/out/` to their volume folders~~ **Done Nov 25 2026:** all 28 PDFs moved to `volN/review/` (Vol 13's two old builds to `vol13/legacy/`); every builder now writes its PDF there; `publish/out/` is for final copies only.
17. Branch `claude/dreamy-cerf-z4h3f4`: kept unmerged; consult when the printer takes over all volumes, then delete.
18. **Legacy English Vols 1–9 and the PDF content choice** (user, Nov 27 2026: not now). *For now:* the choice (`--without`) works for the Kannada files and for English families A and B; Vols 1–9 are not covered (Vols 6–9 are page-based, with no Ṛk headings). *Remains:* decide later whether to convert them to the current layout (REQUIREMENTS F51, PUBLICATION_TODO T21).
19. **Printed English of the edition in the PDF: default** (REQUIREMENTS F50). *For now:* nothing is left out unless named. *Remains:* the user decides whether it is left out by default.
20. **One options file for the PDFs: `pdf_options.json` at the root** (user, Dec 2 2026: "a starting point"; JSON, not TOML). *Design:* sections `all`, `eng`, `kan`, `volume.N.eng|kan`; options `embed_front_pages` (today `"embed"` in `publish/frontmatter/order.json`), `without` (the elements of `publish/tools/elements.py`, e.g. `printed_en`; today `"without"` in `pubcfg.json` or `--without`), `show_review_marks`; keys starting with `_` are notes. Strongest first: command line, volume section, `eng`/`kan`, `all`, the volume's `pubcfg.json`, built-in default; no file = today's behaviour. One loader `publish/options.py` (with `--check`, rejecting unknown names and bad JSON) read by `volbook.py`, the old builders and `build_all.py`, which prints the options in force. *Remains, to build after the other sessions have finished (shared files):* the loader; the printed English removed in the shared print step (`printfix`) so that Vols 1–10 obey `without` too (tested only as a trial on `html/vol4_full.html`: 173 blocks, one over a page turn missed; labels for Vols 4, 5, 10 differ from the tool's); the remarks that point to the dropped English removed; the default for F50 (decide); the user's answer on which print rules (bold, English in quotation bars, Kannada script in the body) become switches.
