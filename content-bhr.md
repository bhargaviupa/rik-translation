# English contents into the md — what was done (session of Nov 28 – Dec 1 2026)

Task: `docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md` — the English contents of every volume goes INTO the volume's English md as one standard section, so that every builder gets it through the shared print step (`printfix.contents_sections`) as the uniform linked table.

## 1. The standard section
```
## Table of Contents

### The Third Adhyāya of the First Aṣṭaka.

**33 — The thirty-third sūkta, beginning ⟦ಏತಾಯಾಮೋಪ⟧** — p. 1
The application (viniyoga) of the sūkta. — p. 1
```
- One entry per printed contents line, same order, pages exactly as printed (misprints stay as printed).
- Sanskrit is copied from the Kannada line inside ⟦ ⟧, never typed. The print step turns it into Devanagari/IAST and drops the brackets.
- **Placement (user, Nov 28):** right after the Preface (the Preface is at the very top of the file; another session moved it there in Vols 1–10 and 14), before the first adhyāya/sūkta heading or the first arabic `### Printed p. N`.

## 2. Tools made or changed (all shared, none per volume)
| File | What |
|---|---|
| `publish/tools/frontmatter/contents_to_md.py N [--write] [--show n]` | Builds the section from `volN/contents_en.json` + the Kannada contents (the scan transcription `volN/contents_src/contents_kn.md` where there is one, else the supplied md), inserts it after the Preface, replaces an earlier section of its own and the old ad-hoc contents sections, logs the edit in `volN/review/repair_log.md`. Drops OCR junk lines (“Publish”, “Page number”, “…artifacts.”), turns page-less adhyāya/maṇḍala lines into `###` headings. |
| `publish/contents_md.py` | `section(vol)` reads the section from the md for the builders whose clean step cuts the front. |
| `publish/printfix.py` | `contents_sections`: knows the page marks of `volbook` (`h3.pg`), strips ⟦ ⟧, numbers a sūkta entry whose bold was already set plain. |
| `publish/volbook.py` | `cut_contents_section`: the md section is taken out of the body and set as the contents page (replaces `contents_en.json`). `printed_at`: see §6. |
| `publish/build_vol45.py`, `publish/build.py` | Carry the section (Vols 3–10 and 3) after the heading pass. |
| `tools/rv/api_frontmatter.py` | Works for legacy volumes without `volcfg.json`; creates `parts/`; correct ordinals (“2nd”, “3rd”, not “3th”). |

## 3. Per volume
Written in the md (entries / sūktas / printed pages):

