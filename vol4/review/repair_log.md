
- **Nov 17 2026, glosses of quoted passages replaced by the marker `**GLOSS**`** (user: glosses are to come from our own edition, requirement B3.5): 33 labelled glosses in exact forms replaced whole by `tools/rv/gloss_marker.py 4 --write`; every removed gloss is kept in `review/glosses_removed.tsv` (line, form, text); 79 labelled lines in other forms left unchanged and listed in `review/glosses_left.tsv`. Checked: 682 changes of all volumes listed before writing, 30 read before and after, none damaged; marker count equals removed rows.
- 2026-11-18: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: en deva 250, en latin 1227, en latin-twin 255; every change is a row of review/refs_applied.tsv.

- **Nov 18 2026, labelled glosses in further forms replaced by the marker `**GLOSS**`** (gloss session, `docs/GLOSS_PROMPT.md` step 1): 49 by `tools/rv/gloss_marker.py 4 --write` after the forms left over on Nov 17 were added to the shared script (label and quotation inside a longer remark or after a dash, numbered lists, glosses in single quotation marks, `(Mine, tentative.)` after the quotation); every removed gloss is in `review/glosses_removed.tsv`. 31 labelled lines left in `review/glosses_left.tsv`: remarks (not glosses), our translations of the bhāṣya's introduction, and glosses whose label stands after a longer quoted passage (a reading is needed). Checked: all 243 script changes of Vols 3–8 read before writing (removed text with the text before and after it), the results re-read at 45 places; by script on every changed line: markers added = log rows, Devanagari and Kannada letters unchanged, brackets, quotation marks and italics balanced, no empty brackets, no space before a stop. Damaged: 0 (four faults of the new forms were found in the dry runs and corrected before the final write).
- 2026-11-19: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: en latin 2; every change is a row of review/refs_applied.tsv.

