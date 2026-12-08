# Message for the session that builds the PDFs: new requirements and scripts (Dec 7 2026)

Take these in before your next build. Nothing here changes a volume's text.

## 1. Get the code
The work is on branch `claude/clever-lamport-qr34vh` (commits up to `31d9f63a`; `main` has only the first part, up to `04311254`). Run `git fetch origin claude/clever-lamport-qr34vh` and merge it into your branch (`git merge --no-edit FETCH_HEAD`); no force-push, no rebase. Then read: `docs/prompts/REBUILD_PDFS_UNIFORM_RIK_PROMPT.md` (the whole rebuild procedure, including the grammar switch), `docs/design/RIK_DESIGN.md`, `docs/design/SECTION_MARKS.md`, `docs/REQUIREMENTS.md` A4 rules 31–36.

## 2. What is new since your last build
1. **Uniform Ṛk and sūkta look** (`publish/rikprint.py`, called from `printfix.fix()`): header "Ṛk M.S.R", titled sections (Saṃhitā Pāṭha, Pada Pāṭha, Sāyaṇa Bhāṣya with "Gist of the Bhāṣya" and "Kannada Commentary", Word Meaning, Purport, Special Topics, Grammar), sūkta opening block from the Kannada text. The `[printfix]` line has three counts that must be 0: working labels left, Ṛk headers not of the form Ṛk M.S.R, ṃ before a stop.
2. **IAST rule 36**: ṃ before a stop becomes the nasal of its class (indra, saṅgha, pañca).
3. **Grammar is a fourth layer**: `"layers": ["sanskrit", "iast", "gist", "grammar"]` in `volN/pubcfg.json` (or `--layers …`); leave `grammar` out to print without it. Vols 18–30 have no grammar section (the user checked the printed pages), so nothing to remove there. **Do not switch grammar off in any volume without the user's word.** Tested end to end only on Vol 2; on Vols 12 and 16 sections were left behind in a test on already-processed HTML: re-test on a raw build and widen `printfix._drop_grammar` if needed.
4. **Section marks**: the Vol 17 heading form is the standard (`docs/design/SECTION_MARKS.md`). `python3 tools/rv/sections_check.py N [--list]` is a free check of a volume's English file; run it on the volume before you build it and report what it finds in your build note. The user is re-editing md files to mark the sections better; do not edit the md files yourself, and read them fresh before every build (a file may have changed since your last one).
5. **Decisions of the user:** Om at each sūkta: yes, **not yet built** (wait for the user's design note; ask where it is); names "Purport" and "Kannada Commentary" are final; the 36 own-comment paragraphs under "Gist of the Bhāṣya" (Vol 23 p. 230) stay as they are for now.

## 3. How to work
- Shared tools only; fix in `publish/rikprint.py`, `printfix.py`, `style_footer.css`; never per volume.
- Build one volume at a time; after each build run `publish/pdf_check.py` (no FAIL) and look at images of the first 20 pages, a sūkta opening, a Ṛk with all sections, a grammar page, a page turn.
- Gap list of grammar per Ṛk (Vols 1–17, from the dataset): `docs/scratch/GRAMMAR_GAPS.tsv`; do not change it by hand.
- Commit and push after every volume; update `publish/BUILD_STATUS.md` and `PUBLICATION_TODO.md`; honest report per volume (what was looked at, counts, anomalies). No merge into `main` unless the user asks.