| Vol | Entries | Sūktas | Pages | Source of the English |
|---|---|---|---|---|
| 1 | — | — | — | **left for later (user)** |
| 2 | 86 | 16 | 2–783 | API draft (this session) |
| 3 | 88 | 12 | 1–641 | API draft |
| 4 | 79 | 14 | 1–573 | existing `contents_en.json` |
| 5 | 162 | 15 | 1–707 | API draft |
| 6 | 139 | 16 | 1–617 | API draft |
| 7 | 108 | 14 | 1–554 | API draft |
| 8 | 163 | 18 | 1–827 | existing json |
| 9 | 130 | 9 | 2–601 | existing json |
| 10 | 130 | 15 | 1–697 | existing json |
| 11 | 166 | 21 | 2–692 | existing json |
| 12 | 179 | 8 | 1–725 | API draft |
| 13 | 171 | 18 | 1–652 | API draft |
| 14 | 271 | 30 | 3–947 | API draft |
| 15 | 185 | 26 | 1–790 | existing json |
| 16 | 127 | 31 | 1–872 | API draft |
| 17 | 287 | 41 | 1–1006 | existing json |
| 18 | 242 | 48 | 1–849 | **scan transcription (user's scan)** |
| 19 | 170 | 52 | 1–848 | API draft |
| 20 | 140 | 53 | 1–838 | existing json |
| 21 | 103 | 66 | 1–828 | scan transcription |
| 22 | 109 | 61 | 1–596 | scan transcription |
| 23 | 76 | 44 | 2–827 | scan transcription |
| 24 | 70 | 47 | 2–781 | scan transcription |
| 25 | 122 | 79 | 1–872 | scan transcription |
| 26 | 132 | 54 | 1–885 | API draft |
| 27 | 187 | 54 | 1–989 | scan transcription |
| 28–30 | 119 / 177 / 281 | 31 / 23 / 97 | 1–672 / 1–1007 / 1–1286 | existing json |

- API drafts: `tools/rv/api_frontmatter.py N --contents volN/contents.json` (contents parsed by `contents_parse.py`), about $0.12–0.22 per volume, about $1.7 in all for Vols 2–26 (Vol 2’s cost line was not logged: `parts/` was missing at the time).
- Scan transcriptions (Vols 18, 21–25, 27): one Sonnet agent per volume following `docs/prompts/CONTENTS_TRANSCRIBE_PROMPT.md`; each wrote `volN/contents_src/{contents_kn.md, contents_en.tsv, NOTES.md}` and `volN/contents_en.json`. Corrections to the supplied OCR, misprints and doubtful readings are in each `NOTES.md`.
- The scans uploaded by the user for Vols 4, 8, 9, 10, 11, 17 and 20 were byte-identical to the `contents_scan.pdf` already in the repo; Vols 18 and 21–25, 27 were new and are saved as `volN/contents_src/contents_scan.pdf`.

## 4. A mistake made and repaired
My first replacement of old ad-hoc contents sections ended at the next `## ` heading and removed real text in Vol 2 (`# Part II`, Page 1 …). Vols 2, 9 and 10 were restored from the commit before and redone with an end rule that only stops at a `#`/`##` heading. Later, for every volume 2–30, the md without its contents section was compared before/after each rewrite: text outside the section is unchanged.

## 5. Builds
Every builder family was proved with an HTML-only build (PDF writing switched off; no tracked PDF touched, no `build_all.py`): `build_vol2`, `build.py` (Vol 3), `build_vol45` (Vols 4–10), `volbook` (11–30), Vol 1’s own builder. Result at the last full run (before the final merge from `main`): all 30 English books and all 30 Kannada books build; each English book has a contents table with links and no ⟦ left in it. A re-run after the last merge from `main` was started; its result is not in this file.

Settings that were missing and are now added (not part of the contents work itself):
- `english_md` in `pubcfg.json` of Vols 12, 13, 14, 16, 22, 24, 25, 26 (they could not build an English book).
- `volN/frontmatter_en.json` with only the contents heading for Vols 2, 3, 5, 6, 7, 12, 13, 14, 16, 19, 22, 23, 24, 25, 26, 27 (Vol 27’s is the version from `main`). The board of scholars and the abbreviations are **not** made per volume: they are common pages in `publish/frontmatter/` (embedder switched off: `order.json` `"embed": false`).

## 6. Printer of the original removed (user, Dec 1)
“We can’t put old press details here.” In every `volN/pubcfg.json` the `imprint` is now `Śrī Jayacāmarājendra Vedaratna-mālā<br>[printer to be supplied]` (+ the year of the original’s printing, where known), `press` is empty, and the old name is kept as `press_original` (a record, never printed). `publish/volbook.printed_at` and one sentence of `publish/build.py` print the placeholder; `publish/release.json` has a new empty field `printer` that fills it for all volumes at once; `publish/pubcfg_kan.py` writes the placeholder for new configs.

## 7. Git
Branch `claude/gracious-lamport-8yeqtx`. Merged into `main` twice (after the first stage and after the Preface placement); two large merges from `main` were resolved (append-only logs kept on both sides; Vols 6 and 12 md: preface and contents both kept; Vols 6, 9, 14 md taken from `main`, then the section re-placed by the script; Vol 27 `frontmatter_en.json` taken from `main`). The last merge of `main` into the branch is pushed; the final push to `main` waits for the full HTML build.

## 8. Open
- **Vol 1** — user: later.
- Pages that go down in the contents (kept as printed; not yet marked `**NOTE**` nor listed in `notes.tsv`): Vol 3 (583→582), Vol 5 (606→603, 667→568), Vol 8 (592→569), Vol 14 (716→712), Vol 15 (538→443), Vol 16 (568→565), Vol 17 (840→242), Vol 19 (838→815), Vol 21 (498→411), Vol 22 (920→291), Vol 25 (647→555, 850→556), Vol 27 (758→754), Vol 29 (882→683, 986→937). Vol 5’s 667→568 may be the appendix merged by the parser.
- Entries without a page (written without ` — p.`): Vol 2 (2), Vol 6 (1), Vol 12 (3), Vol 13 (1).
- Fewer sūktas found than the volume covers: Vol 2 (16 of 17), Vol 3 (12 of 13), Vol 6 (16 of 19) — not traced. Vol 27: script 54, agent 53 — not traced.
- Vol 25: ordinal of Sūkta 9.13 printed ಹದಿನೂರನೆಯ (ಹದಿಮೂರನೆಯ meant) — in `vol25/contents_src/NOTES.md`, unchanged. Vol 23: three Pariśiṣṭa lines were edited in the transcription (space removed after the digits) to get past a parser rule; a parser fix would remove the workaround.
- Doubtful letters from the scans: each volume’s `contents_src/NOTES.md`.
- Four ⟦ remain in the body text of Vol 16 (Saṃhitā verse quotations) — not in the contents.
- No English wording of the API drafts or the agents’ translations was reviewed by a second reader.
- `PUBLICATION_TODO.md` records the first stage only; it still needs the final counts and dates.
