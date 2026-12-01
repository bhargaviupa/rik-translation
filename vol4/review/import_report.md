# Vol 4: import report (rv import)

English file cut into 1574 pieces; units now 1570 (173 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 4285
- of these under a Ṛk: 4000; in sūkta introductions: 121; in the front matter: 164
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 4285
- not placed (their piece has no unit): 0 in 3 pieces: (1, 35, 3, 'bhashya'), (1, 38, 15, 'bhashya'), (1, 46, 2, 'bhashya')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 22: 4.1.033.01.loose, 4.1.033.12.bhavartha, 4.1.035.01.pratipada, 4.1.036.01.pada, 4.1.036.07.bhavartha, 4.1.036.09.pratipada, 4.1.038.02.pada, 4.1.038.06.pada, 4.1.038.11.bhavartha, 4.1.038.12.vishesha, 4.1.039.03.pratipada, 4.1.039.06.pratipada, 4.1.041.04.bhavartha, 4.1.042.01.bhavartha, 4.1.042.05.vishesha, 4.1.043.01.pratipada, 4.1.043.08.grammar, 4.1.044.05.pada, 4.1.044.10.bhavartha, 4.1.045.03.pratipada, 4.1.045.03.bhavartha, 4.1.046.13.grammar
- units that should have English and have none: 1: 4.1.043.01.grammar

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 483
- equal to the source, letter for letter: 32
- no block in the English file: 1
- units that differ: 4.1.033.01.pada, 4.1.033.01.bhashya, 4.1.033.02.samhita, 4.1.033.02.pada, 4.1.033.02.bhashya, 4.1.033.03.samhita, 4.1.033.03.pada, 4.1.033.03.bhashya, 4.1.033.04.samhita, 4.1.033.04.pada, 4.1.033.04.bhashya, 4.1.033.05.samhita, 4.1.033.05.pada, 4.1.033.05.bhashya, 4.1.033.06.samhita, 4.1.033.06.pada, 4.1.033.06.bhashya, 4.1.033.07.samhita, 4.1.033.07.pada, 4.1.033.07.bhashya

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 429 (pā. sū. 207, ṛ. saṃ. 91, u. sū. 40, ni. 32, ā. 30, Pā. 8, tai. saṃ. 6, ai. brā. 4, vā. 2, ai. ā. 1, Uṇ. 1, Vā. Sū. 1, Ṛ. Sū. 1, Pā. Ma. 1, śa. brā. 1, pā. 1, Ṛ. Sa. 1, ma. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 657
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 191
- headings that name the running sūkta (not taken over): 4
- other headings kept as text: 10
- page headings (not taken over: pages come from the Kannada side): 275
- part labels: 1414
- sūktas entered at their heading or title line: 14
- text standing on a label line, kept: 587
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 100
- verses without a Saṃhitā label, found by their letters (a Pada label follows): 1
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 173
