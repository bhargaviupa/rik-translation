
- **Nov 17 2026, glosses of quoted passages replaced by the marker `**GLOSS**`** (user: glosses are to come from our own edition, requirement B3.5): 23 labelled glosses in exact forms replaced whole by `tools/rv/gloss_marker.py 3 --write`; every removed gloss is kept in `review/glosses_removed.tsv` (line, form, text); 24 labelled lines in other forms left unchanged and listed in `review/glosses_left.tsv`. Checked: 682 changes of all volumes listed before writing, 30 read before and after, none damaged; marker count equals removed rows.
- 2026-11-18: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: en deva 388, en latin 1116, en latin-twin 306; every change is a row of review/refs_applied.tsv.

- **Nov 18 2026, labelled glosses in further forms replaced by the marker `**GLOSS**`** (gloss session, `docs/GLOSS_PROMPT.md` step 1): 5 by `tools/rv/gloss_marker.py 3 --write` after the forms left over on Nov 17 were added to the shared script (label and quotation inside a longer remark or after a dash, numbered lists, glosses in single quotation marks, `(Mine, tentative.)` after the quotation); 7 more in single odd forms by a hand list through `gloss_marker.py --list` (exact text, found once in its line); every removed gloss is in `review/glosses_removed.tsv`. 13 labelled lines left in `review/glosses_left.tsv`: remarks (not glosses), our translations of the bhāṣya's introduction, and glosses whose label stands after a longer quoted passage (a reading is needed). Checked: all 243 script changes of Vols 3–8 read before writing (removed text with the text before and after it), the results re-read at 45 places; by script on every changed line: markers added = log rows, Devanagari and Kannada letters unchanged, brackets, quotation marks and italics balanced, no empty brackets, no space before a stop. Damaged: 0 (four faults of the new forms were found in the dry runs and corrected before the final write).
- 2026-11-26: tools/rv/refs_apply.py: reference names made uniform by the one list (../../../tmp/claude-0/-home-user-rik-translation/c297b4c4-404a-5969-9329-baebf0e5ffee/scratchpad/refs_unify.tsv), numbers untouched: ; every change is a row of review/refs_applied.tsv.
- 2026-11-26: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: ; every change is a row of review/refs_applied.tsv.

