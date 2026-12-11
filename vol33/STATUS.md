# Vol 33: Aitareya Brahmana (chapters 31-40) and Aitareya Aranyaka — status

Source: 7 scanned PDFs (1057 pages) of the 1949-52 Kannada edition (Sayana's commentary + H. P. Venkata Rao's Kannada explanation). Branch `claude/vol33`.

## What exists
- **Transcription:** `vol33/work/scan_pages/p0001.md … p1057.md` (all 1057 pages), side list of doubts `vol33/work/doubts/` (not present for pages 7-45, 100-102, which were done before the side list existed). One reader per page; 567 `[?]` marks; no Devanagari typed (11 pages with the Devanagari avagraha sign were changed to the Kannada avagraha by script, commit 43dfdbbd9).
- **Translation:** `vol33/Aitareya_Vol33_English_Translation.md`, 180 of 180 windows (`python3 tools/nk/nk.py audit 33`), one progress note ("Done through PDF page 1057"), `nk.py recheck 33` = 0 problems. 942 `**NOTE**` marks = 942 rows of `vol33/review/notes.tsv`.
- Tool: `tools/nk/nk.py` (copied from the Nirukta branch; adapted: work name, `[?]` replaced by `…` in the source given to the translator, printed-English paragraphs left out).

## Decisions made without the user (defaults)
- No corrected Kannada file exists, so no `[?]` was resolved; they became `…` and, where the sense depended on them, NOTEs.
- 952 paragraphs of English printed in the book itself are not in the windows and not translated (`review/english_paragraphs_not_translated.tsv`). A few printed-English fragments inside Kannada paragraphs were nevertheless carried into the English by the agents (e.g. P3300244, P3303707, P3303853).
- The index of opening words (windows 65-73) was made by script (every Sanskrit copy matches kn.md; the English is a generic "chapter X, section Y").

## Known weaknesses (honest)
- **No independent reader** has checked the transcription or the English. Many scan readings are at 40-65% (ma/va, ā/ū, digits in references and running heads, faded small print); see the weak-page list below. The second-reader/vote pass (`scan_repair.py`) has not been run.
- The gates check structure (copies match kn.md letter for letter, digits are in the Kannada, no remarks, no Devanagari/IAST typed), not sense. English for garbled Sanskrit and Kannada rests on the commentary's sense.
- **Windows 103-106** were first built by script and then redone by hand (commit after the merge); still weak: P3302983, P3302984, P3303001 (garbled Sanskrit) and four colophon paragraphs with padding copies.
- **Window 173** is one huge paragraph with copies placed in rough order; windows 169-173 contain copies added only to satisfy the danda gate.
- Other places listed in `review/repair_log.md`: P3302625 (NOTE with a wrong premise), P3304069 ("matararn rehi"), P3304552 (loose English), P3301908/P3301921/P3301923 index fragments, dropped index fragments in w0066/w0067.
- Printed references that disagree with each other are kept as printed with NOTEs; many abbreviations were expanded by the agents' own reading.
- Several agents ran `next` once too often (windows 91, 157, 173 were done by the previous batch's agent); the cost list `parts/batch_costs.md` therefore names those windows with their batch.
- The branch history still contains 1455 scan JPEGs (393 MB) committed by mistake early on (untracked since ad66da249; no force-push). The squash merge into main did not carry them.

## Weak transcription pages for a second reader
p0564, p0589, p0594, p0617, p0640, p0666, p0559, p0801, p0804 (upper half mostly `[?]`), p0806-0807, p0848-0849, p0855-0856, p0870, p0875-0876, p0887-0888, p0891, p0902, p0906, p0924, p0927, p0929, p0938, p0942, p0953, p0959-0960, p0981, p0986, p0991, p1000-1002, p1014, p1017, p1020, p1026, p1028-1029, p1030-1032, p1034-1035, p1040, p1042-1050, p1053 (and the front pages 5-6).

## Not done
- Second independent reader of the scans and vote; resolution of the `…` places from a user-supplied corrected text.
- Print build (no `publish/` run for this volume), front matter, Devanagari/IAST layout checks beyond `nk.py`.
- Merge into `main` only on the user's word (an earlier squash merge covers only the transcription of pages 502-639).
