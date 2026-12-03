# The searchable dataset (pilot Nov 29 2026: Vols 17 and 1; all volumes from Dec 1 2026: state in `docs/DATASET_STATUS.md`)

*Purpose (user, Nov 29 2026): one store from which the books, an online course, videos on special topics, a research repository and a donation to
Wikisource can all be made. Pilot on Vol 17. Design: `docs/DESIGN.md` §2 ("the book is data"); this is its reading side.*

## Make it
`python3 -m rv dataset 17 [more volumes]` (needs the volume's `volN/data/units.jsonl`, made by `python3 -m rv structure N --mandalas …` and
`import N`, always the two together; which volumes have them: `docs/DATASET_STATUS.md`). Writes `dataset/out/rigveda.sqlite`, one page per volume
`dataset/out/volN.html` and the list `dataset/out/index.html`. All are **generated and not committed**; nothing in a
volume is changed, and nothing is typed: the text comes from the units, the Sanskrit from the reference verse or the edition's block through the
project's own transliteration (`publish/tools/translit`).

## Three kinds of volume
- **A volume cut into units** (`volN/data/units.jsonl`; Vol 17): one row per part of a Ṛk, as below.
- **A volume without units** (Vol 1: the Introduction and Sāyaṇa's Bhāṣya-bhūmikā are chapters of prose) is read from its cleaned English file
  `publish/work/volN_clean.md` by its headings: one row per paragraph (`prose`), quotation (`quote`: the Sanskrit in `sa`, its transliteration and
  English in `en`) or table, grouped by the smallest heading above it (`grp`, `gtitle`); the page comes from the page marks; the contents rows are
  the headings themselves (parts, chapters, first-level sections). Its Kannada stands by page in the table `pages`. Where a heading names the
  sūkta ("(Ṛgveda 1.1)") and the Ṛk ("The Fourth Mantra") the rows carry the address; in Vol 1 only some Ṛks have a heading of their own
  (1.1: Ṛks 1, 2, 4, 7; 1.2: all nine), so the text of the others stands under the Ṛk before them.

- **An old volume (2–10): its English file goes by pages** ("### Page 44 — Sūkta 21, Rik 1"). Its Kannada file is cut into units like any other
  (the headings found from the verses). `rv import` lays the English into the units with the cutter `parse_old` (it is used by itself when the
  file's headings lay fewer than half of the word meanings and gists): the Ṛk of a stretch is known from its verse (the Devanagari block under a
  Saṃhitā label, matched to the reference verses in their order), the part from the file's own labels in bold, the sūkta from its heading or
  title line. Text is taken over as it stands; label lines, page headings and the transliteration of Sanskrit blocks are left behind; the
  translation of the bhāṣya is the unit `summary`. A chapter outside the sūktas (the Pariśiṣṭa of Vol 5) or a stretch whose Ṛk is not certain
  becomes a unit of kind `unplaced`, which the dataset shows as prose rows under its heading; `volN/review/import_report.md` counts them.
  (Where even that fails — fewer than half of the word meanings and gists in the units — `rv dataset` still reads the English file by its own
  headings beside the units, `prose_rows(sticky=True)`; no volume needs this today.)
- **A volume of chapters with a few sūktas (Vol 1):** read by the prose reader as described above; beside it the Ṛks of its sūktas stand as unit
  rows (verse from the reference, Pada, bhāṣya, the Kannada of every part) from `vol1/data/units.jsonl` (`rv structure 1 --mandalas 1`). The
  English stays in the prose rows under its headings, so nothing stands twice. `rv dataset` chooses this when more than half of a volume's pages
  stand in units without a Ṛk.
- **Other kinds of unit:** `mandala` (the introduction to a Maṇḍala that begins inside a volume; id `18.5.000.00.mandala`), and the Pariśiṣṭa
  after a sūkta (kind `appendix` in the units; in the database prose rows of the group "Pariśiṣṭa after Maṇḍala 5 · Sūkta 87"). Verses the
  edition prints after a sūkta under a further number (10.142 "9") carry no Ṛk address ("RV 10.142 · Pariśiṣṭa").

## Check it
`python3 -m rv dataset-check N …` (after `rv dataset`) compares each volume in the database with the reference text: the Ṛks expected for the
volume's range (`volN/pubcfg.json` `range_line`) against the Ṛks found, each missing or extra one listed; the Ṛks lacking a verse, Pada, bhāṣya,
word meanings or gist; units with English; words; contents rows; and a word of the volume searched in Latin, Devanagari and Kannada letters.
Its last line is the volume's row of `docs/DATASET_STATUS.md`.

## What is in it
| Table | One row is | Columns |
|---|---|---|
| `units` | one part of a Ṛk (verse, Pada, Sāyaṇa's bhāṣya, summary, word meanings, gist, the edition's English, a special-topic note, grammar), a sūkta introduction, the preface | `id` (17.3.062.10.bhavartha; a part the units give twice gets `~2`), `vol`, `mandala`, `sukta`, `rk`, `rk_to` (set where the edition prints two verses as one, a dvipadā pair: the row stands for Ṛks `rk`…`rk_to`), `kind`, `seq` (order in the book), `page` (Kannada edition), `title` (the word a special-topic note opens with), `en`, `sa` (Devanagari), `sa_iast`, `kn`, `state`, `open_notes` (editor's questions still open on the unit), `grp` / `gtitle` (what is read together: a Ṛk, or a section of prose), `label` |
| `words` | one word of a Ṛk with its meaning | address, `word` (Devanagari; empty in Vols 4, 5, 7–10 where the English file gives the headword in Latin letters only), `iast`, `meaning` |
| `contents` | one line of the original's contents (from the English file's "Table of Contents"), or a heading of a prose volume | `sukta`, `kind` (heading / sukta / item), `title`, `page`, `unit` |
| `pages` | the Kannada text of one page (prose volumes) | `vol`, `page`, `kn` |
| `topics` | one tag on a special-topic note or an introduction | `unit_id`, `tag`, `category`, `hits` |
| `search` | full-text index (FTS5, trigram) | `en`, `sa`, `kn`, `key` |

- **Address:** every row carries Maṇḍala.Sūkta.Ṛk, the standard numbering, so other data can be joined to it.
- **Layers stay apart** (`sa` Sanskrit, `kn` the edition's Kannada, `en` our English): their sources and licences differ. Before anything is
  published, the rights of each layer must be settled (`publish/release.json`); a release would leave out units with `open_notes` > 0 or mark them.
- **Search in any script:** `key` holds the text in Latin letters without diacritics; a query typed in Devanagari, Kannada or Latin is brought to
  the same form (`dataset.query('ಗಾಯತ್ರೀ')` = `query('gayatri')` = `query('गायत्री')`). Parts of words match (a word inside a sandhi). Anusvāra and the class nasal before a consonant are one letter for the search (the edition writes iṃdra, the reference verse indra).
- **Topics** are set by the word list `rv/topics.tsv` (tag, category, pattern on the diacritic-free English): mechanical, they show where a
  subject is mentioned, not what a note is about. A proper tagging (by a reader, per note) is a later step; the list is the place to extend.
- The mark of an open question (`⟨NOTE:n⟩`) never enters the dataset's text.

## The pages
`dataset/out/volN.html` is one file per volume without a server or network (3–4 MB each; one file for all volumes would be over 100 MB): Search
inside the volume (all / verse / translation / commentary / special topics), Topics, the original's Contents (a line opens the text at that page),
Words. A result opens the whole Ṛk with all its parts in the order of the book. `dataset/out/index.html` is the light list of the volumes with
their counts. A search across all volumes is done in the database (`dataset.query`, the table `search`).

## Volumes whose Kannada file has no sūkta and Ṛk headings (14, 19, 20, 21, 26)
`rv structure` finds the headings from the verses (`structure.add_headings`): every block under a Saṃhitā label is compared with the reference
verses in their order; the next verse opens its Ṛk, the rest of a verse after a page break opens nothing, a verse without a label is looked for
by its letters between its neighbours, two verses printed as one make one Ṛk unit (`rk_to`), and the sūkta begins at its title line. What was
done is counted in `volN/review/structure_report.md`.

## Not done in the pilot
Sūkta particulars as fields (seer, deity, metre); tags by a reader; a search page across all volumes; links between quoted Ṛks and their own
place (the cross-reference list); a public release (rights; a separate public repository; TEI export; a citable version).

## Grammar (the grammatical tail of a Ṛk), Dec 3 2026
The edition's "Vyākaraṇa-prakriyā" is printed in Vols 1–17 (the supplied Kannada of Vols 18–30 has no such section) as paragraphs that each open with a word
and a dash. The English files carry it in four different shapes, so the dataset does not follow them: `rv/grammar.py` makes **one row per word, like the word
meanings**, from the Kannada, which is the same everywhere.
| Table | One row is | Columns |
|---|---|---|
| `grammar` | one word of a Ṛk with what the edition says of it | `unit_id`, address, `n`, `head` (Kannada), `word` (Devanagari), `iast`, `kn` (the printed analysis), `en` (English of that word where the English file has it as a line of its own) |
| `grammar_refs` | one reference to a grammarian's text in an item | `unit_id`, address, `n`, `work` (the abbreviation of `rv/references.tsv`: Pā. Sū., U. Sū., Ni., Śa. Brā. …), `ref` (Latin digits, `6-1-163`) |
- A paragraph opens an item only if its headword is a word of the verse (checked against the Pada of the same Ṛk); an opening such as a sūtra's first words before a dash is a continuation of the item before.
- English: attached to the item with the same headword where the English unit is a list of items (Vols 5, 17, 30 and parts of 2, 12, 16); an English unit that does not split (a paragraph of prose) stays whole in `units.en` and is offered in the reader under "English of the section as the file has it". Nothing is rewritten.
- Query: `select vol, mandala, sukta, rk from grammar_refs where work='Pā. Sū.' and ref='6-1-163'` = every place that cites Pā. 6-1-163. On the page: tab **Grammar** (search a word, or a reference such as *pa su 6-1-163*), and the Ṛk reader lists the items, each reference a link to that search.
- `python3 -m rv dataset-check N` prints the grammar counts.
