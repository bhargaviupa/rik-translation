# Prompt: bring every volume into the searchable dataset (one agent, volume after volume)

*Dec 1 2026 (user: "one agent which goes through every volume and updates this database; keep running it till all volumes are finished"). One agent at a time; a new agent continues from `docs/DATASET_STATUS.md`. Branch `claude/clever-lamport-qr34vh`. Read first: `CLAUDE.md`, `docs/DATASET.md` (what the dataset is), `docs/DESIGN.md` §2, §3, §7, §12, `rv/__main__.py`, `rv/dataset.py`, `rv/structure.py`, `rv/importer.py`.*

## The goal
`python3 -m rv dataset 1 2 … 30` must build one database (`dataset/out/rigveda.sqlite`, generated, never committed) that holds **every volume**, each Ṛk with its parts as separate rows (verse, Pada, Sāyaṇa's bhāṣya, summary, word meanings, gist, the edition's English, special topics, grammar), the word index, the original's contents and the topic tags — as Vol 17 has today. The pilot holds Vol 17 (from units) and Vol 1 (prose, by headings).

## State on Dec 1 2026 (check it again before you start)
- `volN/data/units.jsonl` exists for **11, 17, 19, 20, 21**. Vol 17 is good (3,348 of 3,390 units have Maṇḍala.Sūkta.Ṛk). In **19, 20, 21** about half of the units have no address (ids like `21.front.samhita`, state "to do") although the text is there: find out why (two Maṇḍalas in one volume? the sūkta heading of the second Maṇḍala not recognised?) and repair it **in the shared tool**, then make the units again.
- **12–16, 18, 22–30**: no units yet. New-style volumes from the supplied text (`volN/volcfg.json` has `mandalas`; 14, 15, 16 give one number). Make them: `python3 -m rv structure N --mandalas M[,M2]` then `python3 -m rv import N`; read `volN/review/structure_report.md`, `import_report.md`.
- **2–10**: older layout (page headings, older labels). Try structure + import; DESIGN §7 says what laying old English into units means. If a volume cannot reach the acceptance below, it goes in by the prose reader (`dataset.prose_rows`, needs `publish/work/volN_clean.md`; today for 1, 2, 4, 5, 6, 7, 11; the cleaners are `publish/vol*_clean.py`) and is listed as "prose level only" with what blocks the Ṛk level. Do not spend more than a reasonable effort on one old volume: record and go on.
- **Vol 1** is in at prose level (its nature: chapters). Leave it, except that its two sūktas could get Ṛk rows if the tool can do it cleanly.

## Order
17 (verify only) → 19, 20, 21, 11 → 18, 22–30 → 12–16 → 2–10 → 1. One volume at a time, finished and recorded before the next.

