# PDF work for all volumes: what was done and what was learned (session of Nov 25–28 2026)

Written at the user's request. Facts below are from commands run in this session; counts are those of the reports at the time and may be out of date (the scripts win).

## 1. Aim and the working rule
Review PDFs of every volume from one shared, rule-driven print pipeline. **Every comment of the user on a PDF is meant for all pages and all volumes**: it is first written as a rule (`docs/REQUIREMENTS.md` A4 "Print rules"), then built into the shared step (`publish/printfix.py`, `publish/style_footer.css`), then applied uniformly. Review copies live in `volN/review/`, not in `publish/out/`.

## 2. What was built
| Piece | Where | What it does |
|---|---|---|
| Shared print step | `publish/printfix.py`, `publish/style_footer.css` | runs on the finished HTML of every builder (old `build*.py`, `volbook.py`): build-number stamp, page headings out, sentences joined over page turns, labels, contents tables, lists, part/chapter headings in two lines with the original's name in the footer, Sanskrit sizes, quotation bars without English, no Kannada script in the body, wide tables, front-page slots marked, embedder |
| Build number | `publish/build_numbers.json` | "build NN" in the footer instead of a timestamp, so a comment can quote "build NN, p. N" |
| Remark clean-up | `tools/rv/cleanup_remarks.py` | removes generic remarks ("as printed", session notes, own notes) by kind; every removal a row of `volN/review/removed_remarks.tsv` |
| Sentence joining | `tools/rv/join_pages.py` (`prep`, `apply`, `reapply`) | sentences cut by page breaks ("…" at the end/start); `reapply` keeps the user's mended sentences when the source changes |
| Headings | `tools/rv/headings.py` | title levels (Part – chapter – sub-chapter) where the Kannada text has them (Vol 1) |
| Facts | `publish/pdf_prep_report.py` | state of every volume: family, builder, counts, what exists (preface, contents, introduction), verdict |
| Build + check | `publish/build_all.py`, `publish/pdf_check.py`, `publish/BUILD_STATUS.md` | all volumes; remaining remarks, page headings, session words |
| Slot marking | `printfix.mark_slots` | marks the bodies `contents`, `abbreviations`, `original_preface` as `<section data-slot="…">` |
| Embedder | `publish/frontmatter/embed.py` (+ `fm.css`, `order.json`, `pages/`) | builds the common front pages from `order.json`; **switched on** (`"embed": true`, user, Nov 28 2026) |
| Prompts | `docs/prompts/VOLN_PDF_PREP_PROMPT.md` (generic), `publish/pdf_prompt.py` → `docs/prompts/pdf/VOL1.md … VOL30.md` | one prompt per volume: facts, page order, the questions to ask, then the shared procedure |

Vol 1 English and Kannada review books were built and iterated (English up to build 09) and merged to main twice; the Vol 1 gaps spreadsheet (`vol1/review/Vol1_gaps_to_complete.xlsx`) is with the user.

## 3. The page order (user, A2a)
1 title · 2 imprint · 3 king · 4 guru · 5 present day · 6 thank-you · 7 our preface (placeholder) · 8 preface of the original (heading "Preface", "Pīṭhike" in the footer) · 9 contents · 10 list of abbreviations · 11 Introduction ("Pūrva-pīṭhikā" in the footer; Vols 1 and 5 only) · text from arabic 1 · closing remarks (off). Blank pages count in the roman numbering and carry no number. The board of scholars: the volume's own board section is removed by the embedder; the original edition's board now stands on page 6 in front of the thank-you page (one fragment, same in every volume). Page 10 (abbreviations) is one generated page for all volumes; page 7 takes `volN/own_preface.json`.

## 4. State at the end of the session
- Main holds the embedder, the page designs, `"embed": true`, the prompts (merged at `dabe0a6b`); the last commit (`64b5c257`, board of scholars rule) is on the branch `claude/trusting-bardeen-hl5ta8`, **not yet on main**.
- Tested: the embedder on saved HTML of Vol 7 (old builder) and Vol 21 (`volbook.py`), cut at the second sūkta; pages 1–9 looked at as images. **No volume PDF was built with embed on, `build_all` has not run with it.**
- Seen on both test volumes: pages 1–7 in order, blank page unnumbered, footer name cleared after each frame, first text page arabic 1.
- Open: Vol 7's contents slot is still the old builder's broken generated list; the old builders print no list of abbreviations; Vols 9/10 `clean9` drops preface and contents; the Introduction of Vols 1 and 5 (long Part I) is not marked (question to the user); texts of pages 5–7 and 8-style placeholders come later; 35 real gaps in Vol 1 are with the user; volumes 2–30 are not yet prepared (the user reviews one volume at a time).

