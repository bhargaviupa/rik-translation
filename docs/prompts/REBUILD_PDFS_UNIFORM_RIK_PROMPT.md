# Prompt: rebuild the print PDFs with the uniform Ṛk / sūkta design

Give this to a fresh session. The design is approved and built in the shared print step; **no volume PDF has been rebuilt with it yet.** The session rebuilds, checks and records. It does not change the design.

## Read first
`CLAUDE.md`; `docs/design/RIK_DESIGN.md` (the approved design, sections 1–5); `docs/REQUIREMENTS.md` A4 rules 31–36; `docs/HANDBOOK.md` §8 and §14; `docs/prompts/VOLN_PDF_PREP_PROMPT.md` and the volume's own `docs/prompts/pdf/VOLN.md`; `publish/BUILD_STATUS.md`.

## What is built (commits ccfc9385, b3d5e917, 5751f7b0)
- `publish/rikprint.py`, called from `printfix.fix()` through `rik_design()`: header "Ṛk M.S.R", titled sections (Saṃhitā Pāṭha, Pada Pāṭha, Sāyaṇa Bhāṣya with "Gist of the Bhāṣya" and "Kannada Commentary", Word Meaning, Purport, Special Topics, Grammar), Sanskrit blocks, the sūkta opening block built from the Kannada text and placed directly before Ṛk 1.
- IAST rule 36 (ṃ before a stop becomes the nasal of its class): `add_iast.nasal_class`, print step `iast_nasals`.
- `publish/pdf_check.py` fails on old headers, working labels alone on a line, and ṃ before a stop.
- Tested only on Vols 2, 7, 12, 16, 19, 21, 30 (HTML slices). **Not tested:** 1, 3–6, 8–11, 13–15, 17, 18, 20, 22–29.

## Decisions of the user (Dec 7 2026)
- An **Om at each sūkta**: yes, but **not yet built**. Add it in `rikprint.py` only after the user's design note for it is read (ask the user where it is written); until then build without it.
- Final names: "Purport", "Kannada Commentary".
- The 36 paragraphs with our own comments under "Gist of the Bhāṣya" (Vol 23 p. 230): **keep as they are for now.** Do not remove them.
- Do not rebuild before the user says so in this session; this prompt is the instruction once they do.

## Rules for the session
1. Fix problems in the shared tools (`publish/rikprint.py`, `printfix.py`, `style_footer.css`), never per volume (CLAUDE.md rule 7). No volume text is edited.
2. Run `pip install indic-transliteration rapidfuzz openpyxl` and install fonts/WeasyPrint as in HANDBOOK §8.
3. **Start with the untested volumes' HTML only** (volbook HTML-only build, or the old builders with `write_pdf` a no-op) and read the `[printfix]` line: the three counts "working labels left", "Ṛk headers not of the form Ṛk M.S.R" and "ṃ before a stop" must be 0; the number of Ṛk headers must equal the volume's own Ṛk count. Widen `rikprint.py` where a volume's markup is not recognised; repeat on the 7 tested volumes to prove nothing regressed.
4. Then build volume by volume (one at a time, one writer), English book only: `python3 publish/build_all.py N` (several: `N M …`; `--kan` is the Kannada book, a different session). `build_all.py` writes `publish/BUILD_STATUS.md`.
5. For every volume: `python3 publish/pdf_check.py <pdf>` must show no FAIL; **look at images** of the first 20 pages, a sūkta opening, a Ṛk with all its sections, a grammar page and a page turn, against `docs/design/rik/design_all.png` and `docs/design/RIK_DESIGN.md`. State in the report which pages were looked at.
6. After every build: `git checkout -- publish/build_numbers.json` if it changed unintentionally, and never delete tracked files under `publish/work/` (restore with `git checkout -- publish/work`).
7. Commit and push each volume's result (code fixes and `BUILD_STATUS.md`; PDFs only where the repo already tracks them for that volume); never force-push; no pull request unless asked; merge into `main` only when the user asks.
8. Honest report per volume: pages, `[printfix]` counts, pdf_check result, what was looked at, anomalies (Ṛk numbering jumps such as Vol 2 sūkta 4, Vol 7 sūkta 84, Vol 19 5.54, Vol 30 10.110 are known source numbering), blocks not built because particulars were missing. Tick the volume in `PUBLICATION_TODO.md` with the date and update its counts and "Last updated".

## Open points to report, not to decide
Page-turn ellipses (the user has to show cases); word alignment of Saṃhitā/Pada; whether Vols 15 and 18–30 lack grammar sections (the user checks printed pages); leftover labels in Vol 2 ("Anuvāda (Kannada rendering of the above)") and Vol 30 ("Bhāvārtha (of the preceding Ṛk)").

## Grammar switch (added Dec 7 2026)
`layers` in `volN/pubcfg.json` (or `--layers sanskrit,iast,gist,grammar`) now has a fourth layer, `grammar`; leave it out of the list to print the volume without the Grammar section. Default: all four. Built in `printfix._drop_grammar`; tested end to end only on Vol 2 (190 sections removed, nothing else lost). **On Vols 12 and 16 it was tested only on already-processed HTML and left sections behind: re-test on a raw build and widen `_drop_grammar` if sections remain** (the `[printfix]` line shows `layers grammar: N removed`). Do not switch grammar off in any volume without the user's word. Gaps per Ṛk, from the dataset (Vols 1–17 only; Vols 18–30 are not in it): `docs/scratch/GRAMMAR_GAPS.tsv`. Vols 18–30 have essentially no grammar section in the English or Kannada text (word search); **confirmed by the user (Dec 7 2026, checked printed pages): Vols 18–30 have no grammar section**, so the switch has nothing to remove there.