## For each volume
1. `git fetch origin main && git merge --no-edit origin/main` (other sessions change volumes; on a conflict stop and report, do not resolve by guessing).
2. Make or repair its units with the shared tool (`rv structure`, `rv import`). A fault of the tool is repaired in `rv/` for all volumes (CLAUDE.md rule 7: no per-volume tool, no per-volume branch in code); after a change of the tool, make sure Vol 17's result has not got worse (same or more units with an address and with English).
3. `python3 -m rv dataset <all volumes finished so far>` and check the volume in the database:
   - **Ṛks:** the number of distinct Maṇḍala.Sūkta.Ṛk of the volume = the number in the reference text for the sūktas the volume covers (`rv.common.read_reference`; the volume's range is in `volN/pubcfg.json` `range_line` / `volN/STATUS.md`). List every missing or extra Ṛk.
   - **Parts:** per Ṛk a verse, a Pada, a bhāṣya, word meanings and a gist (where the original has them); count the Ṛks lacking each.
   - **English:** units with English / units that should have it; `words` rows > 0; contents rows > 0 (the English file's "Table of Contents"); the search finds a word of the volume typed in Latin, Devanagari and Kannada (`dataset.query`).
   A volume is **finished** when the Ṛk count agrees (or every difference is explained by the source: a page missing in the supplied text, a Ṛk the edition does not print) and at least 95% of the Ṛks have each part the original has. Otherwise it is **partial**: say exactly what is missing and why.
4. Write the volume's row in `docs/DATASET_STATUS.md` (make the file: one table — Vol | reader (units / prose) | Ṛks expected / found | units | with English | words | contents rows | open notes | state finished/partial/prose only | what is missing and why — and under it a dated log of tool changes). Numbers only from commands you ran.
5. Commit and push (`git push -u origin claude/clever-lamport-qr34vh`): the tool changes, the volume's `data/units.jsonl` and its reports, the status file. One commit per volume. Never commit `dataset/out/`.

## Once, when the page gets heavy
`dataset/out/index.html` holds all data in one file (7 MB for two volumes). Change `dataset.site()` so that each volume gets its own page (`dataset/out/volN.html`, same reader and search inside the volume) and `index.html` is a light list of the volumes with their counts; check one page in a real browser (Playwright is installed: `require('playwright')`, `chromium.launch()`), no console error, no sideways scroll at 390 px. Update `docs/DATASET.md`.

## Rules
- Nothing in a volume's existing text is changed: not the English or Kannada md, not the supplied text, not `notes.tsv`. The `rv` tool writes only `volN/data/` and its own reports in `volN/review/` (`structure_report.md`, `source_faults.tsv`, `import_report.md`). If a step would overwrite a report another session made, stop and say so.
- **No translation and no money:** a missing English part is recorded, not written; no API tool is run (`RIK_API_KEY` is not to be used). Sanskrit is never typed: it comes from the units and the reference through the project's transliteration.
- No PDF builds, no `build_all.py`, no change under `publish/` (except reading), `publish/frontmatter/`, `tools/rv/batch.py` or the print step. No pull request, no merge into `main`, no force-push.
- `pip install indic-transliteration rapidfuzz openpyxl` at the start. One long job at a time.
- Honest reports (CLAUDE.md rule 4): what was verified and how; a commit is reported only when seen in `git log`.
- If your context is getting short, finish the volume you are on, bring `docs/DATASET_STATUS.md` up to date, commit, push, and stop: the next agent continues from the file.

## Final message (short)
The status table as it stands; the volumes finished in this run; the tool changes; what is partial or prose-only and why; the next volume to do; the last commit as seen in `git log`.

---
## Run 2 (Dec 1 2026): what is left after the first run
The first run put all 30 volumes into the database (`docs/DATASET_STATUS.md`: 20 finished at Ṛk level; Vols 2–10 partial; Vol 1 prose only). The dispatcher checked a sample (Vols 5, 21, 30: Ṛk counts 152, 641, 679 as reported; 10.129.1 has all its parts). Everything above still binds. Do these, in this order, one volume at a time, each recorded in the status file and committed:
1. **Vols 2–10: the English at Ṛk level.** Their English files go by pages ("Page 44 — Sūkta 21, Rik 1"), so `rv import` lays nothing. Write the cutter in the shared `rv/importer.py` (DESIGN §7 "Laying old English into the units"): cut the old file at its own headings and labels, give each piece to the unit of the same sūkta, Ṛk and part; inside a part keep the order. **Text is taken over as it stands, never rewritten**; Sanskrit blocks of the old file are not taken over. A piece that cannot be placed with certainty stays where it is today (prose beside the units) and is counted in `import_report.md`: no guessing. Start with the volume whose headings name the Ṛk everywhere (2, 3, 4, 5, 10), then 6, 7, 8, 9. Acceptance per volume: as in the first part (≥ 95% of the Ṛks have each part the original has, in English), otherwise "partial" with the exact count and reason. Report honestly if the old layout does not allow it for a volume: that is a result, not a failure.
2. **The 12 Ṛks not found** (Vol 3: 1.23.13, 1.24.2, 7, 9, 10, 11, 13; Vol 8: 1.95.1, 1.108.10; Vol 10: 1.122.5, 1.123.6, 1.129.1): for each, say whether the verse is missing in the supplied text, garbled so that the match fails, or merged with a neighbour; repair the matcher where it is the tool's fault; list the rest for the user.
3. **Vol 1: Ṛk rows for 1.1 and 1.2** if it can be done cleanly (its Kannada file cut so that the introduction is not one preface unit); otherwise say what blocks it.
4. **Vol 17:** its units were not rebuilt because 47 decisions of `vol17/data/import_fixes.json` no longer match the changed English file. Say which decisions, and whether they can be carried over by script without loss; do it only if nothing is lost.
