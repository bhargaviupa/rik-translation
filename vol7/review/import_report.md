# Vol 7: import report (rv import)

English file cut into 1481 pieces; units now 1457 (162 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 4742
- of these under a Ṛk: 4363; in sūkta introductions: 167; in the front matter: 212
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 4742
- not placed (their piece has no unit): 0 in 23 pieces: (1, 82, 2, 'bhashya'), (1, 82, 2, 'pada'), (1, 82, 3, 'pada'), (1, 82, 5, 'bhashya'), (1, 84, 3, 'pada'), (1, 84, 4, 'pada'), (1, 84, 5, 'bhashya'), (1, 84, 7, 'pada'), (1, 85, 11, 'bhashya'), (1, 85, 6, 'bhashya'), (1, 85, 6, 'pada'), (1, 86, 1, 'bhashya')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 60: 7.1.081.02.pratipada, 7.1.081.03.pratipada, 7.1.081.04.pada, 7.1.081.05.pada, 7.1.081.05.bhavartha, 7.1.081.08.pratipada, 7.1.081.08.bhavartha, 7.1.082.03.bhavartha, 7.1.082.04.bhavartha, 7.1.082.05.pada, 7.1.082.05.pratipada, 7.1.082.05.grammar, 7.1.082.06.pratipada, 7.1.083.02.bhavartha, 7.1.083.04.pratipada, 7.1.083.04.bhavartha, 7.1.083.04.grammar, 7.1.084.04.pratipada, 7.1.084.05.pada, 7.1.084.05.pratipada, 7.1.084.05.bhavartha, 7.1.084.05.vishesha, 7.1.084.08.pratipada, 7.1.084.08.bhavartha, 7.1.084.11.bhavartha, 7.1.084.17.pratipada, 7.1.085.02.pratipada, 7.1.085.11.pada, 7.1.085.11.pratipada, 7.1.086.03.bhavartha, 7.1.086.05.bhavartha, 7.1.086.08.pada, 7.1.086.08.pratipada, 7.1.086.08.bhavartha, 7.1.086.09.pada, 7.1.086.10.pada, 7.1.086.10.vishesha, 7.1.087.01.pratipada, 7.1.087.01.bhavartha, 7.1.087.05.pratipada, 7.1.087.05.bhavartha, 7.1.088.01.pada, 7.1.088.04.bhavartha, 7.1.088.06.pratipada, 7.1.089.03.pratipada, 7.1.089.03.bhavartha, 7.1.089.09.pratipada, 7.1.089.09.bhavartha, 7.1.090.02.bhavartha, 7.1.090.04.pada, 7.1.090.06.pratipada, 7.1.091.01.pada, 7.1.091.08.grammar, 7.1.091.21.pratipada, 7.1.092.02.bhavartha, 7.1.092.03.pada, 7.1.092.06.pada, 7.1.092.07.grammar, 7.1.093.11.vishesha, 7.1.094.04.pratipada
- units that should have English and have none: 1: 7.1.088.06.grammar

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 413
- equal to the source, letter for letter: 54
- units that differ: 7.1.081.01.pada, 7.1.081.01.bhashya, 7.1.081.02.samhita, 7.1.081.02.bhashya, 7.1.081.03.samhita, 7.1.081.03.pada, 7.1.081.03.bhashya, 7.1.081.04.samhita, 7.1.081.04.bhashya, 7.1.081.04.pada, 7.1.081.05.samhita, 7.1.081.05.bhashya, 7.1.081.05.pada, 7.1.081.06.samhita, 7.1.081.06.bhashya, 7.1.081.07.samhita, 7.1.081.07.pada, 7.1.081.07.bhashya, 7.1.081.08.samhita, 7.1.081.08.pada

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 120 (Ma. 102, Āś. 5, U. 4, Uṇ. 4, pā. sū. 1, Pā. 1, Ā. Gṛ. 1, Āś. Gṛ. 1, Vāj. Saṃ. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 829
- Saṃhitā blocks that give the verse of the running Ṛk again (label repeated after a page break): 3
- Saṃhitā or Pada labels that come again after the word meanings inside one Ṛk (kept in that Ṛk): 3
- blocks under a Saṃhitā label that are not a verse of the reference in order: 1
- headings that name the running sūkta (not taken over): 10
- other headings kept as text: 8
- page headings (not taken over: pages come from the Kannada side): 567
- part labels: 1331
- sūktas entered at their heading or title line: 14
- text standing on a label line, kept: 9
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 874
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 163
