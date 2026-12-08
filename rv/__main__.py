"""rv — one tool for every volume (docs/DESIGN.md §9).   python3 -m rv VERB VOL [options]

  structure VOL --mandalas 3,4    cut the volume into units from its Kannada text and the reference verses; structure report
  import VOL                      lay the volume's existing English into the units; alignment report
  refs VOL                        abbreviations of the volume against the one list (rv/references.tsv); prints docs/REFERENCES.md
  print VOL [--pdf] [--kannada]   working copy (.md) and review copy printed from the units, in the final format; --kannada: the Kannada book
  renumber VOL [--write]          carry the editor's decisions over after the NOTE marks were renumbered (decisions.tsv, import_fixes.json)
  dataset VOL [VOL …]             the searchable dataset of these volumes (SQLite + one HTML page per volume) in dataset/out/; docs/DATASET.md
  dataset-check VOL [VOL …]       each volume in the database against the reference text: Ṛks, parts, English, words, contents, search
Built so far: Phase A of DESIGN §12 (these three verbs).  Nothing here changes a volume's existing files."""
import sys
def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    verb, vol = a[0], int(a[1]); opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if verb == 'renumber':
        from . import renumber; renumber.run(vol, '--write' in a); return
    if verb == 'dataset':
        from . import dataset; dataset.build([int(x) for x in a[1:] if x.isdigit()]); return
    if verb == 'dataset-check':
        from . import dataset; dataset.check([int(x) for x in a[1:] if x.isdigit()]); return
    if verb == 'structure':
        from . import structure; structure.build(vol, [int(x) for x in opt('--mandalas').split(',')])
    elif verb == 'import':
        from . import importer; importer.run(vol)
    elif verb == 'refs':
        from . import refs; refs.run(vol)
    elif verb == 'print':
        from . import printer; printer.run(vol, pdf='--pdf' in a, kan='--kannada' in a)
    else: sys.exit(__doc__)
main()
