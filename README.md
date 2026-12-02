# rik-translation
Rigveda Translation

## Website (private review copy)
`python3 tools/site/build_site.py` builds the site into `site/review/` (not committed): home with browse by maṇḍala/sūkta, one reading page per volume (one sūkta shown at a time, `#sNN` routing), reading options, full-text search (`vN/text.json`). It writes only into the output folder and never into the volumes. `--shell` builds a frame without any translation text. Published as a private artifact only; rights are still open (`PUBLICATION_TODO.md`).

Preferred build (from the dataset, exact Ṛk addresses): `python3 -m rv dataset 17 19 20 21 11 18 22 23 24 25 26 27 28 29 30 12 13 14 15 16 2 3 4 5 6 7 8 9 10 1`, then `python3 tools/site/build_site_db.py` (English only, no Kannada). `tools/site/build_site.py` is the older builder that reads the .md files.
