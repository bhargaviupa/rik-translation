# Prompt: put the common opening above the first sūkta of every volume

*Dec 3 2026 (user: "one more common design at the beginning of the first sūkta of the volume, generally after the abbreviation list: an Om design, then Śrī, Śrī Mahāgaṇādhipataye namaḥ, the invocation, Sāyaṇa-bhāṣya-sahitā Ṛgveda-saṃhitā; designed uniformly and pasted before the sūkta details (atha …) begin; about a third of the page"). For the session that owns the front-page embedder (`publish/frontmatter/embed.py`, called from `printfix.fix()`).*

## What exists
`publish/frontmatter/pages/13_text_opening.html` (made by `python3 publish/frontmatter/make_opening.py`, read `publish/frontmatter/README.md` "The opening of the text"), styles `.fm-opening …` in `publish/frontmatter/fm.css`, row `text_opening` in `order.json` (kind `opening`, **`"enabled": false`**). It is a `<section class="fm-opening">`: not a page, no page break, 3.1 in high (a third of the 9.5 in page).

## What to do
1. In `embed.py`: a row of kind `opening` is **not a front page**. Insert its fragment (comment lines left out) **directly above the first element of the text** (the element that opens printed p. 1 / arabic 1: the same place where the `fm-first` / `fm-bodystart` mechanism works today), on the same page as the text's first heading. It must not add or remove a page break, must not disturb the named page `fmbody` / the arabic-1 counter, and must not change the footer name logic (`orig`).
2. **Remove what the builders already put there:** `volbook.py` writes `<div class="om">ॐ</div>` after the p. 1 mark (about line 475); the old builders have their own Om line. When the opening is placed, that old Om must go (once), or the Om shows twice. Do it in the embedder (or the shared step), not in a builder per volume. Where the text itself begins with the Kannada invocation lines (some volumes' md carry "Om. Śrī. Obeisance…" and the verses as paragraphs of the English file's first page, e.g. Vol 17 line 12604 region, Vol 2 "Page 1"), report where, do not delete English text: say what you propose.
3. Set `"enabled": true` for `text_opening` only when it works; "embed" stays as the user left it.
4. **Test without volume PDFs** (as in `FRONT_PAGES_01_06_EMBED_PROMPT.md`): HTML-only builds of one old-builder volume (Vol 7), one `volbook.py` volume (Vol 21) and one Kannada-only or English-less case if there is one; render the first text page with WeasyPrint (fonts: `apt-get install -y fonts-noto-core fonts-lohit-deva fonts-lohit-knda`) and look at it as an image: the opening, then the sūkta's heading and its first lines on the same page; arabic 1 in the footer; no empty page before; nothing twice. Report what you saw with page numbers.

## Do not
Change the design in `fm.css` / `make_opening.py` (say if it does not fit a case); edit a volume's text; run `build_all.py`; commit a volume PDF; push to `main` (push to your branch; the user merges).
