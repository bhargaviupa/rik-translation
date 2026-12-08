# Marks of the sections in the .md files (user, Dec 7 2026: use what is there for the majority of volumes, as in Vol 17, and improve it)

The form of Vols 11, 13, 16–30 (`## Sūkta`, `#### Ṛk N`, `##### section title`) is the standard. Older volumes (1–10, 12, 14, 15) are brought to it by an adapter, never by a second form in the print step.

## Rules (improvements over the present form)
1. **Levels:** `## Sūkta N (Maṇḍala M)` · `#### Ṛk M.S.R` · `##### <section title>` · `### Printed p. N` (page heading).
2. **The Ṛk heading carries the full number** `Ṛk M.S.R` (now `Ṛk N`; the print needs M.S.R and gets it from the sūkta heading and `pubcfg.json`, which is the guess to be removed).
3. **A section starts at its `#####` title and ends at the next heading of level 2–5.** A page heading (`###`) never ends a section: the text after it continues the section. Therefore no section may begin without a title.
4. **One vocabulary of titles** (the Vol 17 forms): `॥ संहितापाठः ॥ (Saṃhitā-pāṭha)`, `॥ पदपाठः ॥ (Pada-pāṭha)`, `॥ सायणभाष्यम् ॥ (Sāyaṇa-bhāṣya)`, `Gist of the bhāṣya`, `Anuvāda`, `English translation`, `प्रतिपदार्थ (Pratipadārtha)`, `भावार्थ (Bhāvārtha)`, `विशेषविषयगळु (Special Topics)`, `Grammar (Vyākaraṇa-prakriyā)`, `Particulars` (the details of a sūkta). Variants now in the files (`Grammar`, `Printed English`, `Particulars of the sūkta`, `Anuvāda (Kannada)`, `English translation (H. H. Wilson)` …) are written in the one form.
5. **Nothing stands between a Ṛk heading and its first section** (today: 8 places in Vols 11–30 have text there), and **no "(continued)" Ṛk headings** (11 places): a page turn inside a Ṛk is a page heading, not a new Ṛk.
6. **A section stands once per Ṛk** (Anuvāda, Gist and English excepted: several paragraphs under one title are one section). A second Sāyaṇa block, word-meaning or Special-Topics title inside one Ṛk is joined to the first or told apart by its own title ("Sāyaṇa-bhāṣya (continued)" is not allowed: it is the same section).
7. **A section that the printed book does not have is absent**, never empty. The per-Ṛk gap list comes from this.
8. **Grammar:** always the title `Grammar (Vyākaraṇa-prakriyā)`, one section per Ṛk, its end is the next title or heading. Volumes with no grammar in the print (18–30, user checked) have no such title.

## Check (free)
`python3 tools/rv/sections_check.py N [N …] [--list]` reads the English file and lists: old-form Ṛk headings, continuation headings, unknown titles, a section twice in a Ṛk, text between a Ṛk heading and its first section, Ṛk numbers out of sequence. Result of Dec 7 2026 on Vols 11, 13, 16–30: Ṛk heading not of the form M.S.R: all of them (this rule is new); continuation headings 11 volumes; text before the first section 8 volumes; a section twice in one Ṛk: Sāyaṇa 15 volumes, Special Topics 11, Word Meaning 13, Pada 8, Purport 8, Grammar 3 (the lists are in the script's `--list`). No unknown titles in the standard volumes.

## Print step
`rikprint.py` reads these marks first; the label guessing stays only as a fallback for volumes not yet brought to the standard. The Kannada text keeps its own labels (`rv structure`).
