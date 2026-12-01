# Vol 3: import report (rv import)

English file cut into 1657 pieces; units now 1704 (189 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 3231
- of these under a Ṛk: 2951; in sūkta introductions: 129; in the front matter: 151
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 3231
- not placed (their piece has no unit): 0 in 10 pieces: (1, 22, 11, 'pada'), (1, 23, 13, 'bhashya'), (1, 23, 13, 'pada'), (1, 23, 6, 'pada'), (1, 24, 10, 'pada'), (1, 24, 11, 'pada'), (1, 24, 2, 'pada'), (1, 24, 4, 'pada'), (1, 24, 7, 'pada'), (1, 24, 9, 'pada')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 5: 3.1.022.16.bhavartha, 3.1.022.21.pratipada, 3.1.025.15.grammar, 3.1.026.09.bhavartha, 3.1.032.01.bhashya
- units that should have English and have none: 59: 3.1.026.10.grammar, 3.1.027.01.grammar, 3.1.027.02.grammar, 3.1.027.03.grammar, 3.1.027.04.grammar, 3.1.027.05.grammar, 3.1.027.06.grammar, 3.1.027.07.grammar, 3.1.027.08.grammar, 3.1.027.09.grammar, 3.1.027.10.grammar, 3.1.027.11.grammar, 3.1.027.12.grammar, 3.1.027.13.grammar, 3.1.028.01.grammar

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 400
- equal to the source, letter for letter: 97
- no block in the English file: 60
- units that differ: 3.1.020.01.samhita, 3.1.020.01.bhashya, 3.1.020.02.pada, 3.1.020.02.bhashya, 3.1.020.03.samhita, 3.1.020.03.pada, 3.1.020.03.bhashya, 3.1.020.04.samhita, 3.1.020.04.bhashya, 3.1.020.05.pada, 3.1.020.05.bhashya, 3.1.020.06.samhita, 3.1.020.06.pada, 3.1.020.06.bhashya, 3.1.020.07.pada, 3.1.020.07.bhashya, 3.1.020.08.samhita, 3.1.020.08.pada, 3.1.020.08.bhashya, 3.1.021.01.samhita

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 175 (pā. sū. 80, u. sū. 22, Vā. 10, ni. 10, ai. brā. 9, Phi. sū. 6, ā. 6, pā. 6, vā. 4, ma. 4, ṛ. saṃ. 4, tai. saṃ. 3, ṛ. 2, tai. brā. 2, Ṛ. saṃ. 1, Uṇ. 1, Āś. 1, phi. 1, U. 1, Pā. sū. 1, u. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 731
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 2
- headings that name the running sūkta (not taken over): 1
- other headings kept as text: 8
- page headings (not taken over: pages come from the Kannada side): 594
- part labels: 1459
- sūktas entered at their heading or title line: 13
- text standing on a label line, kept: 389
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 1003
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 189
