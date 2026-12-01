# Vol 2: import report (rv import)

English file cut into 1595 pieces; units now 1599 (176 summary units added beside their bhāṣya).

## Proof 1: every English paragraph placed once
- paragraphs of English text in the file: 4082
- of these under a Ṛk: 3499; in sūkta introductions: 477; in the front matter: 106
- **not placed at Ṛk level (they stay at prose level, units of kind `unplaced`): 0 paragraphs in 0 stretches**
- placed in a unit: 4082
- not placed (their piece has no unit): 0
- placed more than once: 0
- parts that the English has and the Kannada file has no label for (units without Kannada; a fault of the supplied text or of its labels): 9: 2.1.006.02.pratipada, 2.1.007.03.vishesha, 2.1.008.01.vishesha, 2.1.008.07.vishesha, 2.1.008.08.pratipada, 2.1.008.08.bhavartha, 2.1.012.01.bhavartha, 2.1.017.06.bhavartha, 2.1.019.09.bhavartha
- units that should have English and have none: 7: 2.1.003.09.vishesha, 2.1.005.04.grammar, 2.1.005.06.vishesha, 2.1.005.08.grammar, 2.1.006.01.grammar, 2.1.006.02.grammar, 2.1.006.05.grammar

## Proof 2: the Sanskrit of the English file equals the source (verse, Pada, bhāṣya)
- different from the source: 444
- equal to the source, letter for letter: 84
- units that differ: 2.1.003.01.samhita, 2.1.003.01.pada, 2.1.003.01.bhashya, 2.1.003.02.samhita, 2.1.003.02.pada, 2.1.003.02.bhashya, 2.1.003.03.pada, 2.1.003.03.bhashya, 2.1.003.04.pada, 2.1.003.04.bhashya, 2.1.003.05.pada, 2.1.003.05.bhashya, 2.1.003.06.samhita, 2.1.003.06.pada, 2.1.003.06.bhashya, 2.1.003.07.samhita, 2.1.003.07.pada, 2.1.003.07.bhashya, 2.1.003.08.samhita, 2.1.003.08.pada

## Repairs applied from data/import_fixes.json
- none

## Questions for the editor
- NOTE marks in the English file: 0; rows in review/notes.tsv: 0; attached to units: 0
- decided (data/decisions.tsv): 0; still open: 0
- abbreviations replaced by the form of the one list: 114 (Pā. 44, pā. sū. 20, Phi. sū. 13, vā. 12, Pā. sū. 8, ṛ. saṃ. 4, Uṇ. 4, ni. 2, ma. 2, ā. 2, Pā. su. 1, Uṇ. sū. 1, Vā. 1)
- paragraphs changed to carry out a decision (data/import_fixes.json, replace_en): 0; reference repairs by substring (replace_sub): 0

## Left behind on purpose
- Sanskrit blocks in the English file: 1067
- headings that name the running sūkta (not taken over): 46
- other headings kept as text: 3
- page headings (not taken over: pages come from the Kannada side): 823
- part labels: 1446
- sūktas entered at their heading or title line: 17
- text standing on a label line, kept: 46
- the English file goes by pages: cut by the verses and the file's own labels (parse_old): 1
- transliteration lines left behind (made again at print time): 1403
- Ṛk headings of the English file with a number the volume has not, placed by their position: 0
- Ṛks found by their verse: 176
