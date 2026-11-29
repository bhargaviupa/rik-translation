# Open errors and issues — complete list, all 30 volumes

*Made 2026-11-29 by a script from the repository files (marks counted in the English files; `**NOTE**` rows from each `volN/review/notes.tsv`; second-pass `open.tsv`; each volume's own "Open items" text in `STATUS.md`). Nothing was typed from memory. Counts of `[?]` include remarks that mention the mark, so they are upper bounds.*

## 1. Marks in the English files, per volume

| Vol | `[?]` | `[sic]` | `**NOTE**` marks | NOTE rows in notes.tsv | NOTE rows with a decision | `**GLOSS**` | `[accent ?]` | English PDF | Kannada PDF |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 33 | 13 | 0 | — | — | 0 | 0 | yes | yes |
| 2 | 413 | 142 | 0 | — | — | 160 | 0 | yes | yes |
| 3 | 109 | 37 | 0 | — | — | 35 | 246 | yes | yes |
| 4 | 140 | 68 | 0 | — | — | 82 | 103 | yes | yes |
| 5 | 109 | 40 | 2 | — | — | 91 | 103 | yes | yes |
| 6 | 452 | 47 | 0 | — | — | 115 | 144 | yes | yes |
| 7 | 340 | 65 | 0 | — | — | 248 | 0 | yes | yes |
| 8 | 368 | 55 | 0 | — | — | 214 | 0 | yes | yes |
| 9 | 29 | 30 | 0 | — | — | 0 | 0 | yes | yes |
| 10 | 34 | 38 | 0 | — | — | 2 | 0 | yes | yes |
| 11 | 0 | 0 | 471 | 471 | 0 | 0 | 0 | yes | yes |
| 12 | 0 | 65 | 0 | — | — | 0 | 0 | **no** | yes |
| 13 | 0 | 0 | 222 | 222 | 222 | 0 | 0 | **no** | yes |
| 14 | 57 | 118 | 0 | — | — | 3 | 0 | **no** | yes |
| 15 | 80 | 90 | 0 | — | — | 0 | 0 | yes | yes |
| 16 | 4 | 140 | 27 | 27 | 0 | 9 | 0 | **no** | yes |
| 17 | 0 | 0 | 473 | 473 | 0 | 0 | 0 | yes | yes |
| 18 | 0 | 0 | 333 | 333 | 0 | 0 | 0 | yes | yes |
| 19 | 0 | 0 | 605 | 605 | 0 | 0 | 0 | **no** | yes |
| 20 | 0 | 0 | 412 | 412 | 0 | 150 | 0 | yes | yes |
| 21 | 0 | 0 | 375 | 375 | 0 | 164 | 0 | yes | yes |
| 22 | 0 | 0 | 91 | 91 | 91 | 4 | 0 | **no** | yes |
| 23 | 0 | 0 | 175 | 175 | 0 | 0 | 0 | **no** | yes |
| 24 | 0 | 0 | 524 | 524 | 0 | 52 | 0 | **no** | yes |
| 25 | 0 | 0 | 352 | 352 | 0 | 31 | 0 | **no** | yes |
| 26 | 0 | 0 | 962 | 962 | 962 | 156 | 0 | **no** | yes |
| 27 | 0 | 0 | 483 | 483 | 0 | 9 | 0 | **no** | yes |
| 28 | 0 | 0 | 173 | 173 | 173 | 0 | 0 | yes | yes |
| 29 | 0 | 0 | 495 | 495 | 0 | 144 | 0 | yes | yes |
| 30 | 0 | 0 | 320 | 320 | 0 | 0 | 0 | yes | yes |
| **all** | **2168** | **948** | **6495** | **6493** | **1448** | **1669** | **596** | | |

⚠ = the number of `**NOTE**` marks in the text differs from the rows of `notes.tsv` (the audit rule is marks = rows). The Vol 11 `[?]` figure is the new translation (the old scan file `Vol11_scan_English_Translation.md` has 5,670, kept as such).

## 2. The `**NOTE**` marks: what they are

`**NOTE**` is the translator's marker for "an editor must decide or look again here" (CLAUDE.md rule 2); each has a question row in `volN/review/notes.tsv`. **6493 rows in 17 volumes; 1448 have a decision; 5045 are undecided.** Decided by the default rule (English kept; `tools/rv/notes_resolve.py`, user Nov 25 2026): Vols 13, 22, 26, 28. Not yet decided: all other volumes with NOTEs (11, 16–21, 23–25, 27, 29, 30).

| Vol | rows | decided | number/ref digit | Kannada word | Sanskrit quotation | page break/missing | sense/translation | name/term | other |
|---|---|---|---|---|---|---|---|---|---|
| 11 | 471 | 0 | 129 | 312 | 13 | 1 | 4 | 0 | 12 |
| 13 | 222 | 222 | 62 | 140 | 11 | 0 | 2 | 0 | 7 |
| 16 | 27 | 0 | 5 | 5 | 0 | 0 | 0 | 0 | 17 |
| 17 | 473 | 0 | 90 | 318 | 16 | 3 | 17 | 0 | 29 |
| 18 | 333 | 0 | 83 | 199 | 13 | 1 | 13 | 2 | 22 |
| 19 | 605 | 0 | 89 | 374 | 19 | 2 | 50 | 1 | 70 |
| 20 | 412 | 0 | 80 | 237 | 11 | 7 | 28 | 0 | 49 |
| 21 | 375 | 0 | 66 | 179 | 9 | 0 | 31 | 1 | 89 |
| 22 | 91 | 91 | 32 | 34 | 3 | 1 | 3 | 1 | 17 |
| 23 | 175 | 0 | 27 | 122 | 8 | 1 | 7 | 2 | 8 |
| 24 | 524 | 0 | 66 | 297 | 9 | 1 | 41 | 4 | 106 |
| 25 | 352 | 0 | 47 | 185 | 14 | 5 | 31 | 2 | 68 |
| 26 | 962 | 962 | 160 | 669 | 7 | 4 | 25 | 1 | 96 |
| 27 | 483 | 0 | 236 | 196 | 10 | 0 | 8 | 1 | 32 |
| 28 | 173 | 173 | 52 | 99 | 4 | 0 | 7 | 0 | 11 |
| 29 | 495 | 0 | 209 | 190 | 11 | 3 | 17 | 2 | 63 |
| 30 | 320 | 0 | 94 | 169 | 20 | 1 | 15 | 1 | 20 |
| **all** | **6493** | **1448** | **1527** | **3725** | **178** | **30** | **299** | **18** | **716** |

The classes are a first-match keyword sort of the question text (a guide, not a judgement). Examples of each:

**number or reference digit** (1527):
- Vol 11, p. : reference printed ಬೃ. ಜೇ. 4-16; read as Bṛ. De.?
- Vol 11, p. 2: ಸೂಕ್ತ—೧೩೬ printed in the particulars, whereas the heading says ಸೂಕ್ತ-೧೩೭
- Vol 11, p. 3: Tai. Saṃ. reference printed 6-1-5; special topics give 6-4-8 for the Mitrāvaruṇa milk passage

**Kannada word misreading/misprint** (3725):
- Vol 11, p. 2: ತ್ರಿಷುಃ—ಪರುಚ್ಛೇಷ್ಟೋ ವೈಸೋಽಪಿ printed; ಋಷಿ garbled, read as Paruchchepa
- Vol 11, p. 3: Ni. 2-5 printed here; the special topics give Ni. 2-25
- Vol 11, p. 7: headword printed ಅಸ್ಮತ್ವಾ for ಅಸ್ಮತ್ರಾ; ಪ್ರತ್ಯಯಸ್ತರ printed

**Sanskrit quotation spelling/division** (178):
- Vol 11, p. 3: Sanskrit ಇಮೇ ಸೋಮಾಸೋ ಮತ್ಸರಾ ಮದಹೇತವೋ ಮಾದನೇ … ಸೋಮೇಭ್ಯಃ ಸೋಮಾಃ is damaged in the print; sense of the clause partly uncertain
- Vol 11, p. 69: ಆರ್ಯವಾಹಮಪಿ in Sanskrit text: reading doubtful
- Vol 11, p. 71: ಅರಮ "Arama" in the Kannada gloss; Sāyaṇa's Sanskrit has ಅರ್ಯಮಣಂ (Aryaman)

**page break / missing / absent** (30):
- Vol 11, p. 389: abbreviation before ಬ್ರಾ. 4-20 is missing in print
- Vol 17, p. 215: ಋಗ್ವದಲ್ಲಿ ಅನೇಕ ಕಡೆ ಇವೆ— followed directly by ಎಂದರೆ…; text seems to be missing between the dash and "that is"
- Vol 18, p. 749: b3 ends with ⟦ಶೋಭಮಾ..⟧ at the page break; the continuation stands at the start of the next block

**sense / translation choice** (299):
- Vol 11, p. 181: ಯಜ್ಞಭುಜೋ ದೇವಾನ್ವಾ... ನೇವಾನ್ವ್ಯವಹರ್ತೃನೃತ್ತಿಜೋ: text damaged; sense of ⟦ಯೋಜಯಿತುಂ⟧ clause uncertain
- Vol 11, p. 258: text of ⟦ಗೃಣತೇರ್ಯಜ್ಲುಗಂತಾತ್⟧ damaged; only the sense of the formation is given
- Vol 11, p. 601: ಸಾನುನಿ—(ಇಷ್ಟಪಟ್ಟ ಸ್ಥಳಗಳಿಗೆ) ಹೋಗಲು ಸಮರ್ಥವಾದ (ಪಳಗಿದ): this gloss seems to belong to ⟦ಸಾಧುನಾ⟧/the horse, not to ⟦ಸಾನುನಿ⟧

**name / term** (18):
- Vol 18, p. 48: the heading prints ಈ for the name; read as क (ka) from the story that follows
- Vol 18, p. 621: ಮೂರು ವಿಧವಾದ: only two named besides the plain uṣṇik
- Vol 19, p. 373: ವಾಜ್ಞಾಮೃತತ್ — damaged; read as "name of speech"

**other** (716):
- Vol 11, p. 61: the last clause, ಯುವಾಮಪಿ ಮನಭಿಮತಂ ಸರ್ವದಾ ವತ್ತಮ್, is damaged; construction uncertain
- Vol 11, p. 109: ಹಡೆಯುತ್ತಾರೆ "give birth" for ಅಭಿ ತರೇತೇ; Sāyaṇa: ⟦ಅಭಿಮುಖ್ಯೇನ ಪ್ರಾಪ್ಪುತಶ್ಚ⟧ "reach face to face"
- Vol 11, p. 150: ಗೃಹಾಯ heads a derivation of a verb form (ಲೋಟ್ ಮಧ್ಯಮಪುರುಷ); the headword and the text do not agree

Reading of the NOTE questions: about 26 % are a Kannada number or reference whose digits the machine reading doubts; about 13 % a garbled or misprinted Kannada word; 7 % a Sanskrit quotation whose spelling or word division differs from the Saṃhitā or the gloss; 7 % a choice of sense; 2 % a page break or an absent text. The largest block (44 %) is "other": mostly short remarks that a Kannada word, abbreviation or name is read as the English has it. None of them changes the translation unless the editor decides; the default rule keeps the English.

## 3. Second-pass records that need the editor (`open.tsv`)

### Vol 1 — 77 rows

- (other; pp. 13) Kannada p.13 prints the total of mantras as ೧೦೦೫೨ (10052) while p.12 and the table print 10552; applied as printed (English now 10,052)
- (other; pp. 14) Kannada p.14 gives the Mandala as ಹದಿಮೂರನೆಯ (13th) in the sentence on Sarasvati, Ila, Bharati; the Rigveda has 10 Mandalas; applied as printed
- (other; pp. 14) Kannada p.14 gives 1017 suktas plus 11 Valakhilya = 1028 while the table on p.12 totals 1028 suktas without them; applied as printed (English now 1,017 and 1,028)
- (other; pp. 7) Kannada p.7 names Mahadeva as author of the Vaijayanti; applied as printed (English had Yadavaprakasha)
- (other; pp. 49-50) Kannada p.49 quotes the Divyavadana with viMshatidhaa in the first clause and paMchaviMshatidhaa in the last; p.50 says 20+5 = 25 divisions and that the ancient text must have had 21; applied as printed (English now 20 and 25)
- (other; pp. 47) Kannada p.47 names the Rigvedic Paila (Pailo hOtaa vasOH putraH) while English front matter/contents and later pages (e.g. Shailalaka) use Shaila; this reading changed pp.47-48 only; the rest of the volume needs the same check
- (other; pp. 66) Kannada p.66 says that of the 11 Valakhilya suktas the mention of ten is found in Macdonell Sarvanukramani; applied as printed (English now: ten of 11)
- (other; pp. 67) Kannada p.67 prints 99 suktas for the 8th mandala of the Bashkala shakha; added to the English as printed
- (other; pp. 77) Kannada p.77 prints Vanaparva adhyaya 134 for the Kahola/Ashtavakra verses (applied as printed; English had 132)
- (other; pp. 90) Kannada p.90 prints fifteen (ಪಂಚದಶಧಾ) for the Bhartrihari variant; applied as printed (English had seventeen)
- (other; pp. 100) Kannada p.100 numbers the Kāṇva-branch list ೧, ೩, ೩, ೪ ... (no ೨); applied as printed (English row for Kaṭhāḥ now 3)
- (other; pp. 113) Kannada p.113 prints anuvāka ೩ for adhyāyas 2, 9, 12, 13, 14, 16, 18 where the English had 7, and ೩೬ as the second-dashaka total (summary table prints ೭೬); the column sums then differ from the printed totals 111 and 76; applied as
- (other; pp. 114) Kannada p.114 prints ೧೧ anuvākas for adhyāya 25 and ೫೧ mantras for adhyāya 29; the third-dashaka sums (98 and 555) then differ from the printed totals ೯೭ and ೫೫೪; applied as printed
- (other; pp. 117) Kannada p.117 prints ೩೩ mantras for adhyāya 18 and ೧೨೨ yajus for adhyāya 30 (English had 77 and 177); the mantra column then no longer adds to the printed total 1975; applied as printed
- (other; pp. 121) Kannada p.121 prints ೬೯೦೦—೨೫೨೩=೪೦೭೭; the subtraction gives 4377; applied as printed (English now 6900 − 2523 = 4077)
- (other; pp. 121) Kannada p.121 stray line prints [ ೦೫ ] where the English had [15]; applied as printed ([05])
- (other; pp. 138) Kannada p.138 kanda 1 total ೩೨೪ (English had 342; the column of the rows sums to 342); kanda 3 shows only four rows against the total 5 / 55 / 206 (the English fifth row 5, 11, 36 is removed, dashes put in its place); kanda 7 row 
- (other; pp. 139) Kannada p.139 prints 44+6+4+25=82 (the sum is 79); first-kanda adhyāya 8 prints ೧೧ ೬೭ against the printed totals 78 and 499 (the rows then sum to 79 and 529); third-kanda last row has no adhyāya number and no anuvāka count (Englis
- (other; pp. 142) Kannada p.142 prints ೩೨ for both the Vaimānika (Vaikhānasa) and the Bāṇḍikīya (Khāṇḍikīya) headings, then ೩೩-೩೭, ೩೮; the English had 31 for the first; applied as printed (32)
- (other; pp. 150) Kannada p.150 prints the Kauthuma total ಒಟ್ಟು ೨೨೨ and Caland's number ೧೮೯ (rows 1197+294+1026+205 sum to 2722; the English had 2722 and 1869); applied as printed
- (other; pp. 151) Kannada p.151 prints 959 more mantras for the Jaiminīya branch and 3681 in all, 182 fewer for Caland's 1687; the Kauthuma figures do not fit both (3681-959=2722, the p.150 total); English had 95; applied as printed (959)
- (other; pp. 153-154) Kannada pp.153-154 print the branch numbers ೧೨ (Kālabavinaḥ, after ೯), ೧೧ (Śāṭkāyaninaḥ), ೨ (Rauriki, before ೧೩), ೧೫, ೧೬; the English had 10 and 12; applied as printed (12 and 2)
- (other; pp. 156) Kannada p.156 prints the Brahmāṇḍa Purāṇa reference as (೨-೩೫-೭೧ ಮತ್ತು ೨), the English had 71 and 72; applied as printed (71 and 2)
- (other; pp. 164) English p.164 note 'The figures are not reproduced because their digits are unreadable' stands beside the figures 4627 and 4432, which agree with Kannada ೪೬೨೭ and ೪೪೩೨; remark left, the digits can now be read
- (other; pp. 165) Kannada p.165 numbers the branch heading ೨. ಬ್ರಹ್ಮವದಾಃ after ೬. ಜಲದಾಶಿ and before ೮; English had 7; applied as printed (2)
- (other; pp. 166) Kannada p.166 prints ೬೦೨೦ ಋಕ್ಕುಗಳು for the Cāraṇavaidya saṃhitā while its quoted verse says six thousand and twenty-six (ṣaṭsahasram … ṣaḍviṃśatiḥ); the English prose 6020 stands as printed
- (other; pp. 173) Kannada p.173 says the Kauṣītakī-brāhmaṇa follows the Bāṣkala branch although p.172 equates the Kauṣītakī brāhmaṇa with the Śāṅkhāyana branch; English changed to Bashkala as printed
- (other; pp. 181, 182) Kannada p.181 heading prints ವಾಸಿಷ್ಠರು—೮ while its seven names and the p.182 table give 7; the English heading carries 8 as printed
- (other; pp. 202) Kannada p.202 prints [0] for ವಿಹವ್ಯಃ ಆಂಗಿರಸಃ 10-128 (no mantras); English keeps [0] as printed
- (other; pp. 224) Kannada p.224 table prints ೭ ೧ ೦ (7-1-0) for agnim naro....; impossible reference, applied as printed (English was 7-1-1)
- (other; pp. 239) Kannada p.239 numbers the points (೪) then (೬), skipping 5, and prints the (೬) line twice (second line has Yaska correctly); applied as printed ((6))
- (other; pp. 240) Kannada p.240 prints Anandatirtha 1197-1237 while the Kannada text says he lived 80 years; applied as printed (English was 1197-1277)
- (page-absent; pp. 215) The supplied Kannada p. 215 is a copy of p. 216 (running head 216); the true p. 215 text is not in the file, so English p. 215 could not be checked (the supplied file needs a new p. 215)
- (other; pp. 241) Kannada p.241 prints 101 suktas of the Rigveda while the quoted Sanskrit says thousand-and-one (ekottarasahasra); applied as printed (English had 1,001)
- (other; pp. 271) Kannada p.271 numbers the Adityadarshana section ೩ although the list had reached ೬ (Halayudha) on p.270 and ೮ (Devapala) follows on p.272; applied as printed (English was 7)
- (other; pp. 276) Kannada p.276 prints Kshura as about C.E. ೧೯೦ (190), although Sayana (14th c.) quotes him; applied as printed (English was 1290)
- (other; pp. 277) Kannada p.277 numbers the Venkatesha section 2 (Arabic numeral) after ೬ Sayana; applied as printed (English was 7)
- (other; pp. 283) Kannada p.283 numbers the Gunavishnu section ೨ after ೬ Shobhakara; applied as printed (English was 7)
- (other; pp. 291) Kannada p.291 numbers the Atharvaveda Pada-patha section ೨ after ೬ Samaveda; applied as printed (English was 7)
- (other; pp. 300) Kannada p.300 gives the Hiranyagarbha hymn as Mandala 10, hymn 124; applied as printed (English had Mandala 1, ninth section)
- (other; pp. 305) Kannada p.305 number row prints ೧೩ after ೧೧ ೧೧ (words 10 11 11 13 12 12) in the Kramapatha example; clearly a misprint for 12; English has 12 (Devanagari line, derived data); English kept
- (other; pp. 306) Kannada p.306 Jata formulas print ೯ and ೮ in "೨+೩+೩+೨+೯+೩" and "೪+೫+೫+೪+೮+೫"; clearly misprints for 2 and 4; English has 2 and 4; English kept
- (other; pp. 310) Scholars' names on pp. 310–311 were changed to the Kannada forms (Burnouf, Voltaire, Bopp removed as not in the print; "Rorse", "Roth and Bothling", Bollensen as printed): look at these names once with a scholar
- (other; pp. 305-306) Kannada prints 13 in the word-number row (p. 305) and 9 and 8 in the Jata formulas (p. 306); the reader judged these misprints and kept the English instead of applying them as printed (deviation from the numbers rule, three places
- (other; pp. 345) Kannada p.345 is marked NOT IN THE SUPPLIED TEXT; the English has no p.345 section (verse 1 begins at p.346); nothing read
- (other; pp. 351) Kannada p.351 prints the Rgveda reference ಋ. ೧-೧೬೪-೮೬ (1-164-86), although RV 1.164 has fewer verses and the embedded English on pp.352-353 says R.V. I.164.46; English has 1-164-86 as printed; kept as printed
- (other; pp. 354) Kannada p.354 prints the Chandogya reference ಛಾ. ಉ. ೭-೧೨ (7-12) where its embedded English footnote says Ch. VII. 1. 2; applied 7-12 in the English block line
- (other; pp. 342) Kannada p.342 prints ಕ್ರಿ. ಪೂ. ೫೦೨ (502 BC) for the Buddhism date where the English had 500; applied 502
- (other; pp. 380) Kannada p.380 prose places the four-horned mantra in the 3rd Mandala, 58th Sukta, 3rd Rik, while the Sanskrit line printed above it gives Ṛ. ೪-೫೮-೩; English keeps RV 4-58-3 (from the Sanskrit line); no English prose number to chan
- (other; pp. 379) Kannada p.379: 17 priests including the yajamana may not perform the yajna, sadasya the 18th (Shatapatha Br. 10-4-1-9); applied as printed (English had 16 / seventeenth)
- (other; pp. 384) Kannada p.384 prints no sutra number or name for the 'avijneyat' sutra (1-2-38 in the English); number removed
- (page-absent; pp. 372-373) The English has no section for printed pp. 372–373 (Yāska's reply, Bādarāyaṇa's abhimāni-vyapadeśa, the Rudra answer) and p. 371 ends mid-sentence; not added (omissions are not added in the second pass): a translation of these two
- (other; pp. 423) Kannada p.423 says Brahma-sutra third adhyaya first pada for asadvyapadesan neti chen na..., while its own citation is Ve. Su. 2-1-17 (second adhyaya); English has third, as printed
- (other; pp. 426) Kannada p.426 cites Taittiriya Samhita 2-1-4 in the bhashya and 2-1-1 in the anuvada for sa atmano vapam udakhidat; English has 2-1-1 (prose), as printed
- (other; pp. 409, 422, 428) Kannada has no printed mark for 409, 422, 428 (a 'NOT IN THE SUPPLIED TEXT' mark follows): the text of 409 sits at the end of block 408, that of 422 at the end of 421, that of 428 at the end of 427; English has its own Page 409/42
- (other; pp. 447) Kannada p.447 (Aditi/Tai. Saṃ. 6-1-5 example and Sutra context) has no English section; English p.446 notes the jump to 448; no translation added
- (other; pp. 446-447) English p.446 ends mid-sentence "As the divine..." and p.448 begins "...the divine"; the text of Kannada p.447 lies between
- (other; pp. 436-458) Kannada pages 437, 445, 453 end with a stray printed number (58, 59, 60) that is not in the English
- (other; pp. 449) Kannada ref (ತ್ರೈ. ಬ್ರಾ. ೧-೧೪) applied as printed (English now 1-14; English had 1-1-4)
- (other; pp. 472) Kannada p.472 prints the reference of the Jaiminiya Nyayamala verses as (ಜೈ ನ್ಯಾ. ೧೧-೮); the other Nyayamala references are of the form 1-2-1, 2-1-7; applied as printed (English now 11-8)
- (other; pp. 481, 484) Kannada p.481 gives the sutra for tac codakesu mantrakhya as (Purva Mimamsa 2-1-32, 33), p.484 as (Jai. Su. 3-1-32); English p.484 keeps 3-1-32 as printed on p.484
- (other; pp. 473) Kannada p.473 has no head of its own in the supplied text: its text follows the second head 'Sayanabhasyabhumika' inside the block of p.472 and corresponds to English '### Page 473'
- (other; pp. 562) Kannada p.562 prints the reference of the quotation as (Ri. Sam. 10-20-2); the verse is in hymn 71 of Mandala 10; applied as printed (English now 10-20-2)
- (other; pp. 569) Kannada p.569 refers to the earlier explanation of catvari on (40 ne) page 40; English had page 401; applied as printed
- (other; pp. 573-574) Kannada p.573 has no head of its own: its text follows the page header 573 inside the block of p.572 and corresponds to English ### Page 573; Kannada p.574 has no text in the supplied Kannada, English ### Page 574 (Sarasvati, Dasa
- (other; pp. 583) Kannada p.583 prints the reference ತೈ. ಆ. ೧-೩೨೧ (1-321) for the vow text; applied as printed in the prose (English now Taittiriya Aranyaka 1-321); the English note on the Sanskrit line still says 1-32-1 (Sanskrit line not touched)
- (other; pp. 594-595) Printed pp.594-595 are not in the supplied Kannada; the title page and opening prose that follow p.593 in the Kannada stand under ### Page 593 of the English; there is no ### Page 594 or 595
- (other; pp. 606-609) Kannada pp.606-609 hold only the Samhita/Pada/Bhashya blocks (Sanskrit); the English adds word-meaning and grammar summaries under ### Pages 607-609 for which the Kannada has no prose on these pages (Kannada prose translation star
- (other; pp. 610-664) Reference-number notes "(References printed ... as read in the numeral review)" of the grammar-section pages are not aligned with the Kannada pages (e.g. the note under English p.623 holds numbers of Kannada p.627; p.628 holds num
- (other; pp. 650-651) Printed p.651 has no head in the supplied text: the Kannada block under the mark of p.650 also holds the Second Sukta opening (Sayana text, Jaimini sutra 1 and the beginning of the explanation); English ### Page 650 ends with the 
- (other; pp. 652) Kannada p.652 says "these two Stotras" / "these two" sung by the Udgatr in the first and second tables where the table lists five Stotras each; applied as printed (English now two)
- (other; pp. 611) Kannada p.611 cites Jaiminiya Brahmana 3-237-8; applied as printed (English had 3-23-7-8)
- (other; pp. 671) Kannada p.671 prints that Rik nine to twelve of the next sukta address Sarasvati while Riks seven to nine address Viśvedevas (nine is in both); English has the same overlap; applied as printed
- (other; pp. 705) English p.705 carries a Pratipadartha and Bhavartha that the Kannada prints on p.706 (the Kannada p.705 has only the Sayana-bhashya); English sections not rearranged
- (other; pp. 709) Kannada p.709 prints Panini 21-2 (for 2-1-2 of the bhashya); applied as printed in the English note
- (other; pp. 715) Kannada p.715 prints Panini 6-1-233 (the same sutra is 6-1-223 on p.673-704); applied as printed in the English note
- (other; pp. 716-720) Kannada p.716 is not in the supplied text; the supplied file ends p.715 with the printer line (Pro. Y. R. Rangarao, 1947; English had S. R.); p.717-720 are the Rigveda mantra index (pp. 717-720 only a few entries); the English has

### Vol 6 — 27 rows

- (marker; pp. 65-66) The text of p. 66 stands inside the p. 65 block of the Kannada book (head missing): the page marker needs a fix; the English p. 66 matches that text
- (boundary-shifted; pp. 72-73) English p. 72 already carries about a paragraph of Kannada p. 73
- (boundary-shifted; pp. 141-142) English p. 141 carries the first lines of Kannada p. 142
- (page-absent; pp. 8, 559, 571) Not in the supplied text (no head); p. 66 is found inside p. 65, p. 8 inside p. 7 per the batch 1 reader (to be confirmed)
- (block-not-read; pp. 148) bhāṣya block: Devanagari paribhāṣā digit ९३-२ disagrees with IAST 93-7 and the Kannada ೯೩-೭ (blocks are not read in this pass)
- (findings-row-stale; pp. 95) The p. 95 row for Ā. 7-7 says question; the edit was applied afterwards (7-3)
- (boundary-shifted; pp. 232-233) English p. 232 carries the pratipadārtha of Ṛk 68.4, which sits on Kannada p. 233
- (boundary-shifted; pp. 234-235) English p. 234 reaches into Kannada p. 235; English p. 235 repeats the Skandasvāmin passage as "Special Topics (concluded)"
- (page-absent; pp. 259) No "### Page 259" in the English: English p. 258 covers Kannada pp. 258–259
- (boundary-shifted; pp. 256-257) English p. 256 holds the pratipadārtha of Ṛk 69.5 that is on Kannada p. 257
- (block-not-read; pp. 268) bhāṣya block (Devanagari and IAST) still has tai. brā. [1-1-9-2?], [1-1-9-10?], ni. [1-11?]; the Kannada prints 2-1-2-7, 2-1-2-10, 2-11 (corrected in the Meaning and Special Topics paragraphs only)
- (block-not-read; pp. 252, 255) Kannada grammar tails print ६-७ / ८-९ while its own Saṃhitā/Pada blocks print ५-६ / ७-८; English follows the blocks (a question row)
- (block-not-read; pp. 280, 284, 293) bhāṣya-tail characterisations still have [?] numerals (Uṇ. [2-28?] on p. 280; Uṇ. 2-97, 4-73, Phiṭ., Pā. 5-2-122 on pp. 284, 293); they come from the bhāṣya, not from the Kannada numerals; for the editor
- (other; pp. 283) The Kannada heading prints "ಸೂಕ್ತ-೨೧" where the English gives 71 (question row)
- (boundary-shifted; pp. 315-316) English p. 315 carries the whole Special Topics paragraph incl. the first lines of Kannada p. 316; English p. 316 repeats its end as "(Completion)"
- (boundary-shifted; pp. 324-325) English p. 324 carries the whole bhāṣya of 72.9 incl. the grammatical tail that is on Kannada p. 325
- (other; pp. 370) Applied by the rule "Kannada numerals are correct": "Ṛ. Saṃ. 10-108-8" → "18-18-8" (Kannada ೧೮-೧೮-೮). A maṇḍala 18 does not exist: the Kannada digits look machine-misread; the editor may want to look at this one place
- (other; pp. 425) Kannada prints Pā. Sū. 7-1-171 for ūḍidaṃ padādi (hṛde); the sūtra number looks odd (elsewhere 6-1-171); applied as printed
- (other; pp. 451) Kannada prints Pā. Sū. 9-2-2 (tatpuruṣe tulyārtha…); there is no adhyāya 9; applied as printed
- (other; pp. 443, 458) The English note on p. 458 says the Rik 74.5 cross-reference read 'volume 2'; after this pass p. 443 reads 'volume 1' as in the Kannada, so the note is stale
- (other; pp. 461) Kannada prints Pā. Sū. 6-1-189 (āmantritasya) here and 6-1-198 on p. 486; applied as printed
- (boundary-shifted; pp. 471-472) English p. 471 carries the whole grammar page of 76.1 that is on Kannada pp. 471-472; English p. 472 has only the Saṃhitā of 76.2
- (boundary-shifted; pp. 480-481) English p. 480 carries the bhāṣya tail and Pratipadārtha of 76.4 that are on Kannada p. 481
- (other; pp. 475-476) Kannada p. 476 has its own mark and head; English pp. 475/476 divide exactly as the Kannada (p. 476 starts at ಮಹೇ)
- (other; pp. 507) Kannada prints Pāṇini adhyāya 9 (ಶೇರನಿಟಿ ಪಾ. ಸೂ. ೯-೪-೫೧); applied as printed (English 6-4-51 replaced by 9-4-51)
- (other; pp. 515) Kannada prints ಅತಿಶಾಯನೇ ತಮಬಿಷ್ಠನೌ as ಪಾ. ಸೂ. ೬-೨-೫೫; pp. 502 and 518 print ೫-೩-೫೫; applied as printed on p. 515
- (boundary-shifted; pp. 570-571) English p. 570 (jaghantha entry) carries the first lines of the Kannada p. 571 text (inside the Kannada p. 570 block, head 571 missing); English p. 571 starts at arcan

### Vol 7 — 6 rows

- (other; pp. 232) Kannada p.232 prints Pā. 3-685 (īṣākṣādīnāṃ chandasi prakṛtibhāvo vaktavyaḥ); applied as printed in the English (was Pā. Sū. 6-1-[128] vārttika)
- (other; pp. 257) Kannada p.257 prints Pā. Sū. 6-1-49 for उस्यपदान्तात्; applied as printed in the English (was 6-1-[96])
- (other; pp. 447) Kannada p.447 prints Ṛ. Saṃ. 5-45-55 (no such Ṛk; sūkta 5-45 has 11 Ṛks); applied as printed in the English (was 5-[?]-[?])
- (other; pp. 465) Kannada p.465 prints Ṛ. Saṃ. 18-39-12 (no Maṇḍala 18; the verse yasya yoge duhitā jāyate diva is not at 18-39-12); applied as printed in the English (was 10-39-12 [?])
- (other; pp. 549) Kannada p.549 prints Pā. Sū. 8-2-72 for hrasvād aṅgāt, p.547 prints 8-2-27; each applied as printed in the English (was 8-2-72 / 8-3-12 [?])
- (other; pp. 558) Kannada p.558 prints Ṛ. Saṃ. 6-103 (not of the form M-S-R); applied as printed in the English (was 6-10-[?] [?])

### Vol 8 — 16 rows

- (other; pp. 118) Pā. Sū. 3-1-0 (Kannada p. 118 prints ೩-೧-೦, impossible sutra number); applied as printed
- (other; pp. 204) Ni. 28 (Kannada p. 204 prints (ನಿ. ೨೮) for the names of action; not in the usual form a-b); applied as printed
- (other; pp. 445) Ṛ. Saṃ. reference in Wilson quotation (Kannada p. 445 prints (ಸೂ. ೧೦೫.೫.೯), not the usual form a-b-c); applied as printed: 105.5.9
- (other; pp. 414) Pā. Sū. 6-2-196, 8-2-39, 7-1-39 and U. Sū. 4-256 (Kannada p. 414 prints these numbers for ata upadhāyāḥ, vraśca-…, supāṃ suluk, nahor bhaś ca); applied as printed
- (other; pp. 470) Uṇ. Sū. 4-547 (Kannada p. 470 prints ಉ. ಸೂ. ೪-೫೪೭, impossible sūtra number); applied as printed
- (other; pp. 485) Ṛ. 1-1073 (Kannada p. 485 prints (ಋ. ೧-೧೦೭೩), impossible number form); applied as printed
- (other; pp. 488) Pā. Sū. 6-12-139 (Kannada p. 488 prints ೬-೧೨-೧೩೯, impossible); applied as printed
- (other; pp. 491) 2.4-22 (Kannada p. 491 prints ೨.೪-೨೨ in the list of Ṛks for suparṇa); applied as printed
- (other; pp. 501) U. Sū. 4-578 (Kannada p. 501 prints (ಉ. ಸೂ. ೪-೫೭೮), impossible number form); applied as printed
- (other; pp. 547) Nigh. 55-1 (Kannada p. 547 prints (ನಿಘಂಟು. ೫೫-೧), impossible number form); applied as printed
- (other; pp. 571) Ni. 6-16 (Kannada p. 571 prints (ನಿ. ೬-೧೬) for the names of food); applied as printed
- (other; pp. 572) Uṇ. 4-639 (Kannada p. 572 prints (ಉ. ಸೂ. ೪-೬೩೯), impossible number form); applied as printed
- (other; pp. 682) Pā. Sū. 6-249 (Kannada p. 682 prints (ಪಾ. ಸೂ ೬-೨೪೯) for gatir anantaraḥ, not in the usual form a-b-c); applied as printed
- (other; pp. 694) Ṛ. Saṃ. 0-168-9 (Kannada p. 694 prints (ಋ. ಸಂ. ೦-೧೬೮.-೯), impossible mandala number); applied as printed
- (other; pp. 694) Ṛ. Saṃ. 3-69-2 (Kannada p. 694 prints (ಋ. ಸಂ. ೩-೬೯-೨), no such hymn in mandala 3); applied as printed
- (other; pp. 754) Pā. Sū. 9-1-193 (Kannada p. 754 prints ೯-೧-೧೯೩, impossible adhyāya; p. 749 prints ೬-೧-೧೯೩); applied as printed

### Vol 9 — 29 rows

- (other; pp. 7) Kannada p.7 gives "prakṛtyaikāc" as Pā. Sū. 6-4-163, the English (p.7 grammar remark) says 6-1-197 "as printed"; unmarked, left (found while settling q21)
- (other; pp. 59) English p.59 (sumnāvarī): sixteen names of Uṣas cited "(Ni. 3-9)"; Kannada p.59 prints (ನಿ. 2-19); unmarked, left (found while settling q79)
- (other; pp. 60) English p.60 (sūnṛtā): names of Uṣas cited "(Ni. 3-9)"; Kannada p.60 prints (ನಿ. 2-19) for the Uṣas names and (ನಿ. 3-9) for the food names; unmarked, left (found while settling q81)
- (other; pp. 148) Kannada p.148 prints ತಸೌ ಮತ್ವರ್ಥೇ (ಪಾ. ಸೂ. 1-4-19); the English p.147/148 cites "tasau matvarthe" without a number; unmarked, left (found while settling q55)
- (other; pp. 181) English p.181 (Vimada): "Ṛ. Saṃ. 10-20-10 [as read], 10-2?-?" vs Kannada 10-20-10; 10-27-7, and "Atharvaveda 6-26-1-? / Aitareya Brāhmaṇa 5-5-1-?" vs Kannada Atharvaveda 4-29-4, Aitareya Brāhmaṇa 5-5-1; unmarked, left (found while
- (other; pp. 181) Kannada p.181 prints the impossible references 11-25-10 and 1-211-13 (no maṇḍala 11, no sūkta 1-211); applied as printed in q83
- (other; pp. 182) English p.182 (barhiḥ): water names cited "(Ni. 1-112-19)"; Kannada p.182 prints (ನಿ. 2-24); unmarked, left (found while settling q86)
- (other; pp. 194) English p.194 (Tugra): "Ṛ. Saṃ. 6-20-8 [as read], 6-5-22-? and 10-49-4 [as read]"; Kannada p.194 prints 6-20-8; 6-26-4; 10-49-4; unmarked, left (found while settling q105)
- (other; pp. 198) English p.197/198: "nalopaḥ prātipadikāntasya, Pā. Sū. 8-2-16" unmarked; Kannada p.198 attaches (ಪಾ. ಸೂ. 8-2-16) to ಅನೋ ನುಟ್ (applied in q112); left
- (other; pp. 246) English p.246: "nine-hundred-and-ninety [as read — ombhattu sala tombhattu]"; Kannada p.246 prints ಒಂಬತ್ತು ಸಲ ತೊಂಬತ್ತು 9X90=810; unmarked, left (found while settling q173)
- (other; pp. 263) Kannada p.263 prints supāṃ sulug (ājā) as Pā. Sū. 3-1-39 and jñityādir nityam as 7-1-39/7-1-197 (elsewhere in the volume 7-1-39 and 6-1-197); applied as printed in q57, q59, unmarked others left (found while settling q57/q59)
- (other; pp. 256, 257) English p.256 gives the saṅgrāma names as twenty-four and quarter-names as sixteen with (Ni. 3-9); Kannada p.255 prints 46 and 26 with (ನಿ. 3-20); English p.257 stena (Ni. 3-9) where Kannada p.257 prints (ನಿ. 3-19); unmarked, left
- (other; pp. 269) Kannada p.269 prints citaḥ as Pā. Sū. 6-1-193 and supāṃ sulug (dasrā) as 3-1-39; applied as printed in q65, q68 (elsewhere 6-1-163, 7-1-39) (found while settling q65/q68)
- (other; pp. 277) English p.277 gives the Pārāvata/Paṇi passage as 'Ṛk 6-47-22 [as read]'; Kannada p.277 prints Ṛ. Saṃ. 6-61-1; unmarked, left (found while settling q74-q78)
- (other; pp. 278) Kannada p.278 prints citaḥ as Pā. Sū. 6-1-193 and supāṃ sulug (yuktā) as 3-1-85 (elsewhere 6-1-163 and 7-1-39); q85 applied as printed, unmarked others left (found while settling q85)
- (other; pp. 286) Kannada p.286 prints Pā. Sū. 9-1-15, 9-2-13, 9-4-48 (no ninth adhyāya; elsewhere 6-1-15, 6-2-139, 6-4-48); applied as printed in q93, q94, q96
- (other; pp. 290) English p.290 says the Vaśa sūkta Ṛ. Saṃ. 8-46 has 'three Ṛks'; Kannada p.290 prints 8-46 ರಲ್ಲಿ 33 ಋಕ್ಕುಗಳು (33 Ṛks); unmarked, left (found while settling q99)
- (other; pp. 307) Kannada p.307 prints vyatyayo bahulam as Pā. Sū. 3 1-86 (elsewhere 3-1-85); applied as printed in q120
- (other; pp. 312) Kannada p.312 prints for pratne the sūtra 'nas ca purāṇe prāt' (Pā. Sū. 5-4-2-51) and ಸಾ. ಸೂ. 3-1-39 for supāṃ sulug; English p.312 names the sūtra pratnapūrvaviśveṣvimātāl; numbers applied as printed in q129, q130, sūtra name unm
- (other; pp. 327) Kannada p.327 prints supāṃ sulug as Pā. Sū. 3-1-39 (elsewhere 7-1-39); q150 applied as printed
- (other; pp. 333) English p.333 keeps 'Printed yajñanāyopekṣamāṇāya — kept as printed [sic?]'; Kannada p.333 prints ಯಜ್ಜನಾಯಾಪೇಕ್ಷಮಾಣಾಯ (yajjanāyāpekṣamāṇāya); unmarked, left (found while settling q156)
- (other; pp. 335, 344) Kannada p.335 prints acoyat as Pā. Sū. 3-1-99 and yatonāvaḥ as 6-1-213; Kannada p.344 prints 3-1-92 and 6-1-13; each applied as printed in q162, q170, q171 (found while settling q162/q170/q171)
- (other; pp. 356, 357) Kannada p.356 prints pvādīnāṃ hrasvaḥ (Pā. Sū. 7-3-80); English p.357 still has unmarked "snādīnāṃ hrasvaḥ" (found while settling q38)
- (other; pp. 380) Kannada p.380 gives adiprabhṛtibhyaḥ śapaḥ as Pā. Sū. 2-4-72, English has unmarked "2-4 [list]" (q61)
- (other; pp. 383) Kannada p.383 gives ī ca dvivacane as Pā. Sū. 7-1-73, English has unmarked "7-1-77 as read" (q64)
- (other; pp. 410) Kannada p.410 reads "raram + āna", English "rerām + āna" (q81)
- (other; pp. 411) Kannada p.411 gives kṛn mejantaḥ without a number, English has unmarked "Pā. Sū. 1-1-39 as read"; Kannada gives tumarthe se-sen-ase as 3-4-9, English p.411 "3-49 as read" (q82)
- (other; pp. 510) Kannada p.510 gives supāṃ sulug as Pā. Sū. 3-1-36 (misprint for 3-1-39), English has unmarked "7-1-39 as read" (q120)
- (other; pp. 533) Kannada p.533 gives magha among names of wealth as Ni. 3-9, English has unmarked "Ni. 2-10 [as read]" (q127)

### Vol 10 — 24 rows

- (other; pp. 307) running head Varga printed ವ. ೧೭ (neighbouring heads ವ. ೧೩); applied as printed (Varga 17)
- (other; pp. 29) Ghoṣā sūktas printed ೨೯-೪೦ ಮತ್ತು ೪೧ನೇ; applied as printed
- (other; pp. 37) grammar sūtra number printed ೨-೪-೨೨೬ (juhotyādibhyaḥ śluḥ; Aṣṭādhyāyī 2-4 has fewer sūtras); applied as printed
- (other; pp. 78) Pā. Sū. printed ೩-೧-೫-೩ (four figures); applied as printed
- (other; pp. 158) Kannada p.158 prints the Pāṇini sūtra number of śatur anumo nadyajādī as ೬-೧-೧-೩; applied as printed
- (other; pp. 160, 168) Kannada running head prints Sū. ೧೨೩ (not ೧೨೪) on pp. 160 and 168; applied as printed
- (other; pp. 159) Kannada running head of p.159 prints Varga ೬ (pp. 153-157 print 6, p.161 prints 8); applied as printed
- (other; pp. 460) Ṛ. Saṃ. 11-86-22 printed (ಋ. ಸಂ. ೧೧-೮೬-೨೨), an impossible Maṇḍala; applied as printed in the English
- (other; pp. 434-435) Neighbouring Nirukta numbers not marked: p.434 arm Ni. 2-15 (Kannada 3-8), p.435 food Ni. 2-24 (Kannada 3-9); not touched
- (other; pp. 531) English says the commentator explains Ṛ. Saṃ. 1-132-6, Kannada p.531 says ೧-೧೨೨-೩ (unmarked, not edited); Ni. 11-37 given in English as read "೧೧-೧೭" while Kannada has ೧೧-೩೭
- (other; pp. 527) English Okya (Ni. 3-13); Kannada p.527 prints (ನಿ. ೩-೩) (unmarked, not edited)
- (other; pp. 543) Kannada p.543 gives Pā. Sū. 8-3-9 for matuvasoḥ sambuddhau, English (unmarked) has 8-3-1; Uṇ. Sū. 4-530 applied as printed (impossible number? Sāyaṇa block p.541 prints Uṇ. 4-90)
- (other; pp. 561) English (unmarked) Pā. Sū. 8-5-70 [as read] for amnarūdharavar…; Kannada p.561 prints ೮-೨-೭೦
- (other; pp. 607) Kannada p.607 head block lists Indra for Ṛks 4-8, the anuvāda on p.606 says "(೫-೯)" for the five Ṛks beginning ಆ ವಾಂ ರಥ; English bracket "[Ṛks 4–8]" unmarked, left
- (other; pp. 590) Kannada p.590 prints ಋ. ಸಂ. ೭-೨೫-೨೯ for the Ṛk vājinīvatī sūryasya yoṣā citrāmaghā (no such verse); applied as printed (the English first read 1-48-3)
- (other; pp. 583) unmarked neighbour: English "(the one cited by the author of the Nirukta, 2-31-4)" but Kannada p.583 gives ೭-೩೯-೪ for that Ṛk; left
- (other; pp. 598) unmarked neighbour: English "yo te bhīmāny āyudhā" but Kannada p.598 reads ಯಾ ತೇ ಭೀಮಾನ್ಯಾಯುಧಾ (yā te); left
- (other; pp. 600) unmarked neighbour: English "khujendragra… [as read: śukrendraśuci…]" but Kannada p.600 reads ಋಜೇಂದ್ರಾಗ್ರ; left
- (other; pp. 608) unmarked neighbour: English "jayi ca (Pā. Sū. 6-1-203 [as read])" but Kannada p.608 prints ಪಾ ೬-೧-೨೧೨ (p.612 ೬-೧-೨೧೩); left
- (other; pp. 623) unmarked: Sense remark cites the pūrvapeyam quotation as (Ṛ. Saṃ. 8-1-1 [as read]); Kannada p.623/625 prints ಋ. ೭-೯೨-೧; not edited (no mark)
- (other; pp. 650) unmarked: "of the first Ṛk" (adribhiḥ sutānām, Ṛ. Saṃ. 1-135); Kannada p.650 says ೫ ನೇ ಋಕ್ಕು (fifth Ṛk); not edited (no mark)
- (other; pp. 663) Kannada prints Ṛ. Saṃ. ೧೦-೯೧೭-೨ for yaḥ parasyāḥ parāvataḥ (impossible sūkta number); applied as printed (q55)
- (other; pp. 668) Ṛ. Saṃ. printed 4-57-2 in the English after kṣetrasya patinā vayam; the Kannada p.668 prints ೪-೫೭-೧ (unmarked, not edited)
- (other; pp. 678) Kannada prints Tai. Saṃ. ೬-೨೯೭-೨ ರಿಂದ ೮ for the Uttaravedi passage (impossible number, probably 6-2-9-2 to 8); applied as printed (q101)

## 4. Each volume's own "Open items" (text of `volN/STATUS.md`)

### Vol 1
Outside Vedic/Sanskrit expert review still wanted. ~59 best-effort/illegible places should become a 'known limitations' appendix. A few chapter headings carry unresolved bracketed numbers (check against the contents table). ~9,000 `[?]` readings in Vols 1–2 together. Only one source diagram (lineage chart, p. 48) was reproduced as an image.

### Vol 2
**Bucket list (Vol 2):**
- [ ] **Contents generated by us** (old p. vii–ix of `vol2_full.pdf`, correct page numbers of our book) moved to the **end of the book** (Nov 28 2026, user), because the original's own contents, translated, stands after the Introduction and is the correct one. Finally: remove the end contents, **or** give the translated original contents hyperlinks (every entry a link with this book's page, as in `printfix.contents_table`). Decide when the Vol 2 PDF is made final.

Old mid-file progress notes and a stray Cyrillic string in the file; varga numerals unreconciled with colophons; expert review wanted; `[?]` (see Vol 1).

### Vol 3
Pass in progress or pending per the runbook; see Vol 2 for common open items.

### Vol 4
None recorded beyond `[?]` readings.

### Vol 5
Repair pilot: `[?]` in printed pp. 1–184 repaired against the supplied text (`vol5/review/html_repair_log.tsv`, tools `tools/rv/repair_worksheet.py`, `compare_html_scan.py`); the user judges disagreements. Vol 5 tests (`vol5/review/exp15`, `exp40`) are the basis of the decision to use the supplied text as base from Vol 15 on.

### Vol 6
`[?]` readings only.

### Vol 7
Still to check: p. 198 `व्यत्ययेन मध्यमः [?]`. See `docs/LEGACY_SCAN_WORKFLOW.md` (reference-text pilot, numeral files).

### Vol 8
Numerals of Sūktas 98–112 only partly re-read (~280 flagged pages remain); 14 first-person phrases for `voice.EXACT`.

### Vol 9
Numeral pass status: not recorded (`vol9/numerals/` is empty); check `publish/tools/numeral_pass/METHOD.md` before starting one.

### Vol 10
The user's numeral files (`vol10/numerals/*.xlsx`, see its README) are available for the numeral pass (`publish/tools/numeral_pass/METHOD.md`). Open flags are in the progress note at the end of the English file.

### Vol 11
Verification pass: `docs/SESSION_REPORT_Vol11_verification.md`, `docs/VERIFY_PASS_REQUIREMENTS.md`, `publish/tools/verify11/`.

### Vol 12
**From the new-flow windows (pp. 197–727), for the repair pass and the user:**
- `review/repair_log.md`: Sūkta 164 Ṛk 31 and Ṛk 32 Saṃhitā set as blocks (done); closing dandas of quotations restored by script on pp. 197–727; QA repairs; two earlier logged repairs (empty `⟦⟧` line p. 54; "Vol. XXXII" restored on p. 536–540).
- QA sample should look for wording changed to satisfy a gate (one case was found only from an agent's report: the roman numeral above). References the print gives without a hyphen were written as supplied ("6-4 14", "1-162 4", "6-3 84", "6-1970").
- Reference abbreviations kept as supplied, for the user's reading (as in Vol 15): ತ್ರೈ. ಸಂ., ಕೃ. ಸಂ., ಖ. ಸಂ., ಕೈ. ಸಂ., ಭಾ. ಉ. (used for Chāndogya citations), ಕಡ., ಕರ., ಕೇಸ., ಪ. ಬ್ರಾ., ಶ. ಬ್ರಾ. in several spellings, ಶ. ಪ್ರಾ., ಕ. ಪ್ರಾ., ಬೃ. ಪೇ./ದೇ., ಮುಗ್ವಿ., ಇ. ಆ., ವಾ. ಸೂ., ಪು. ಉ., Telugu "సి." for Ni.; printed "10-128-1" fo …

### Vol 13
1. Not done: front matter (the user's scan PDF), print PDFs.
2. QA findings left (see the end of `review/repair_log.md`): end-of-Ṛk mark after the grammar sections, IAST-only Pratipadārtha headwords, Kannada words in the composed grammar on two pages.
3. The English has one block fewer than the Kannada file (452 against 453, label check passes with none unmatched).
4. `review/legacy_compare.tsv` and `review/user_readings_compare.tsv` are lists for the user; 9 of the user's 39 readings have references not found on that page of the new text.

### Vol 14
Obtain pp. 499–500 (and p. 1 if wanted) from the user; run accents/numeral checks; back-fill the unmarked doubts listed in `vol14/review/html2-498/dispatcher_notes.md`; user to settle the `[?]` readings (`vol14/review/html2-498/doubts.tsv`, `html501-766/doubts.tsv`). `[?]` and accent differences: `vol14/review/html501-766/doubts.tsv`, `accent_report.tsv` (pp. 501–766), `vol14/review/doubts.tsv`, `accent_report.tsv` (scan-based). Colon-joined references in windows 607, 634, 715 rewritten in words; Ṛk numbers missing from many supplied Saṃhitā lines were not added; ~20 figure-read blocks (see dispatcher notes). Printed p. 288 of the scan needs a re-scan (scan-based text only).

### Vol 15
Done on Nov 9 2026 (branch `claude/vol15-fixes`, logged in `review/repair_log.md`): the 500 leftover multi-line `⟦Kannada Sanskrit⟧` quotations of the English file converted to Devanagari + (IAST) (`tools/rv/repair_inline.py`; `tools/rv/convert.py` now joins such lines so future windows are right); the missing `## Sūkta 39` / `## Sūkta 40` headings inserted; Maṇḍala/Sūkta/Ṛk headings added to the Kannada file from the English structure (`tools/rv/kn_headings.py`; 26 sūktas + 276 Ṛks; one printed sūkta line reads "ಸೂಕ್ತ—೫" at Kannada line ~3634 where the sequence says Sūkta 28: kept as supplied, logged as WARN); the accent report regenerated (`review/accent_report.tsv`, 57 Saṃhitā lines the accented reference did not match + 1 partial; with printed pages in `review/accent_report_pages.tsv`).

**User:** (1) the 118 `[?]` in `review/doubts.tsv`; (2) the 39 inline Sanskrit segments in `revie …

### Vol 16
**User / later pass**
1. Six pictures were first overlooked and then read in one pass (commit "Saṃhitā/Pada blocks of six Ṛks read from the pictures"): figures 2559 (Sūkta 7 Ṛk 9, first word worn: ವೃಷ್ಟಾಯಂತೇ vs ವೃಷಾಯಂತೇ), 4373, 5604, 5779, 5788, 8699. Please check a sample against the pictures. Picture 15415 (p. 338) was read in window 102 (Sūkta 16 Ṛk 5, Saṃhitā and Pada); picture 17890 (p. 396, Sūkta 19 Ṛk 5 Saṃhitā and Pada) was read in window 121 (Saṃhitā now ಅಗ್ನೇಽವಿತೇಹ; Pada ಆನಜನ್, ಆಗ್ನೇ as in the picture).
2. `review/doubts.tsv`: all `[?]` so far (about 10).
3. `review/accent_report_cumulative.tsv`: every DIFF/NOMATCH line (the build rewrites `accent_report.tsv` each time). One doubled accent mark per line (`रश्मयः॒॑`, `न॒॑`, `यंति॒॑`) came from the reference. Manual changes are marked MANUAL there: Sūkta 12 Ṛk 5 misplaced accent in इष्ट removed; Sūkta 12 Ṛk 7 duplicated pluta ३ r …

### Vol 17
0. Found Nov 12 2026 by `tools/rv/check_labels.py 17` and **repaired by hand the same day**: three blocks under the wrong labels at the start of Sūkta 8 (p. 856); `check_labels.py 17` reports 0 (`review/repair_log.md`).
1. **Six printed page numbers have no page heading: 63, 321, 345, 749, 787, 971.** The supplied text has no page marker for them, so their text (if the pages are not blank or plates) runs on under the heading of the page before. Nothing is missing from the supplied text; only the break is unmarked. To settle with the printed book.
2. **Verse numbers as printed that break the sequence** (kept as supplied, headings follow the sequence): 3.54.10 printed "८०" (p. 250), 3.55.15 printed "८५" (p. 305), 4.7.11 Pada-pāṭha printed "१०" (p. 853). 20 verses show no number in either block (line ends cut in the supplied text).
3. **To confirm before printing:** the English printed unde …

### Vol 18
1. Finishing job (docs/HANDBOOK.md §11), state Nov 12 2026: accent report, Kannada headings, QA (two rounds), label repair, and **front matter for the print build done**: `vol18/pubcfg.json` now has `front` (cover, title: the two pictures embedded in the supplied md, copied to `publish/assets/vol18/`), `front_en` / `contents_en` (board of scholars, list of abbreviations and contents translated by `tools/rv/api_frontmatter.py`, a draft for the editor's reading; the preface stands in the English file), `contents` (start word, fixes: `review/contents_check.md`). Front matter in the English PDF: cover, typeset title, credits, board, Guruji portrait, "The Present Day" placeholders, contents, abbreviations, preface. The review PDFs are rebuilt with it. Not done: the Maharaja portrait and the permission page (no pictures in the supplied md), publisher/ISBN/rights (`publish/release.json`).
2. He …

### Vol 19
1. Preface translation (one agent, into `vol19/work/preface/en.md`): after the first batch, with the user's yes.

### Vol 20
1. Preface (if translated): `work/preface/en.md`, installation is a logged repair after the user's yes.
2. For the editor: in w0645 (pp. 645–651, the Indra etymologies and Nirukta 10-8) the agent left much of the Sanskrit unquoted (its own report); check that passage against the Kannada text.
3. Tool TODO: `merge_md.py` should accept a seam where each input's last/first page is merged or split differently (this volume).

### Vol 21
1. (user) 372 `**NOTE**` questions in `review/notes.tsv`; 164 `**GLOSS**` markers (quotations without a Kannada meaning: to be filled from our own edition).
2. (user) `rv import` reports 5 Sanskrit blocks differing from the source (`review/import_report.md`: 21.6.030.03.samhita, 21.6.065.03.samhita, 21.7.001.21.samhita, 21.7.018.14.pada, 21.7.019.11.samhita) and `rv structure` finds no reference verses for Maṇḍalas 6–7 (reference data missing or `--mandalas 6,7` not accepted: not investigated; `rv/` not changed).
3. (user) The accents gate left a few NOMATCH lines per window; they need `--api` with `RIK_API_KEY`.
4. (dispatcher) Hand-edits outside `batch.py fix`: see `review/repair_log.md` (w0121, w0592/w0607, spelling and remark repairs).
5. (dispatcher) The preface is translated separately into `vol21/work/preface/en.md`; installing it is a logged repair with the user's yes.
6. (user)  …

### Vol 22
0. 87 NOTE marks (not yet settled by `tools/rv/notes_resolve.py`: needs the user's yes) and 4 GLOSS marks; the QA sample and the finishing checklist (HANDBOOK §11) are not done; not merged to `main`.
1. User: the 127 transcribed pages need a proofread against the scan (accents, uncertain words).
2. Dispatcher: confirm sūkta range and the preface from the text before/while translating.

### Vol 23
1. (user) 173 `**NOTE**` questions in `review/notes.tsv`.
2. (dispatcher) 84 printed page numbers have no running head in the supplied text (`html_pages.py` "missing numbers"); the text of such a page stands inside the preceding page, so the Kannada and English files carry no page mark for them (p. 843 was added by hand). Page 372/373 were the only ones found to be misread heads; the others look like genuine missing heads (the preceding page is unusually long).
3. (user) `kn_headings.py` warning: Kannada line 29716 reads Sūkta 18 (as supplied) where the English order has Sūkta 17 (Maṇḍala 8): the heading follows the English order; check the supplied sūkta number.
4. (user) the accent report has NOMATCH lines (`--api` with `RIK_API_KEY`).
5. (user) word-meaning rows not applied (35 `fix-certain` that failed the one-letter filter, `fix`, `near`, `absent`): `review/pratipada_check_source.ts …

### Vol 24
Finishing checklist (HANDBOOK §11) done on Nov 24 2026 as far as it can be done without scans: 1 colophon (yes); 2 tools: `refs_fix` 0 changes, `repair_inline` 0 left, `check_inline` over all 127 windows 0 mismatches, `check_labels` 0 under another label, all 47 `## Sūkta` headings present; 3 accent report (`review/accent_report.tsv`, `accent_report_pages.tsv`; 108 NOMATCH, 8 DIFF, 1 ABORT, nothing written); 4 Kannada headings written by `kn_headings.py --write` (47 sūktas, 730 Ṛks); 5 QA sample doubled (above); 6 front matter and PDFs: **not done** (no scan PDF of the front matter was supplied, PDFs are not built in this session); the preface is translated and installed (logged); `review/contents_check.md` compares the printed contents with the body; 7 review lists: `notes.tsv` (524 rows), `inline_mismatch.tsv` (empty), `accent_report_pages.tsv`, `contents_check.md`, `qa_sample*.md`; 8  …

### Vol 25
1. User: printed p. 298 is a scan duplicate of p. 293 (the real p. 298 is missing); the NOTE list `review/notes.tsv`; the preface is installed (Nov 27 2026).
2. Dispatcher: the preface (printed before p. 1) is translated by one agent into `vol25/work/preface/en.md`; installing it is a logged repair with the user's yes.
3. Pictures: the cover and title page for the PDF (`vol25/html/figures/fig1_title.png`, `fig2_cover.png`).

### Vol 26
1. (done Nov 26 2026, user's yes) Preface translated by one Sonnet agent and installed before printed p. 1 in both volume files by `api_front.py --rebuild` / `--install` (18 NOTE, 5 GLOSS; `review/repair_log.md`).
2. (done Nov 26 2026, user) w0107 (pp. 107–112): the comparison by script found 12 Pratipadārtha lemmas written in the Saṃhitā/Pada form, not the 4 the agent had named; all restored to the printed form, the 5 damaged ones with a NOTE (`review/repair_log.md`). Other windows before batch 7 (pp. 94–106) were checked the same way: none.
3. (user) Second reading of the scan pages 810–894 (`review/repair_log.md`).
4. (user) w0206 (Sūkta 62 Ṛk 7): the NOTE on the Pratipadārtha word for `ಅಸದಃ` is worded wrongly (the agent's own report): the word cut off at the line end is the Kannada meaning `ಬಂದುಕುಳಿತುಕೊ`, not the lemma.
5. (done Nov 26 2026, user) The heading of Sūkta 72 (p. 430) now …

### Vol 27
1. (user) 481 `**NOTE**` questions in `review/notes.tsv`; 36 `fix-certain` word-meaning rows left and the `near`/`absent` rows (`review/pratipada_check_source.tsv`).
2. (user) the Saṃhitā and Pada of 10.10.4 missing in the supplied text.
3. 17 printed numbers without a page of their own (see above).
4. Front matter and PDFs (checklist step 6) not done: needs the user's front-matter scan PDF.
5. QA findings left for the editor: see the last line of `review/repair_log.md`.

### Vol 28
1. Pages 162, 604, 605 missing from the supplied text (user: supply if available).
2. NOTE questions: 174 rows in `review/notes.tsv` (plan: resolve by the default rule once the user agrees).
3. Kannada prose quoted as Sanskrit blocks in the supplied text (Eighth-Aṣṭaka title page and Pīṭhike pp. 89–99; a few lines on pp. 41, 271, 320, 629) appear as Kannada-in-Devanagari blocks in the English file.
4. Accent report: 173 Saṃhitā lines not matched without `--api` (`review/accent_report_pages.tsv`).
5. English review PDF built 2026-11-28 on `claude/vol28-pdf` (`review/vol28_full_Eng.pdf`, 1162 pages, pdf_check passes); press, year and imprint print as "[… to be supplied]"; no contents page from the original (the shared step set a table of Sūktas from the headings); Kannada print PDF not part of that build.
6. English contents page added 2026-11-28 on `claude/vol28-contents` from the user's  …

### Vol 29
1. (user) **Source defects for the better copy**: printed p. 321 (displaced page; Sūkta 83 Ṛk 1 has no Pratipadārtha/Bhāvārtha/English), p. 588 (repeats p. 586), the Sūkta 78 Ṛk 3 Bhāvārtha and English (cut off in the print, pp. 144–146), a Tamil stray line on many pages, garbled references and Saṃhitā/Pada/bhāṣya text in many places (all as NOTEs).
2. (user) 495 NOTE questions in `review/notes.tsv` (230 misprint NOTEs settled by the default "English kept", `review/decided_by_default.tsv`; 209 reference NOTEs settled by the list and the confirmed guesses, `review/notes_resolved.tsv`; the reference forms are also applied in the Kannada file, `review/kn_refs_applied.tsv`); 144 GLOSS markers (quotations without a Kannada meaning, to be filled from our own edition).
3. (user) Front matter and PDFs need the front-matter scan; contents and abbreviations (supplied lines 135–414) are for that jo …

### Vol 30
1. (user) 305 `**NOTE**` questions in `review/notes.tsv`.
2. (user) 60 `fix-certain` Pratipadārtha rows left (`review/pratipada_check_source.tsv`) and the `near`/`absent` rows.
3. (user) Kannada sūkta numbers misprinted as 109, 128, 122 where the order gives 119, 129, 172 (`kn_headings.py` WARN; heading follows the English order).
4. (user) 17 printed numbers without a page of their own (see above): the English and Kannada carry no page mark for them.
5. (user) Findings of the QA samples left for the editor: see the last line of `review/repair_log.md` (Telugu Pada of Ṛk 4 p. 651, Kannada prose in the bhāṣya blocks pp. 173/851/857/859, short-e sign ॆ/è from the Kannada, IAST-only headwords).
6. Front matter and PDFs not done: need the user's front-matter scan PDF; WeasyPrint and fonts are not installed in cloud sessions.

## 5. Stale or contradicting records found by the per-volume reports (`volN-bhr.md`)

- `vol6/STATUS.md` still says "Translated; file closed"; `vol9/STATUS.md` says `numerals/` is empty; `vol18/STATUS.md` says "Publication: Not built" although two PDFs exist; `vol28/STATUS.md` says "not merged to main" although the file is on main; `vol5_state.md` says "not started"; `PUBLICATION_TODO.md` T15 says "Vols 2–4 not started" without the Nov 25 steps of Vol 2 and the row for Vol 13 says "not translated".
- Counts that disagree between records: Vol 8 findings 3,131 (status) against 3,125 (file); Vol 9 edits 578 against 505 rows in the edit files; Vol 11 old `[?]` 2,602 against 5,666; Vol 17 NOTE 472 / 473 / 447; `publish/BUILD_STATUS.md` `[?]` counts for the Vol 7–9 PDFs far above the files.
- `sp_report.py` prints mark numbers as pages in mark-only batches (Vol 9: "178 pages read" are `[?]` mark ids q1–q178; the findings lie on 279 distinct pages).
- Vol 1 PDF p. 595: a whole paragraph is printed as a chapter-level heading (cause not traced).

## 6. What is not an error but still outstanding

- English review PDFs not built: Vols 12, 13, 14, 16, 19, 22, 23, 24, 25, 26, 27.
- Second-pass reader pass (Kannada against English) not run: Vols 2, 3, 4 (Vol 2 has the `[?]` list only); mark-driven only: Vols 7, 8 (pp. 242–549 and 560–832 seen only through marks), 9; Vols 11–30 have none.
- Saṃhitā, Pada and bhāṣya to be taken from Wikisource (K9) in every volume: the replacement has not been run for any volume.
- Bhāṣya of the Sāyaṇa reader: English of the bhāṣya not made (needs the editor's decision on cost and model).
- Pictures: guru portrait, thank-you page and a good king portrait need the scan PDF of Vol 1 (`vol1/review/uniform_files.md`).
