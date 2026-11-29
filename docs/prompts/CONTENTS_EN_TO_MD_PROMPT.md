# Prompt: the English contents of every volume, written INTO the English md (one standard section)

*Nov 28 2026. For one session, volume by volume (one volume at a time; a fresh sub-agent per volume is fine). Read `CLAUDE.md`, `docs/LESSONS.md` and REQUIREMENTS A4 rule 2, B3, C9 first.*

## Why
The printed contents (ವಿಷಯಾನುಕ್ರಮಣಿಕೆ) is in the supplied Kannada text of nearly every volume, but the **English** contents is missing in most, and where it exists (13 volumes) it sits in `volN/contents_en.json`, which only `publish/volbook.py` reads; the older builders (`build_vol1/2/45.py`, `build.py`) ignore it. Decision of the user (Nov 28 2026): **the English contents goes into each volume's English md** (`volN/Rigveda_Samhita_VolN_English_Translation.md`), in one standard form, so that **every builder** gets it through the shared print step (`printfix.contents_sections` turns the section into the uniform linked table of REQUIREMENTS A4 rule 2: every entry a link to the page where it begins, page numbers of THIS book). When the md has it, `contents_en.json` is no longer needed. The user authorises this edit of the md files (they are otherwise append-only: log each edit in `volN/review/repair_log.md`).

## State per volume (counted Nov 28 2026; re-check before you start)
- Kannada contents **complete** in the source, English missing: **2, 3, 5, 6, 7, 12, 13, 14, 16, 19, 26** (source = `volN/html/*.md`, region set in `volN/pubcfg.json` `contents`).
- Kannada contents complete, English only in `contents_en.json`: **4, 8, 9, 10, 11, 15, 17, 18, 20, 28, 29, 30** (4, 8–11, 17, 20, 28–30 have the user's scan transcription `volN/contents_src/contents_kn.md`; 15, 18 use the supplied md): move into the md, do not retranslate.
- Kannada contents **incomplete in the supplied md** (truncated or starting late): **21** (to p. 779 of 841), **22** (to p. 539 of 600), **23**, **24** (starts p. 128), **25** (to p. 556 of 878), **27** (starts p. 127): wait for the user's scans and the transcription route `docs/prompts/CONTENTS_TRANSCRIBE_PROMPT.md`; then treat like the first group. Do not translate from the truncated text.
- **Vol 1** has no contents setting; its supplied text has the contents, its md has three ad-hoc contents sections (lines ~194, 280, 346); **Vols 2, 9, 10** have one ad-hoc section each. Reshape these into the standard section (keep the content).

## The standard section (put it in the front part of the md, after the preface, before the first sūkta; one heading)
```
## Table of Contents

### The First Adhyāya of the First Aṣṭaka        (a chapter / Maṇḍala / adhyāya heading of the contents: ### or ####)

**45 — The forty-fifth sūkta, beginning ⟦ಯ ಆನಯತ್⟧** — p. 269
The application (viniyoga) of the sūkta, etc. — p. 269
The explanation in the Aitareya Brāhmaṇa concerning the ṛk ⟦…⟧ — p. 446
```
- One entry per printed contents line, **same order**, **pages exactly as printed** (the original's page numbers, Latin digits; a printed misprint stays as printed and is listed in `volN/review/notes.tsv` / a `**NOTE**{…}` at the entry for the editor; never "corrected" from the sequence).
- A sūkta line: `**N — The Nth sūkta, beginning ⟦incipit⟧** — p. P` (N in Arabic figures, ordinal in words; the incipit = the Kannada words before ಎಂಬ, copied from the source line inside ⟦ ⟧). Any other Sanskrit word in an entry is also copied from the Kannada line inside ⟦ ⟧; **never type Devanagari or IAST** (CLAUDE.md rule 1).
- Headings of the contents (Maṇḍala, adhyāya, "End of the … Adhyāya") are `###` lines; entries are one paragraph each ending ` — p. N` (or ` — p. N–M`). Nothing else in the section; no remarks of ours (no "as supplied", no `[?]`); a doubt is a `**NOTE**{question}`.
- Text style: as `vol4/contents_en.json`, `vol28/contents_en.json`, `vol30/contents_en.json` (e.g. "The application (viniyoga) of the sūkta.", "Discussion of …").

## How
1. **Tools exist; use them.** `python3 tools/rv/api_frontmatter.py N --contents volN/contents.json` (needs `RIK_API_KEY`; contents only: skip `--board/--abbr`; about $0.1–0.2 a volume, **tell the user the estimate and wait for his go before any spending**), or sub-agents (Sonnet) that write `volN/contents_src/contents_en.tsv` for `publish/tools/frontmatter/make_contents_en.py N` (see `docs/prompts/CONTENTS_TRANSCRIBE_PROMPT.md`). For volumes whose contents is only in the supplied md (not a scan transcription), first write `volN/contents.json` with `publish/tools/frontmatter/contents_parse.py volN/html/…md --out volN/contents.json [--fixes …]` and read its `--check` output (items without a page, pages going down): a doubtful page is listed for the user, not guessed.
2. **A small script of your own is allowed only in `tools/rv/` or `publish/tools/frontmatter/`** (shared; no per-volume tools): `contents_to_md.py N` that turns `contents_en.json` + the Kannada blocks (page numbers from `contents_parse`) into the section above and inserts it into the English md (replacing an old ad-hoc contents section), logging the edit. Run it with a dry-run mode first and show the first 20 lines of one volume.
3. **Prove the format on three builder families before the rest:** Vol 2 (`build_vol2.py`), Vol 7 (`build_vol45.py`), Vol 12 (`volbook.py`), each built to HTML only (`python3 publish/volbook.py 12 eng --html-only`; for the old builders run the builder with `HTML.write_pdf` replaced by a function that saves the string; **never rewrite a tracked `volN/review/*.pdf`, never run `build_all.py`, commit no PDF**). In the HTML the section must have become `<table class="contents">` with one row per entry, each page cell a link (`<a class="pgref" href="#pN">`), ⟦ ⟧ words converted (no ⟦ left in the output), no remark. If one family does not do this, **fix the shared step** (`publish/printfix.py`, `contents_sections` / the md→html conversion), not the volume.
4. **Report per volume**: entries, sūktas, pages range (first/last page against the book's), misprints/doubts listed, the repair_log row, what was verified (the parser's `--check`; the HTML test) and what was not.

## Rules
Output md files are append-only except this authorised insert; Sanskrit copied, never typed; numbers as printed; honest reports (CLAUDE.md rule 4); branch and commit/push as the session's branch says, one commit per volume; no pull requests or merges; do not touch `publish/frontmatter/` (front-page pages and embedder are another work), `rv/references.tsv`, or a volume's text outside the contents section. Update `PUBLICATION_TODO.md` (date, counts).
