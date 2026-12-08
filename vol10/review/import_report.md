# Vol 10: import report (rv import)

English file cut into 1250 pieces; units now 1230 (137 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 4027
- of these under a Ṛk: 3646; in sūkta introductions: 191; in the front matter: 190
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 4027
- not placed (their piece has no unit): 0 in 19 pieces: (1, 122, 15, 'pada'), (1, 122, 3, 'pada'), (1, 122, 5, 'pada'), (1, 123, 6, 'pada'), (1, 123, 9, 'pada'), (1, 124, 11, 'pada'), (1, 124, 5, 'bhashya'), (1, 128, 8, 'bhashya'), (1, 129, 1, 'bhashya'), (1, 132, 1, 'bhashya'), (1, 134, 6, 'pada'), (1, 135, 3, 'pada')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 27: 10.1.122.04.bhavartha, 10.1.123.02.pada, 10.1.123.08.pratipada, 10.1.123.08.bhavartha, 10.1.123.13.pada, 10.1.124.13.pada, 10.1.124.13.bhavartha, 10.1.125.02.vishesha, 10.1.125.04.vishesha, 10.1.126.02.grammar, 10.1.126.03.vishesha, 10.1.126.05.pratipada, 10.1.126.06.bhavartha, 10.1.127.05.bhavartha, 10.1.127.06.pada, 10.1.129.01.pada, 10.1.130.02.bhavartha, 10.1.132.01.pratipada, 10.1.132.03.pada, 10.1.134.01.pada, 10.1.134.04.pratipada, 10.1.134.04.bhavartha, 10.1.135.02.pada, 10.1.135.06.vishesha, 10.1.135.07.bhavartha, 10.1.136.04.pratipada, 10.1.136.06.bhavartha
- units that should have English and have none: 0

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 362
- equal to the source, letter for letter: 29
- no block in the English file: 1
- units that differ: 10.1.122.01.samhita, 10.1.122.01.pada, 10.1.122.01.bhashya, 10.1.122.02.samhita, 10.1.122.02.bhashya, 10.1.122.02.pada, 10.1.122.03.samhita, 10.1.122.03.bhashya, 10.1.122.04.samhita, 10.1.122.04.pada, 10.1.122.04.bhashya, 10.1.122.05.samhita, 10.1.122.05.bhashya, 10.1.122.06.samhita, 10.1.122.06.pada, 10.1.122.06.bhashya, 10.1.122.07.pada, 10.1.122.07.bhashya, 10.1.122.08.pada, 10.1.122.08.bhashya

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 31 (Uṇ. 15, Pā. 7, Āś. 6, Niru. 1, Ait. Br. 1, Ṛ. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 1115
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 137
- other headings kept as text: 9
- page headings (not taken over: pages come from the Kannada side): 714
- part labels: 1123
- remarks standing before a label on its line, left in the part before it: 43
- sūktas entered at their heading or title line: 15
- text standing on a label line, kept: 579
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 1976
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 137
