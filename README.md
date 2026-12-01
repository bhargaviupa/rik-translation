# rik-translation
Rigveda Translation

## Website (private review copy)
`python3 tools/site/build_site.py` builds the site into `site/review/` (not committed): home with browse by maṇḍala/sūkta, one reading page per volume (one sūkta shown at a time, `#sNN` routing), reading options, full-text search (`vN/text.json`). It writes only into the output folder and never into the volumes. `--shell` builds a frame without any translation text. Published as a private artifact only; rights are still open (`PUBLICATION_TODO.md`).
