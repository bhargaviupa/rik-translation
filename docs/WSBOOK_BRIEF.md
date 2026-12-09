# CHANGE OF DIRECTION (user, Dec 7 2026): no new English of the bhāṣya

No new English is made of Sāyaṇa's Sanskrit; no drafter or second reader is started. What exists in `sayana_book/en/` (Maṇḍala 1, Sūktas 1–191 as far as written, Maṇḍala 2, Sūktas 1–18; second readings through 2.17) is kept as a second layer. The book now takes **the volume's own Gist of the bhāṣya** (`python3 tools/rv/wsbook.py gists VOL` → `sayana_book/gist/volVOL.jsonl`, selected lines, never rewritten) and prints it under the units of its Ṛk. `python3 tools/rv/wsbook.py build VOL [--gist on|off] [--english on|off]` switches either layer on or off (both on by default); the Sanskrit, the transliteration and the index are always printed. The rest of this brief applies to the existing English only.

# Brief: English of Sāyaṇa's bhāṣya from the Wikisource text (Vol 11 experiment, Nov 21 2026)

Read `tools/rv/BHASHYA_BRIEF.md` rules 1, 2, 4, 5, 6 and 8 (everything in Sāyaṇa's order and nothing added or shifted; Sanskrit copied in `⟦ ⟧`, never typed; references copied; no Roman-letter Sanskrit in brackets; plain exact English). They apply unchanged. Only what differs is here.

## What is different
1. **The base is the text of sa.wikisource.org**, given to you in a task file unit by unit, each unit under its number `SBh M.S.R.U` (e.g. `SBh 1.137.2.3`: maṇḍala 1, sūkta 137, Ṛk 2, unit 3; Ṛk 0 = Sāyaṇa's introduction). You translate the **units as they stand**. It is the correct base (user, Nov 22 2026): where its spelling differs from the Ṛk, the Pada-pāṭha, another edition or ordinary Sanskrit spelling (a case ending, a nasal, a vowel length, sandhi, a missing final virāma), both forms are accurate; translate the word and make **no** NOTE and no remark. Never alter it. A `**NOTE**{question in one sentence}` is only for a real doubt of sense: a word whose meaning or construction cannot be settled, text that seems to have dropped out, a reference that contradicts the others. There is **no `## Readings` section** and no other file or web page is to be used to settle the text (do not run `sayana_ref.py`; do not search).
2. **The English file has one section per unit**: `## SBh 1.137.2.3`, in the order of the task file, each with its English (plain paragraphs only, no lists, headings or tables). Every unit gets its own English: do not merge units and do not leave one out. Where a unit is only a quoted sūtra or text, cite it with `⟦ ⟧`, then say in English what it is and what it lays down.
3. **The quotation marks on the page** (“ ” before a word of the Ṛk) mark the words of the Ṛk that Sāyaṇa is explaining; they are not part of what you cite. Cite the word itself.
4. **An earlier English draft** exists only for maṇḍala 1, sūktas 137–157, in `vol11/bhashya_en/M1_S<sss>.md`; for every other sūkta there is none and you translate from the Sanskrit alone. Where it exists: made from the volume's machine-read text (which has many misread letters) and by the Ṛk, not by the unit. You may read it as a help. You may keep a sentence of it only after you have checked that sentence against the Wikisource unit, word by word, and it says what the unit says; where the draft differs from the unit, the unit wins. Do not copy its `## Readings` or its remarks. If the draft and the unit disagree in a way that matters, that is not a NOTE: the unit is the base.
5. **Footnote marks.** A marker like `[१]` in a unit is the wiki editor's footnote reference. It is not Sāyaṇa's: leave it out of the English. The editors' notes themselves are not given to you.
6. The English is for a reader who knows English, not Sanskrit, and wants to follow everything Sāyaṇa says, the grammar included (BHASHYA_BRIEF rule 1): say which word is derived, from which root in which sense, by which suffix or rule.

## The steps for each sūkta of your task (M and S as numbers, e.g. `1 137`)
1. `python3 tools/rv/wsbook.py task M S` writes the task file and prints its path and the path of your English file.
2. Read the task file; write the English file.
3. Read each unit of your English once more against its Sanskrit, asking two questions only. (a) Does the unit say this? Anything it does not say (an accent, a rule, a reason, a gloss, an epithet) is deleted. (b) Is every word and clause of the unit rendered, `अपि`, `एव`, `यद्वा` and the alternatives included? What is missing is added.
4. `python3 tools/rv/wsbook.py check M S` until its last line is `VERIFIED`.
5. The English files go to `sayana_book/en/` (the task file names the exact path). Report: for each sūkta, the check's last line, the number of NOTEs, and anything the editor should know. **Do not commit or push; change no file but your English files; read no other file of the repository** except the two briefs, your task files and the earlier drafts named above.

## Rules found by the second readers (Nov–Dec 2026)
- **Do not explain a cited rule beyond what the unit says.** The commonest fault of drafts (9 of 12 changes in 1.18) is a parenthesis or label that explains a sūtra, vārttika or Uṇādi rule in the translator's words: "vārttika", "before the suffixes listed", "for the roots listed in that rule", a root list or parsing of your own. If Sāyaṇa quotes only the first words of a rule, translate only those words. Do not add a translator's remark of any kind ("continues in the next unit", "the rule continuing", "Here the text has the number").
- **A `च`, `अपि` or `एव` left out** is the next commonest fault. Check them in every unit.
- **Names and glosses are Sāyaṇa's:** give a proper name as the unit gives it (not a patronymic of your own), and a root's sense only as the unit gives it.
- **Rule parentheses are the main source of added words** (13 of 26 changes in 1.23). When you put a rendering of a quoted rule in parentheses, use only the words of the rule as the unit gives them: no "suffix", "ending", "vowel-initial", "possessive", "feminine" or "augment" that the rule does not contain; no invented word-division of a truncated rule; no "would otherwise be pointless". If you cannot render it from its own words, give its reference and say only what Sāyaṇa says it does.
- **Do not substitute a near-synonym for the unit's word** ("rivers" for "waters", "hidden place" for "like a cave", "contain milk" for "endowed with payas").



## Gist for Volumes 2–10 (Dec 8 2026)
Read from the review PDFs (`volN/review/volN_full_Eng.pdf`, on `main`): `python3 tools/rv/wsbook.py gists N path/to/volN_full_Eng.pdf` writes `sayana_book/gist/volN.jsonl`. Only Ṛks that have a `Gist of the Bhāṣya` heading get a gist (about 70–90 % of the Ṛks; none for Vol 1, skipped by the user). Not yet wired into `build` (the older volumes' English files lack the headings `build` reads). Known: the review PDF's running heads for some sūktas of Vol 6 are wrong (70–72, 75, 79 read as 20, 21, 22, 25, 29); the extractor does not use them.

## Gist-only books (Dec 8 2026)
`python3 tools/rv/wsbook.py build N --english off` now works for every volume that has `sayana_book/gist/volN.jsonl`, also those without a labelled volume text (2–10, 22–30): the sūktas are those between the first and last sūkta with a gist, the volume page shows `?`. Output: `volN/Rigveda_Samhita_VolN_Sayana_Bhashya.md` if the volume folder exists, else `sayana_book/book/`. Built so far (gist only): Vols 2–10, 12–21 (13, 15 from the PDF gist), 22–30; Vol 11 (with English) unchanged. Vol 22's 10 gist records filed under 2.38 are left out of its book (another session owns Vol 22's numbering).

**All books and their review lists live in `sayana_book/book/` (user, Dec 9 2026):** `Rigveda_Samhita_VolN_Sayana_Bhashya.md`, with `review_vN/ws_structure.tsv` and (English on) `ws_notes.tsv`. Nothing is written into `volN/` any more.
