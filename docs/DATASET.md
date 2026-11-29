# The searchable dataset (pilot, Nov 29 2026: Vols 17 and 1)

*Purpose (user, Nov 29 2026): one store from which the books, an online course, videos on special topics, a research repository and a donation to
Wikisource can all be made. Pilot on Vol 17. Design: `docs/DESIGN.md` §2 ("the book is data"); this is its reading side.*

## Make it
`python3 -m rv dataset 17 [more volumes]` (needs the volume's `volN/data/units.jsonl`, made by `python3 -m rv structure N` and `import N`; today:
Vols 11, 17, 19, 20, 21). Writes `dataset/out/rigveda.sqlite` and `dataset/out/index.html`. Both are **generated and not committed**; nothing in a
volume is changed, and nothing is typed: the text comes from the units, the Sanskrit from the reference verse or the edition's block through the
project's own transliteration (`publish/tools/translit`).

## Two kinds of volume
- **A volume cut into units** (`volN/data/units.jsonl`; Vol 17): one row per part of a Ṛk, as below.
- **A volume without units** (Vol 1: the Introduction and Sāyaṇa's Bhāṣya-bhūmikā are chapters of prose) is read from its cleaned English file
  `publish/work/volN_clean.md` by its headings: one row per paragraph (`prose`), quotation (`quote`: the Sanskrit in `sa`, its transliteration and
  English in `en`) or table, grouped by the smallest heading above it (`grp`, `gtitle`); the page comes from the page marks; the contents rows are
  the headings themselves (parts, chapters, first-level sections). Its Kannada stands by page in the table `pages`. Where a heading names the
  sūkta ("(Ṛgveda 1.1)") and the Ṛk ("The Fourth Mantra") the rows carry the address; in Vol 1 only some Ṛks have a heading of their own
  (1.1: Ṛks 1, 2, 4, 7; 1.2: all nine), so the text of the others stands under the Ṛk before them.

## What is in it
| Table | One row is | Columns |
|---|---|---|
| `units` | one part of a Ṛk (verse, Pada, Sāyaṇa's bhāṣya, summary, word meanings, gist, the edition's English, a special-topic note, grammar), a sūkta introduction, the preface | `id` (17.3.062.10.bhavartha), `vol`, `mandala`, `sukta`, `rk`, `kind`, `seq` (order in the book), `page` (Kannada edition), `title` (the word a special-topic note opens with), `en`, `sa` (Devanagari), `sa_iast`, `kn`, `state`, `open_notes` (editor's questions still open on the unit), `grp` / `gtitle` (what is read together: a Ṛk, or a section of prose), `label` |
| `words` | one word of a Ṛk with its meaning | address, `word` (Devanagari), `iast`, `meaning` |
| `contents` | one line of the original's contents (from the English file's "Table of Contents"), or a heading of a prose volume | `sukta`, `kind` (heading / sukta / item), `title`, `page`, `unit` |
| `pages` | the Kannada text of one page (prose volumes) | `vol`, `page`, `kn` |
| `topics` | one tag on a special-topic note or an introduction | `unit_id`, `tag`, `category`, `hits` |
| `search` | full-text index (FTS5, trigram) | `en`, `sa`, `kn`, `key` |

- **Address:** every row carries Maṇḍala.Sūkta.Ṛk, the standard numbering, so other data can be joined to it.
- **Layers stay apart** (`sa` Sanskrit, `kn` the edition's Kannada, `en` our English): their sources and licences differ. Before anything is
  published, the rights of each layer must be settled (`publish/release.json`); a release would leave out units with `open_notes` > 0 or mark them.
- **Search in any script:** `key` holds the text in Latin letters without diacritics; a query typed in Devanagari, Kannada or Latin is brought to
  the same form (`dataset.query('ಗಾಯತ್ರೀ')` = `query('gayatri')` = `query('गायत्री')`). Parts of words match (a word inside a sandhi).
- **Topics** are set by the word list `rv/topics.tsv` (tag, category, pattern on the diacritic-free English): mechanical, they show where a
  subject is mentioned, not what a note is about. A proper tagging (by a reader, per note) is a later step; the list is the place to extend.
- The mark of an open question (`⟨NOTE:n⟩`) never enters the dataset's text.

## The page
`dataset/out/index.html` is one file without a server or network: Search (all / verse / translation / commentary / special topics), Topics,
the original's Contents (a line opens the text at that page), Words. A result opens the whole Ṛk with all its parts in the order of the book.

## Not done in the pilot
Sūkta particulars as fields (seer, deity, metre); tags by a reader; the other volumes (their units first); links between quoted Ṛks and their own
place (the cross-reference list); a public release (rights; a separate public repository; TEI export; a citable version).
