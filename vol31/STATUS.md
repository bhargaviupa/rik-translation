# Vol 31 (Aitareya Brahmana, first part, adhyayas 1-13 as printed) - status

Source: three scanned PDFs (300 + 300 + 469 = 1069 pages) of the 1949-52 Kannada edition (Sayana's commentary + Kannada explanation). Scans are not committed. PDF page numbers run 1-1069 across the three files (`scan_pilot.py render --base`); printed p. 1 = PDF page 22 (offset 21); roman-numbered front matter on PDF pages 4-21.

## Done
- Transcription (first reading) of all 1069 pages: `vol31/work/scan_pages/p0001.md ... p1069.md` (1069 files), side lists of doubts `vol31/work/doubts/` (4316 rows). One Sonnet reader per 3 pages, prompt `vol31/work/scan_prompt.txt`. `[?]` marks: 44.
- Free check `scan_check.py 31 22 1069 --offset 21`: running-head numbers equal PDF - 21 on every body page except p995 (head has no visible page number on the scan); no other-script letters.
- Repairs by script, logged in `review/scan_char_fixes.tsv`: Devanagari avagraha to Kannada (23 pages), Telugu letter on p121, five running heads that lacked the page number, two garbled characters (p573, p991), Sanskrit lines of pp. 382-383 written in Devanagari by the reader and converted to Kannada letter for letter.

## Not done
- Second independent reader and vote (`scan_repair.py`): not run. Readers report that the dense Sanskrit commentary was mostly read from half-page views, not from enlarged strips, and that look-alike digits in references (2/3/7, 6/8/9, 3/5) are the weakest readings; the doubt lists name the places. Pages most often named: see the doubts files.
- No word-level check against Wikisource has been run on this volume (it is a Brahmana, not Samhita text).
- Translation: not started. The API route is blocked (Anthropic API returns 403 "Access restricted by network policy" for RIK_API_KEY from this container); `tools/nk/nk.py` is the agent route (Vol 33).
- No API money spent. Branch `claude/vol31`; nothing merged into main.

## Translation (Dec 18 2026)
- Route: agents (Batch API blocked by a network policy on the key's organization; $0 API spent). 221 windows, 4 per Sonnet agent, each checked with `nk.py check` until PASS, then appended in order with `nk.py done` (gates, commit, push per window).
- Verified by script: `nk.py audit 31` 221/221 windows, one progress note; `nk.py recheck 31` 0 problem windows; 388 `**NOTE**` marks in the English file, 388 rows in `review/notes.tsv`.
- Weak: the Kannada scan text was read once (no second-reader vote, user decision); garbled Sanskrit in the Kannada is marked NOTE rather than guessed; printed English passages inside the Kannada were left out (`review/english_paragraphs_not_translated.tsv`); the NOTEs are not yet settled by the default rule; no second QA reader run on the English.
- NOTEs settled by the default rule (Dec 18 2026, `tools/nk/notes_settle.py`): 388 rows, English kept; 303 to `review/kn_misprints.tsv` (garbled, lost or stray Kannada), 85 to `review/decided_by_default.tsv`; NOTE marks and text unchanged; no question list for the editor.
