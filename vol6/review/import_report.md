# Vol 6: import report (rv import)

English file cut into 1419 pieces; units now 1417 (155 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 4137
- of these under a Ṛk: 3706; in sūkta introductions: 163; in the front matter: 268
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 4137
- not placed (their piece has no unit): 0 in 3 pieces: (1, 66, 10, 'pada'), (1, 68, 4, 'pada'), (1, 76, 5, 'loose')
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 9: 6.1.062.03.pratipada, 6.1.062.06.vishesha, 6.1.065.05.pratipada, 6.1.066.07.vishesha, 6.1.079.09.bhavartha, 6.1.080.01.bhavartha, 6.1.080.02.vishesha, 6.1.080.04.vishesha, 6.1.080.10.bhavartha
- units that should have English and have none: 0

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 429
- equal to the source, letter for letter: 35
- no block in the English file: 3
- units that differ: 6.1.062.01.samhita, 6.1.062.01.pada, 6.1.062.01.bhashya, 6.1.062.02.samhita, 6.1.062.02.pada, 6.1.062.02.bhashya, 6.1.062.03.samhita, 6.1.062.03.pada, 6.1.062.03.bhashya, 6.1.062.04.samhita, 6.1.062.04.pada, 6.1.062.04.bhashya, 6.1.062.05.samhita, 6.1.062.05.pada, 6.1.062.05.bhashya, 6.1.062.06.samhita, 6.1.062.06.pada, 6.1.062.06.bhashya, 6.1.062.07.samhita, 6.1.062.07.pada

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 12 (Vā. 7, ni. 2, Ṛ. Ve. 1, ath. 1, ma. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 643
- Saṃhitā blocks that give the verse of the running Ṛk again (label repeated after a page break): 5
- Saṃhitā or Pada labels that come again after the word meanings inside one Ṛk (kept in that Ṛk): 2
- headings that name a Ṛk (not taken over; the Ṛk is known from its verse): 64
- other headings kept as text: 8
- page headings (not taken over: pages come from the Kannada side): 622
- part labels: 1531
- sūktas entered at their heading or title line: 19
- text standing on a label line, kept: 289
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 871
- verses without a Saṃhitā label, found by their letters (a Pada label follows): 1
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 157
