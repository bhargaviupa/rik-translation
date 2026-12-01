# rik-translation
Rigveda Translation

## Website (private review copy: `--review --out site/review`, published as a private artifact)
`python3 tools/site/build_site.py` builds the site **shell only** (no translation text; safe to host). `--with-content` builds a static site of all English volumes into `site/dist/` (not committed; open `site/dist/index.html` through any web server, e.g. `python3 -m http.server -d site/dist`). One page per `##` section of each volume, volume contents pages, title search. Not published anywhere: rights are still open (`PUBLICATION_TODO.md`).