- 2026-11-26: `tools/rv/kn_full.py 4` made `vol4/Rigveda_Samhita_Vol4_Kannada_Text.md` from vol4/html/rig_4_1.md + rig_4_2.md: pages 2–608, 602 with text, gaps: 5 (187, 227, 304, 326, 534: no running head of their own); picture blocks collapsed: none. Gates passed (page markers complete/in order; digit multiset per page equal to the supplied page; no Kannada letter lost apart from normalised label wording). Details: `vol4/review/kn_full_notes.md`. No English file touched; reference names not yet unified in this file (`refs_apply.py 4 --scripts kannada` preview only).
- 2026-11-28 front matter: the editor's Pīṭhike (from the supplied text, translated by tools/rv/en_front.py) inserted in the English file (before '## ') and in the Kannada file; 0 NOTE details in review/preface_notes.tsv.

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (79 entries, 14 sūktas, pp. 1–573); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).
- 2026-11-28 note (user): line 117 of vol4/html/rig_4_1.md, 'ಪಿ ೯ ಠ ಕೆ.', is the garbled title of the Pīṭhike (ಪೀಠಿಕೆ). The inserted text (source lines 118-236) starts right after it and ends at the signature (line 235), so nothing is missing; the source is not changed.
- 2026-11-28 note (user): line 117 of vol4/html/rig_4_1.md, 'ಪಿ ೯ ಠ ಕೆ.', is the garbled title of the Pīṭhike (ಪೀಠಿಕೆ). The inserted text (source lines 118-236) starts right after it and ends at the signature (line 235), so nothing is missing; the source is not changed.
- 2026-11-28 (user: the preface must stand at the very top of the English file, as in the Kannada file): the English Preface section moved, unchanged, to directly under the title line (no line added, lost or changed; checked by script). It had been below the source/page-numbering notes (Vols 1–10) or the status note (Vol 14). Vols 7 and 8: the translator's note said 'placed here between the contents…'; reworded to say it is at the head of the file and where it stands in the book.

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (79 entries, 14 sūktas, pp. 1–573); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (79 entries, 14 sūktas, pp. 1–573); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (79 entries, 14 sūktas, pp. 1–573); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-12-05 — tools/rv/normalize_opening.py: 9 lines of the head of the text taken out (invocation repeated by the print step's opening, Sanskrit aṣṭaka/adhyāya lines); list in review/opening_removed.tsv.

- legacy_to_rk.py: 497 heading lines (page, Ṛk and sūkta headings) of the page-structured file brought to the standard marks (page headings, #### Ṛk N); all old headings in review/legacy_headings.tsv; no other line touched.

- 2026-12-07: second copy of the preface taken out (every paragraph also in the first copy; text in review/preface_duplicate_removed.md); Sanskrit part of the adhyāya heading, the IAST invocation line and the Om line taken out (opening_removed.tsv).

### 2026-12-07 second pass, batch e1-end.tsv
| page | old → new | why |
|---|---|---|
| 17 | `४ [?])` → `४)` | SECOND-PASS Q2: Kannada pp. 19-20 reads ಋ. ಸಂ. ೩-೨೯-೧೪ |
| 17 | `२ [?])` → `२)` | SECOND-PASS Q2: Kannada pp. 19-20 reads ಋ. ಸಂ. ೧೦-೬೯-೧೨ |
| 17 | `4 [?])` → `4)` | SECOND-PASS Q2: Kannada pp. 19-20 reads ಋ. ಸಂ. ೩-೨೯-೧೪ |
| 17 | `12 [?])*` → `12)*` | SECOND-PASS Q2: Kannada pp. 19-20 reads ಋ. ಸಂ. ೧೦-೬೯-೧೨ |
| 26 | `-9 [?] f` → `-9 f` | SECOND-PASS Q2: Kannada p. 31 reads ಪಾ. ಸೂ. ೬-೧-೯ |
| 56 | `१-१४[?]` → `१-१४५` | SECOND-PASS Q1: Kannada p. 56 reads ಉ. ೧೧೪೫ (hyphen not printed); read 1-145 |
| 56 | `1-14[?]` → `1-145` | SECOND-PASS Q1: Kannada p. 56 reads ಉ. ೧೧೪೫ (hyphen not printed); read 1-145 |
| 67 | `ं त्वदीयसं[?]लनेन च` → `ं त्वदीयपरिपालनेन च` | SECOND-PASS Q1: Kannada p. 67 reads ತ್ವದೀಯಪರಿಪಾಲನೇನ; Devanagari made with sp_sanskrit.py |
| 67 | `tvadīyasaṃ[?]lanena` → `tvadīyaparipālanena` | SECOND-PASS Q1: Kannada p. 67 reads ತ್ವದೀಯಪರಿಪಾಲನೇನ; IAST made with sp_sanskrit.py |
| 67 | `[?] …` → `protection` | SECOND-PASS Q1: Kannada p. 67 reads ತ್ವದೀಯಪರಿಪಾಲನೇನ (tvadīyaparipālanena, through your protection) |
| 91 | `5[?]-` → `5-` | SECOND-PASS Q1: Kannada p. 91 reads ಋ. ಸಂ. ೧-೫-೪ |
| 127 | `n" [?]; ` → `n"; ` | SECOND-PASS Q2: Kannada p. 131 reads ಇದರಲ್ಲಿ ಹತ್ತು ಋಕ್ಕುಗಳಿರುವವು (ten) |
| 132 | `0[?];` → `07;` | SECOND-PASS Q1: Kannada p. 134 reads ಉ. ಸೂ. ೪-೫೦೭ |
| 155 | `' [?].` → `'.` | SECOND-PASS Q2: Kannada p. 155 has the bhāṣya sentence sarveṣāṃ bhūtānāṃ prāṇān ādāyodeti, as the English renders it |
| 166 | `-[?]]` → `-149]` | SECOND-PASS Q1: Kannada p. 167 reads ಉ. ಸೂ. ೧-೧೪೯ |
| 171 | `-2 [?]),` → `-2),` | SECOND-PASS Q2: Kannada p. 171 reads ೧೯-೪೬-೨ and the other numbers as the English has them |
| 171 | `119[?]th` → `192nd` | SECOND-PASS Q1: Kannada p. 172 reads ೧೯೨ ನೇ ಧಾತು |
| 179 | `सिद्ध[?]न्वेति` → `सिद्धमेवेति` | SECOND-PASS Q1: Kannada p. 179 reads ಸಿದ್ಧಮೇವೇತಿ; Devanagari made with sp_sanskrit.py |
| 179 | `siddha[?]nveti` → `siddhameveti` | SECOND-PASS Q1: Kannada p. 179 reads ಸಿದ್ಧಮೇವೇತಿ; IAST made with sp_sanskrit.py |
| 181 | `pṝbhidi—* [?]` → `pṛbhidi—*` | SECOND-PASS Q1: Kannada p. 181 reads ಪೃಭಿದಿ (short ṛ), U. Sū. ೧-೨೩ |
| 184 | `Ni. [?]-2[?]` → `Ni. 5-25` | SECOND-PASS Q1: Kannada p. 184 reads ನಿ.೫-೨೫ |
| 185 | `2-26 [?]` → `2-266` | SECOND-PASS Q1: Kannada p. 185 reads ಉ. ಸೂ. ೨-೨೬೬ |
| 188 | `28 [?] a` → `28 a` | SECOND-PASS Q2: Kannada p. 188 reads ಉ. ಸೂ. ೪-೬೨೮ |
| 191 | `U. Sū. 1-152 [?], as printed here; 1-158 [?] in the bhāṣya tail` → `U. Sū. 1-157, as printed here; 1-158 in the bhāṣya tail` | SECOND-PASS Q1: Kannada p. 191 reads ಉ ಸೂ. ೧-೧೫೭ in the grammar note and p. 190 reads ಉ. ೧-೧೫೮ in the bhāṣya tail |
| 202 | `Paribhā. 9[?]` → `Paribhā. 95` | SECOND-PASS Q1: Kannada p. 202 reads ಪರಿಭಾ. ೯೫ |
| 217 | `Paribhā. 3[?]` → `Paribhā. 35` | SECOND-PASS Q1: Kannada p. 217 reads ಪರಿಭಾ ೩೫ |
| 241 | `१ [?])` → `१)` | SECOND-PASS Q2: Kannada p. 241 reads ಋ. ಸಂ. ೬-೪೫-೧ |
| 241 | `-1 [?])*` → `-1)*` | SECOND-PASS Q2: Kannada p. 241 reads ಋ. ಸಂ. ೬-೪೫-೧ |
| 246 | `Ni. 3-[?]` → `Ni. 3-7` | SECOND-PASS Q1: Kannada p. 246 reads ನಿ. ೩-೭ |
| 251 | `७-१८ [?]` → `२-१८` | SECOND-PASS Q1: Kannada p. 251 reads ಆ. ೨_೧೮ and ಆ. ೨-೧೮ |
| 251 | ` 7-18 [?] ` → ` 2-18 ` | SECOND-PASS Q1: Kannada p. 251 reads ಆ. ೨_೧೮ and ಆ. ೨-೧೮ |
| 251 | ` 7-18 [?];` → ` 2-18;` | SECOND-PASS Q1: Kannada p. 251 reads ಆ. ೨-೧೮ |
| 251 | `7-18 [?]), in the section *tathā tataḥ*, the sūtra '*krīḷaṃ vaḥ śardho mārutam* (Ṛ. Saṃ. 1` → `2-18), in the section *tathā tataḥ*, the sūtra '*krīḷaṃ vaḥ śardho mārutam* (Ṛ. Saṃ. 1-37-` | SECOND-PASS Q1: Kannada p. 251 reads ಆ. ೨-೧೮ and ಋ. ಸಂ. ೭-೫೯-೧೬ |
| 263 | `6-4-109 [?]` → `6-3-109` | SECOND-PASS Q1: Kannada p. 263 reads ಕಾ. ೬-೩-೧೦೯ |
| 264 | `" [?] ` → `" ` | SECOND-PASS Q2: Kannada p. 264 reads ಉ.ಸೂ. ೪-೪೯೬ (as printed) |
| 269 | `-5 [?] a` → `-5 a` | SECOND-PASS Q2: Kannada p. 269 reads ನಿ. ೨-೫ |
| 279 | `2-13 [?]` → `2-15` | SECOND-PASS Q1: Kannada p. 280 reads ನಿ. ೨-೧೫ |
| 316 | `nt [?]; ` → `nt; ` | SECOND-PASS Q2: Kannada p. 318 reads ಪಾ. ಸೂ ೭-೧-೯೧ (as the English has it) |
| 319 | `pā. sū. 4-1-85 | iti p` → `pā. sū. 4-1-85-2 | iti p` | SECOND-PASS Q1: Kannada p. 320 reads ಪಾ. ೪-೧-೮೫-೨; IAST twin |
| 319 | `४-१-८४ [?]` → `४-१-८५-२` | SECOND-PASS Q1: Kannada p. 320 reads ಪಾ. ೪-೧-೮೫-೨ |
| 321 | `s doubtful [?]]: *asun*;` → `s doubtful]: *asun*;` | SECOND-PASS Q2: Kannada p. 323 reads ಉ. ಸೂ. ೪-೬-೨೮ |
| 336 | `"4-6-28" as read, as in Rik 11; middle and last groups doubtful [?]]` → `"4-628" as read, as in Rik 11; middle and last groups doubtful]` | SECOND-PASS Q1: Kannada p. 337 reads ಉ. ಸೂ. ೪-೬೨೮ |
| 350 | `59 [?] |` → `59 |` | SECOND-PASS Q2: Kannada p. 352 reads ಪಾ. ಸೂ. ೩-೨-೫೯ |
| 382 | `४८ [?] ।` → `४८ ।` | SECOND-PASS Q2: Kannada p. 382 reads ಪಾ. ೪-೨-೪೮ |
| 382 | `48 [?] |` → `48 |` | SECOND-PASS Q2: Kannada p. 382 reads ಪಾ. ೪-೨-೪೮ |
| 382 | `8 [?]]` → `8]` | SECOND-PASS Q2: Kannada p. 382 reads ಪಾ. ೪-೨-೪೮ |
| 386 | `6 [?]]` → `6]` | SECOND-PASS Q2: Kannada p. 387 reads ಉ. ೪-೨೨೬ |
| 452 | `5-[?]-[?]29` → `5-3-929` | SECOND-PASS Q1: Kannada p. 453 reads ಪಾ. ಸೂ. ೫-೩-೯೨೯ (applied as printed) |
| 462 | `U. Sū. 1-144 [?]]` → `U. Sū. 1-1-144]` | SECOND-PASS Q1: Kannada p. 462 reads ಉ. ೧-೧-೧೪೪ |
| 466 | `2-169 [?]: third digit 6 or 7` → `2-22` | SECOND-PASS Q1: Kannada p. 466 reads ಉ. ೨-೨೨ (ರೋದೇರ್ಣಿಲುಕ್ಚ) |
| 507 | ` [?]]; first-syllable acute as *nit*; *svāhutam* — root *hu dānādanayoḥ*; '*āhūyate 'smin*` → `]; first-syllable acute as *nit*; *svāhutam* — root *hu dānādanayoḥ*; '*āhūyate 'smin*': *` | SECOND-PASS Q2: Kannada p. 507 reads ಉ. ೪-೨ and ಪಾ. ೧-೪-೯೪ |
| 513 | ` 4-1-85 [?] ` → ` 4-1-85-3 ` | SECOND-PASS Q1: Kannada p. 513 reads ಪಾ ೪-೧-೮೫.೩ (devād yañau); the Devanagari twin already has ४-१-८५-३ |
| 513 | ` 4-1-85 [?]]` → ` 4-1-85-3]` | SECOND-PASS Q1: Kannada p. 513 reads ಪಾ ೪-೧-೮೫.೩ |
| 543 | `3-3-2-1, 10-5 [the last two groups split over a line; how they join is unclear [?]]; 6-6-6` → `3-3-2-1; 5-4-10-5; 6-6-6-1` | SECOND-PASS Q1: Kannada p. 545 reads ೩-೩-೨-೧ ೫-೪-೧೦-೫ ; ೬-೬-೬-೧ |
| 543 | `Ni. 7-24; the first digit is the 2/7 glyph, read 7 [?]` → `Ni. 2-24` | SECOND-PASS Q1: Kannada p. 545 reads (ನಿ. ೨-೨೪) |
| 592 | ` [?] । इत्याकारस्य इसादेशः । अत्र लोपोऽभ्यासस्य । पा. सू. ७-४-५८ [?] । इत्यभ्यासलोपः । सः ` → ` । इत्याकारस्य इसादेशः । अत्र लोपोऽभ्यासस्य । पा. सू. ७-४-५८ । इत्यभ्यासलोपः । सः स्यार्धध` | SECOND-PASS Q2: Kannada pp. 594-595 read ಪಾ. ಸೂ. ೭-೪-೫೪, ೭-೪-೫೮, ೭-೪-೪೯ |
| 592 | ` [?] | ity ākārasya isādeśaḥ | atra lopo 'bhyāsasya | pā. sū. 7-4-58 [?] | ity abhyāsalopa` → ` | ity ākārasya isādeśaḥ | atra lopo 'bhyāsasya | pā. sū. 7-4-58 | ity abhyāsalopaḥ | saḥ ` | SECOND-PASS Q2: Kannada pp. 594-595 read ಪಾ. ಸೂ. ೭-೪-೫೪, ೭-೪-೫೮, ೭-೪-೪೯ |

### 2026-12-07 second pass, batch e1-end_2.tsv
| page | old → new | why |
|---|---|---|
| iv | `–[?] ` → `–iv ` | SECOND-PASS Q1: Kannada front matter has Roman page marks ii, iii, iv after the unmarked first page, so the preface runs i-iv |
| iv | `ā* [?] |` → `ā* |` | SECOND-PASS Q2: Kannada p. 571 reads ಏಷೋ ಉಷಾ |
- 2026-12-09: tools/rv/kn_sukta_heads.py: 14 Sūkta headings placed before the Sāyaṇa introduction of their sūkta (A3/N9), Preface ended at printed p. 1 (Maṇḍala heading: added); only heading and blank lines changed.
- 2026-12-09: tools/rv/en_headings_missing.py: 0 Sūkta headings added before the title block of their sūkta, 0 headings completed with the Maṇḍala, Maṇḍala heading added (heading lines only; no other text changed).
