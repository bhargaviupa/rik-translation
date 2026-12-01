# Vol 9: import report (rv import)

English file cut into 1226 pieces; units now 1215 (135 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 2666
- of these under a Ṛk: 2402; in sūkta introductions: 71; in the front matter: 193
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 2666
- not placed (their piece has no unit): 0 in 9 pieces: (1, 114, 4, 'bhashya'), (1, 114, 4, 'pada'), (1, 114, 9, 'bhashya'), (1, 115, 5, 'bhashya'), (1, 115, 5, 'pada'), (1, 117, 1, 'pada'), (1, 117, 16, 'pada'), (1, 120, 12, 'bhashya'), (1, 121, 3, 'pada')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 6: 9.1.113.11.grammar, 9.1.114.04.pratipada, 9.1.117.02.bhavartha, 9.1.119.04.pratipada, 9.1.121.09.pada, 9.1.121.14.pratipada
- units that should have English and have none: 0

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 367
- equal to the source, letter for letter: 29
- units that differ: 9.1.113.01.samhita, 9.1.113.01.pada, 9.1.113.01.bhashya, 9.1.113.02.pada, 9.1.113.02.bhashya, 9.1.113.03.samhita, 9.1.113.03.pada, 9.1.113.03.bhashya, 9.1.113.04.samhita, 9.1.113.04.pada, 9.1.113.04.bhashya, 9.1.113.05.pada, 9.1.113.05.bhashya, 9.1.113.06.pada, 9.1.113.06.bhashya, 9.1.113.07.pada, 9.1.113.07.bhashya, 9.1.113.08.samhita, 9.1.113.08.pada, 9.1.113.08.bhashya

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 126 (ṛ. saṃ. 71, ni. 37, Pā. 8, Uṇ. 4, śa. brā. 2, vā. saṃ. 1, tai. saṃ. 1, ai. brā. 1, Uṇ. sū. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 872
- Saṃhitā blocks that give the verse of the running Ṛk again (label repeated after a page break): 1
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 70
- headings that name the running sūkta (not taken over): 1
- other headings kept as text: 9
- page headings (not taken over: pages come from the Kannada side): 604
- part labels: 1089
- sūktas entered at their heading or title line: 9
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 1576
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 135