- 2026-11-26: `tools/rv/kn_full.py 3` made `vol3/Rigveda_Samhita_Vol3_Kannada_Text.md` from vol3/html/rig_3_1.md + rig_3_2.md: pages 2–647, 646 with text, gaps: none; picture blocks collapsed: 12 picture blocks in rig_3_1.md. Gates passed (page markers complete/in order; digit multiset per page equal to the supplied page; no Kannada letter lost apart from normalised label wording). Details: `vol3/review/kn_full_notes.md`. No English file touched; reference names not yet unified in this file (`refs_apply.py 3 --scripts kannada` preview only).
- 2026-11-28 front matter: the editor's Pīṭhike (from the supplied text, translated by tools/rv/en_front.py) inserted in the English file (before '## ') and in the Kannada file; 0 NOTE details in review/preface_notes.tsv.
- 2026-11-28 note (user): the garbled header 'ಪಿ ೧ ೦ ಕ್ಕೆ' at lines 152-153 of vol3/html/rig_3_1.md is the title of the Pīṭhike (ಪೀಠಿಕೆ misread). The inserted Pīṭhike (source lines 158-275) starts right after it, so nothing is missing before it; the source is not changed, the heading '## ಪೀಠಿಕೆ' / '## Preface (Pīṭhike)' stands in the .md files.
- 2026-11-28 (user: the preface must stand at the very top of the English file, as in the Kannada file): the English Preface section moved, unchanged, to directly under the title line (no line added, lost or changed; checked by script). It had been below the source/page-numbering notes (Vols 1–10) or the status note (Vol 14). Vols 7 and 8: the translator's note said 'placed here between the contents…'; reworded to say it is at the head of the file and where it stands in the book.

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (88 entries, 12 sūktas, pp. 1–641); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (88 entries, 12 sūktas, pp. 1–641); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (88 entries, 12 sūktas, pp. 1–641); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- legacy_to_rk.py: 611 heading lines (page, Ṛk and sūkta headings) of the page-structured file brought to the standard marks (page headings, #### Ṛk N); all old headings in review/legacy_headings.tsv; no other line touched.

- 2026-12-07 — tools/rv/normalize_opening.py: 20 lines of the head of the text taken out (invocation repeated by the print step's opening, Sanskrit aṣṭaka/adhyāya lines); list in review/opening_removed.tsv.

- 2026-12-07: `### Printed p. 1` mark added after the first sūkta heading (the page-structured file had the page-1 heading inside the removed invocation block).

- 2026-12-07: the second copy of the preface ("## Preface (Pīṭhike)" after the table of contents; every paragraph of it is also in the first copy, which keeps the working notes) taken out; text saved in review/preface_duplicate_removed.md.

### 2026-12-07 second pass, batch e1-647.tsv
| page | old → new | why |
|---|---|---|
| 17 | `(U. Sū. "1-154" [?])` → `(U. Sū. "1-154")` | SECOND-PASS Q2: Kannada p. 17 reads ೧-೧೫೪ |
| 23 | `(U. Sū. "1-154" [?])` → `(U. Sū. "1-154")` | SECOND-PASS Q2: Kannada p. 23 reads ೧-೧೫೪ |
| 33 | `"432–433" [?]` → `"432–433"` | SECOND-PASS Q2: Kannada p. 33 reads ೪೩೨-೪೩೩ |
| 54 | `After this, [?] (a short word, unclear), *śatṛ*` → `After this, *auṭ*, *śatṛ*` | SECOND-PASS Q1: Kannada p. 54 reads ಔಟ್, ಶತೃ, ಉಗಿತ್ (the suffix auṭ) |
| 71 | `7-2-10 [?], Kā. 6` → `2-7-102, Kā. 6` | SECOND-PASS Q1: Kannada p. 71 reads ಪಾ. ಸೂ. ೨-೭-೧೦೨ ಕಾ. ೬ |
| 77 | `(U. Sū. 5-[?])` → `(U. Sū. 5-722)` | SECOND-PASS Q1: Kannada p. 77 reads ಉ. ಸೂ. ೫-೭೨೨ |
| 77 | `6-1-7 [?], as read` → `6-1-7, as read` | SECOND-PASS Q2: Kannada p. 77 reads ಪಾ. ಸೂ. ೬-೧-೭ |
| 78 | `(Pā. Sū. 5-4-27 [?])` → `(Pā. Sū. 5-8-27)` | SECOND-PASS Q1: Kannada p. 78 reads ಪಾ. ಸೂ. ೫-೮-೨೭ |
| 80 | `2-6-69 [?], as read` → `2-6-69, as read` | SECOND-PASS Q2: Kannada p. 80 reads ಪಾ. ಸೂ. ೨-೬-೬೯ |
| 84 | `4-6-28 [?])` → `4-6-28)` | SECOND-PASS Q2: Kannada p. 84 reads ಉ. ಸೂ. ೪-೬-೨೮ |
| 84 | `(U. Sū. 4-6-27 [?])` → `(U. Sū. 4-6-72)` | SECOND-PASS Q1: Kannada p. 84 reads ಉ ಸೂ. ೪-೬-೭೨ |
| 84 | `(U. Sū. 4-6-[?])` → `(U. Sū. 4-6-62)` | SECOND-PASS Q1: Kannada p. 84 reads ಉ. ಸೂ. ೪-೬-೬೨ |
| 86 | `(U. Sū. 4-[?])` → `(U. Sū. 4-576)` | SECOND-PASS Q1: Kannada p. 86 reads ಉ. ಸೂ. ೪-೫೭೬ |
| 89 | `(U. Sū., number not clear [?])` → `(U. Sū. 3-497)` | SECOND-PASS Q1: Kannada p. 89 reads ಉ. ಸೂ. ೩-೪೯೭ |
| 90 | `(U. Sū. 4-167 [?])` → `(U. Sū. 4-167)` | SECOND-PASS Q2: Kannada p. 90 (Sāyaṇa block) reads ಉ. ೪-೧೬೭ |
| 91 | `Hotrā (Ni. 2-23 [?])` → `Hotrā (Ni. 2-23)` | SECOND-PASS Q2: Kannada p. 91 reads ನಿ. ೨-೨೩ |
| 91 | `Bhāratī (Ni. 2-23 [?])` → `Bhāratī (Ni. 2-23)` | SECOND-PASS Q2: Kannada p. 91 reads ನಿ. ೨-೨೩- |
| 91 | `Dhiṣaṇā (2-23 [?])` → `Dhiṣaṇā (2-23)` | SECOND-PASS Q2: Kannada p. 91 reads ೨-೨೩ |
| 91 | `Ni. 3-19 [?]` → `Ni. 3-19` | SECOND-PASS Q2: Kannada p. 91 reads ನಿ. ೩-೧೯ |
| 91 | `(Ni. 2-23 [?])` → `(Ni. 2-23)` | SECOND-PASS Q2: Kannada p. 91 reads ನಿ. ೨-೨೩ |
| 91 | `10-95-[?].` → `10-95-7.` | SECOND-PASS Q1: Kannada p. 91 reads ೧೦-೯೫-೭ |
| 91 | `4-607 [?], as read` → `4-607, as read` | SECOND-PASS Q2: Kannada p. 91 reads ಉ.ಸೂ. ೪-೬೦೭ |
| 93 | `(U. Sū. 3-110 [?])` → `(U. Sū. 3-390)` | SECOND-PASS Q1: Kannada p. 93 reads ಉ. ಸೂ. ೩-೩೯೦ |
| 95 | `2-2-81 [?], as read` → `2-2-41, as read` | SECOND-PASS Q1: Kannada p. 95 reads ಉ. ಸೂ. ೨-೨-೪೧ |
| 95 | `2-240 [?], as read` → `2-240, as read` | SECOND-PASS Q2: Kannada p. 95 reads ಉ. ಸೂ. ೨-೨೪೦ |
| 98 | `4-6-28 [?], as read` → `4-6-28, as read` | SECOND-PASS Q2: Kannada p. 98 reads ಉ. ಸೂ. ೪-೬-೨೮ |
| 104 | `(Ṛ. Saṃ. 6-52-14 [?])` → `(Ṛ. Saṃ. 6-52-15)` | SECOND-PASS Q1: Kannada p. 104 reads ಋ. ಸಂ. ೬-೫೨-೧೫ |
| 105 | `(Ni. 3-30 [?], as read)` → `(Ni. 3-22, as read)` | SECOND-PASS Q1: Kannada p. 105 reads ನಿ. ೩-೨೨ |
| 106 | `(U. Sū. 2-[?])` → `(U. Sū. 2-242)` | SECOND-PASS Q1: Kannada p. 106 reads ಉ. ಸೂ. ೨-೨೪೨ |
| 106 | `4-1-12 [?], as read` → `4-1-12, as read` | SECOND-PASS Q2: Kannada p. 106 reads ಪಾ. ಸೂ ೪-೧-೧೨ |
| 106 | `Vā. 4444 [?]` → `Vā. 545` | SECOND-PASS Q1: Kannada p. 106 reads ಪಾ. ಸೂ. ೧-೧-೭೨ ವಾ ೫೪೫ |
| 106 | `Pā. Sū. 1-1-72 Vā. 4445 [?]` → `Pā. Sū. 1-1-82 Vā. 546` | SECOND-PASS Q1: Kannada p. 106 reads ಪಾ. ಸೂ. ೧-೧-೮೨ ವಾ ೫೪೬ |
| 108 | `1-144 [?], as read` → `1-148, as read` | SECOND-PASS Q1: Kannada p. 108 reads ಉ. ಸೂ. ೧-೧೪೮ |
| 108 | `7-2-10-6 [?], as read` → `7-2-10-6, as read` | SECOND-PASS Q2: Kannada p. 108 reads ಪಾ. ಸೂ. ಪಾ. ಮಾ. ೭-೨-೧೦-೬ |
| 108 | `8-8-41 [?], as read` → `8-8-41, as read` | SECOND-PASS Q2: Kannada p. 108 reads ಪಾ. ಸೂ. ೮-೮-೪೧ |
| 112 | `(U. Sū. 3-75 [?])` → `(U. Sū. 3-75)` | SECOND-PASS Q2: Kannada p. 112 (Sāyaṇa block) reads ಉ. ೩-೭೫ |
| 114 | `[as printed] (U. Sū. 3-29 [?])` → `[as printed] (U. Sū. 3-289)` | SECOND-PASS Q1: Kannada p. 114 reads ಉ. ಸೂ. ೩-೨೮೯ |
| 114 | `(U. Sū. 3-26 [?])` → `(U. Sū. 3-286)` | SECOND-PASS Q1: Kannada p. 114 reads ಉ. ಸೂ. ೩-೨೮೬ |
| 114 | `yū ca* (U. Sū. 3-29 [?])` → `yū ca* (U. Sū. 3-289)` | SECOND-PASS Q1: Kannada p. 114 reads ಉ. ಸೂ. ೩-೨೮೯ |
| 114 | `(Paribhā. 51 [?])` → `(Paribhā. 51)` | SECOND-PASS Q2: Kannada p. 114 reads ಪರಿಭಾ. ೫೧ |
| 115 | `(3-6-14 [?], as read)` → `(3-6-15, as read)` | SECOND-PASS Q1: Kannada p. 115 reads ೩-೬-೧೫ |
| 115 | `(U. Sū. 3-75 [?])` → `(U. Sū. 3-355)` | SECOND-PASS Q1: Kannada p. 115 reads ಉ ಸೂ. ೩-೩೫೫ |
| 116 | `(U. Sū. 4-6-28 [?])` → `(U. Sū. 4-6-28)` | SECOND-PASS Q2: Kannada p. 116 reads ಉ. ಸೂ. ೪-೬-೨೮ |
| 121 | `(U. Sū. 3-32 [?])` → `(U. Sū. 3-317)` | SECOND-PASS Q1: Kannada p. 121 reads ಉ. ಸೂ ೩-೩೧೭ |
| 144 | `(U. Sū. 1-137 [?])` → `(U. Sū. 1-137)` | SECOND-PASS Q2: Kannada p. 144 reads ಉ. ಸೂ. ೧-೧೩೭ |
| 145 | `(Pā. Sū. 6-1-197 [?])` → `(Pā. Sū. 6-1-167)` | SECOND-PASS Q1: Kannada p. 145 reads ಪಾ. ಸೂ. ೬-೧-೧೬೭ |
| 146 | `(Phi. Sū. 82 [?])` → `(Phi. Sū. 82)` | SECOND-PASS Q2: Kannada p. 146 reads ಫಿ. ಸೂ. ೮೨ |
| 165 | `4-628 [?], as read` → `4-628, as read` | SECOND-PASS Q2: Kannada p. 165 reads ಉ. ಸೂ. ೪-೬೨೮ |
| 168 | `7-1-70 [?], as read` → `7-1-70, as read` | SECOND-PASS Q2: Kannada p. 168 reads ಪಾ. ಸೂ. ೭-೧-೭೦ |
| 170 | `(Pari. Śe. [?])` → `(Pari. Śe. 79)` | SECOND-PASS Q1: Kannada p. 170 reads ಪರಿ. ಶೇ. ೭೯ |
| 202 | `(U. Sū. 4-[?] in the small type` → `(U. Sū. 4-555 in the small type` | SECOND-PASS Q1: Kannada p. 202 reads ಉ. ಸೂ. ೪-೫೫೫ |
| 253 | `2-…; the digits are not clear [?])` → `2-242)` | SECOND-PASS Q1: Kannada p. 253 reads ಉ. ಸೂ. ೨-೨೪೨ |
| 274 | `pā. sū. 6-4-[?]6 | iti` → `pā. sū. 6-4-76 | iti` | SECOND-PASS Q1: Kannada p. 274 reads ಪಾ. ೬-೪-೭೬ (Sāyaṇa block) |
| 275 | `u. 4-[?] | ityasi` → `u. 4-227 | ityasi` | SECOND-PASS Q1: Kannada p. 275 reads ಉ. ೪-೨೨೭ (Sāyaṇa block) |
| 275 | `Uṇ. 4-[?];` → `Uṇ. 4-227;` | SECOND-PASS Q1: Kannada p. 275 reads ಉ. ೪-೨೨೭ (Sāyaṇa block) |
| 276 | `(Pā. Sū. 6-4-[?]6)` → `(Pā. Sū. 6-4-76)` | SECOND-PASS Q1: Kannada p. 276 reads ಪಾ. ಸೂ ೬-೪-೭೬ |
| 276 | `(Uṇ. Sū. 4-[?])` → `(Uṇ. Sū. 4-667)` | SECOND-PASS Q1: Kannada p. 276 reads ಉ. ಸೂ. ೪-೬೬೭ |
| 279 | `anna (Ni. 3-[?])` → `anna (Ni. 3-9)` | SECOND-PASS Q1: Kannada p. 279 reads ನಿ. ೩-೯ |
| 279 | `dhana (Ni. 3-[?])` → `dhana (Ni. 3-9)` | SECOND-PASS Q1: Kannada p. 279 reads ನಿ. ೩-೯ |
| 281 | `pā. sū. 6-3-[?] | ityaluk` → `pā. sū. 6-3-21-4 | ityaluk` | SECOND-PASS Q1: Kannada p. 281 reads ಪಾ. ೬.೩.೨೧.೪ (Sāyaṇa block, printed with stops) |
| 283 | `(Pā. Sū. 6-1-2[?])` → `(Pā. Sū. 6-1-212)` | SECOND-PASS Q1: Kannada p. 283 reads ಪಾ. ಸೂ. ೬-೧-೨೧೨ |
| 283 | `(Pā. Sū. 6-1-1[?])` → `(Pā. Sū. 6-1-176)` | SECOND-PASS Q1: Kannada p. 283 reads ಪಾ. ಸೂ. ೬-೧-೧೭೬ |
| 283 | `(Pā. Sū. 6-3-[?])` → `(Pā. Sū. 6-3-21-4)` | SECOND-PASS Q1: Kannada p. 283 reads ಪಾ. ಸೂ. ೬-೩-೨೧-೪ |
| 283 | `3-1-5[?]` → `3-1-83` | SECOND-PASS Q1: Kannada p. 283 reads ಪಾ ಸೂ. ೩-೧-೮೩ |
| 285 | `pā. sū. 6-1-[?] | iti vibhakter` → `pā. sū. 6-1-179 | iti vibhakter` | SECOND-PASS Q1: Kannada p. 285 reads ಪಾ. ೬-೧-೧೭೯ (Sāyaṇa block) |
| 285 | `Pā. Sū. 6-1-[?])` → `Pā. Sū. 6-1-179)` | SECOND-PASS Q1: Kannada p. 285 reads ಪಾ. ೬-೧-೧೭೯ (Sāyaṇa block) |
| 286 | `4-32-[?]3;` → `4-32-53;` | SECOND-PASS Q1: Kannada p. 286 reads ಋ. ಸಂ. ೪-೩೨-೫೩ |
| 315 | `6-1-1[?]5-3` → `6-1-145-3` | SECOND-PASS Q1: Kannada p. 315 reads ಪಾ. ಸೂ. ೬-೧-೧೪೫-೩ |
| 346 | `[20, 21] [?]` → `[20, 21]` | SECOND-PASS Q2: Kannada p. 346 reads ವರ್ಗ—೨೦, ೨೧ |
| 352 | `4-6[?]8, as printed` → `4-628, as printed` | SECOND-PASS Q1: Kannada p. 352 reads ಉ ಸೂ. ೪-೬೨೮ |
| 356 | `4-6[?]8, as printed` → `4-628, as printed` | SECOND-PASS Q1: Kannada p. 356 reads ಉ ಸೂ. ೪-೬೨೮ |
| 365 | `3-3[?]8,` → `3-378,` | SECOND-PASS Q1: Kannada p. 365 reads ಉ. ಸೂ. ೩-೩೭೮ |
| 455 | `File's U. Sū. 3-40 [?]` → `File's U. Sū. 3-40` | SECOND-PASS Q2: Kannada p. 455 (Sāyaṇa block) reads ಉ ೩-೪೦ |
| 455 | `U. Sū. 1-6 [?] (confirmed)` → `U. Sū. 1-6 (confirmed)` | SECOND-PASS Q2: Kannada p. 455 (Sāyaṇa block) reads ಉ. ೧-೬ |
| 473 | `7-[?]-102` → `7-2-102` | SECOND-PASS Q1: Kannada p. 473 reads ಪಾ. ಸೂ. ೭-೨-೧೦೨ |
| 522 | `of the [?]th sūkta` → `of the 69th sūkta` | SECOND-PASS Q1: Kannada p. 522 reads ಹತ್ತನೆಯ ಮಂಡಲದ ೬೯ನೆಯ ಸೂಕ್ತ |
| 522 | `but not clear [?])` → `but not clear)` | SECOND-PASS Q2: Kannada p. 522 reads ೬೯ (agrees with the printed form named) |
| 560 | `8-46-27 [?] [as the source` → `8-46-27 [as the source` | SECOND-PASS Q2: Kannada (p. 562 block) reads ಋ. ಸಂ. ೮-೪೬-೨೭ |
| 535 | `mī [?] vīra` → `mī vīra` | SECOND-PASS Q2: Kannada p. 537 reads ರಾಜಾ ಮೀ ವೀರ (quotation in the special topics) |
| 147 | `इत्यस्मिको [?]` → `इत्याष्टमिको` | SECOND-PASS Q1: Kannada p. 147 reads ತಿಙ್ಜನಿತ ಇತ್ಯಾಷ್ಟಮಿಕೋ ನಿಘಾತಃ (the word ಇತ್ಯಾಷ್ಟಮಿಕೋ) |
| 147 | `ityasmiko [?]` → `ityāṣṭamiko` | SECOND-PASS Q1: Kannada p. 147 reads ಇತ್ಯಾಷ್ಟಮಿಕೋ |
| 274 | `६-४-[?]६ । इत` → `६-४-७६ । इत` | SECOND-PASS Q1: Kannada p. 274 reads ಪಾ. ೬-೪-೭೬ (Sāyaṇa block) |
| 275 | ` ४-[?]` → ` ४-२२७` | SECOND-PASS Q1: Kannada p. 275 reads ಉ. ೪-೨೨೭ (Sāyaṇa block) |
| 281 | `६-३-[?] । इत्` → `६-३-२१-४ । इत्` | SECOND-PASS Q1: Kannada p. 281 reads ಪಾ. ೬.೩.೨೧.೪ (Sāyaṇa block, printed with stops) |
| 285 | `६-१-[?] । इति` → `६-१-१७९ । इति` | SECOND-PASS Q1: Kannada p. 285 reads ಪಾ. ೬-೧-೧೭೯ (Sāyaṇa block) |
| 535 | `मी [?] वीर` → `मी वीर` | SECOND-PASS Q2: Kannada p. 537 reads ರಾಜಾ ಮೀ ವೀರ (quotation in the special topics) |
- 2026-12-09: tools/rv/kn_sukta_heads.py: 13 Sūkta headings placed before the Sāyaṇa introduction of their sūkta (A3/N9), Preface ended at printed p. 1 (Maṇḍala heading: added); only heading and blank lines changed.