## 5. Learnings
**Process**
1. A user comment on one page is a rule for all pages: write the rule, build the shared code, rebuild, look at an image, answer with the build number. Do not fix it in the volume's builder.
2. Never read a PDF through copied text for Devanagari (it scrambles); look at pages as images (`pdftoppm`).
3. Facts about volumes come from a script, never from a table typed into a prompt: my first Vol 10 prompt used a stale checkout (said there was no Kannada file, 958 `[?]`); the user's "verify" caught it. The generic prompt now reads `pdf_prep_report.py`, and per-volume prompts are generated.
4. Check a claim in a prompt against the code before writing it (I wrongly wrote that sūkta headings print in two lines; `printfix.headings` covers part/book/chapter only).
5. One volume at a time, no readers or API without an estimate, no all-volume build until the user has reviewed the model volume (the user stopped an all-volume run).
6. When two sessions touch one area, write down who owns what (front pages 1–6 vs frames 7–12 and embedder) and give the other session a prompt that fixes the contract; conflicts then reduce to CSS merges.
7. The auto-mode classifier blocked a command that also pushed to main when the user had only asked for a setting change: keep "set the switch" and "merge to main" as separate steps and push to main only on the user's word.

**Technical**
1. Removing "notes" can remove structure: in Vol 1 a cleaner used session notes as markers for inserting whole chapters, and cleaning dropped 5 chapters. Read each family's cleaner for strings it searches for, and exempt them in the shared tool.
2. `p > strong:only-child` CSS centred ordinary paragraphs; labels need a class set by script (`label_paragraphs`).
3. Generic text must go in the shared tool as a pattern, checked on 30 whole-line removals per kind, never as a volume exception.
4. Old builders (`build_vol45.py` and others) print their own generated contents; `toc_tables` turned it into a broken table (Vol 7: 4 rows plus ~177 stray list items). Switch the generated list off as `build_vol1.py` does.
5. `clean9` (Vols 9, 10) discards everything before the first Sūkta, preface and contents included.
6. After a second pass the 61 mended sentences did not re-apply because their source text had changed; `join_pages reapply` matches by the Kannada context instead of the exact text.
7. Saved HTML from `publish/out/` is the builders' output before `printfix`; to test the shared step, capture the document at the moment it is given to WeasyPrint (scratch `dry_build.py`).
8. Embedder: the stylesheet of the frames must be linked into the document (`fm.css`), or footers, numbers and page types are wrong. An empty zero-height marker with `break-before: right` makes a page of its own: the first element of the text must carry the class (`fm-first`, or `first` for a part/chapter/sūkta heading) instead. A tall picture plus a long caption on a frame page spills the caption onto a page of its own (guru page: picture capped at 5.5 in).
9. Footer strings: `kp` (original page) and `orig` (original's name) must both be cleared by each frame, or the last page of the preface stays under the contents.
10. A missing field of `pubcfg.json` prints "[… to be supplied]"; volumes without a `pubcfg.json` (Vols 7, 12, 13, 14, 16, 22, 24–26, 28, 29 and the other old ones) show it on the title pages. Nothing is invented.

## 6. Where to look
`docs/REQUIREMENTS.md` A2a, A4 (rules 1–17), B4.6, D22 · `docs/prompts/VOLN_PDF_PREP_PROMPT.md` · `docs/prompts/pdf/` · `publish/frontmatter/README.md` · `docs/LESSONS.md` ("PDF builds of all volumes") · `PUBLICATION_TODO.md`.

## 7. Synchronised with the other sessions (Nov 28 2026, evening)
Merged into the branch: `laughing-noether` (Pīṭhike English+Kannada for the volumes, `own_preface.json`, `our_preface` row in `embed.py`) and `gracious-lamport` (English contents written into the md as the standard `## Table of Contents` section, `publish/contents_md.py`, `printfix.contents_sections` fixes). The generic prompt and the 30 generated prompts were rewritten to match: preface is in every English file; contents comes from the md section (a missing one is reported, not made, not asked); abbreviations are one generated page; board on page 6; own preface from `own_preface.json`. Re-tested the embedder on saved Vol 21 HTML: pages 1–10 in order.
