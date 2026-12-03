# Vol 8: import report (rv import)

English file cut into 1630 pieces; units now 1605 (179 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 5704
- of these under a Ṛk: 5147; in sūkta introductions: 231; in the front matter: 326
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 5704
- not placed (their piece has no unit): 0 in 24 pieces: (1, 101, 9, 'pada'), (1, 102, 7, 'bhashya'), (1, 103, 2, 'bhashya'), (1, 104, 3, 'bhashya'), (1, 104, 3, 'pada'), (1, 104, 9, 'pada'), (1, 105, 1, 'bhashya'), (1, 105, 1, 'pada'), (1, 105, 11, 'bhashya'), (1, 105, 11, 'pada'), (1, 105, 16, 'pada'), (1, 105, 2, 'pada')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 61: 8.1.095.01.pada, 8.1.095.11.pratipada, 8.1.097.02.pratipada, 8.1.100.04.bhavartha, 8.1.100.05.pada, 8.1.100.08.pratipada, 8.1.100.10.pada, 8.1.100.11.pada, 8.1.100.12.bhavartha, 8.1.100.16.pratipada, 8.1.100.17.pratipada, 8.1.100.19.bhavartha, 8.1.101.03.bhavartha, 8.1.101.07.bhavartha, 8.1.101.08.pratipada, 8.1.101.08.bhavartha, 8.1.101.10.bhavartha, 8.1.102.06.bhavartha, 8.1.102.07.pada, 8.1.103.02.pada, 8.1.103.03.pada, 8.1.103.04.pratipada, 8.1.103.06.pada, 8.1.103.06.pratipada, 8.1.103.06.bhavartha, 8.1.104.04.bhavartha, 8.1.104.08.bhavartha, 8.1.104.09.bhavartha, 8.1.105.01.bhavartha, 8.1.105.03.pada, 8.1.105.03.pratipada, 8.1.105.04.pada, 8.1.105.05.pratipada, 8.1.105.10.bhavartha, 8.1.105.11.pratipada, 8.1.105.14.bhavartha, 8.1.105.15.pratipada, 8.1.105.15.bhavartha, 8.1.105.16.bhavartha, 8.1.105.18.grammar, 8.1.105.19.pratipada, 8.1.106.03.grammar, 8.1.106.04.bhavartha, 8.1.106.05.pada, 8.1.106.05.pratipada, 8.1.107.02.pada, 8.1.107.03.pada, 8.1.108.04.pada, 8.1.108.10.vishesha, 8.1.108.13.pratipada, 8.1.109.01.pada, 8.1.109.02.bhavartha, 8.1.109.07.bhavartha, 8.1.110.01.pratipada, 8.1.110.01.bhavartha, 8.1.110.06.pada, 8.1.111.05.pada, 8.1.112.09.bhavartha, 8.1.112.16.vishesha, 8.1.112.16.grammar, 8.1.112.17.grammar
- units that should have English and have none: 1: 8.1.108.10.grammar

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 491
- equal to the source, letter for letter: 22
- units that differ: 8.1.095.01.samhita, 8.1.095.01.bhashya, 8.1.095.01.pada, 8.1.095.02.samhita, 8.1.095.02.pada, 8.1.095.02.bhashya, 8.1.095.03.samhita, 8.1.095.03.pada, 8.1.095.03.bhashya, 8.1.095.04.samhita, 8.1.095.04.pada, 8.1.095.04.bhashya, 8.1.095.05.samhita, 8.1.095.05.pada, 8.1.095.05.bhashya, 8.1.095.06.pada, 8.1.095.06.bhashya, 8.1.095.07.samhita, 8.1.095.07.pada, 8.1.095.07.bhashya

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 16 (Uṇ. 14, pā. sū. 1, ā. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 1914
- Saṃhitā blocks that give the verse of the running Ṛk again (label repeated after a page break): 4
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 137
- headings that name the running sūkta (not taken over): 7
- other headings kept as text: 10
- page headings (not taken over: pages come from the Kannada side): 831
- part labels: 1520
- sūktas entered at their heading or title line: 18
- text standing on a label line, kept: 5
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 2060
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 179
