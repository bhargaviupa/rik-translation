# Decisions for the repair stage (user, Dec 7 2026)

- Running-head marks (`[?]` on the first line of a page) are ignored: this volume does not need to match the original page numbers. The six failing heads of `scan_check.py` (Vol 35: pages 45, 288, 384, 515, 689, 779) are left as they are.
- Number marks (`[?]` after a digit) are ignored for now; only a 2-page pilot of Vol 35 was repaired (`reread_applied.tsv`, 28 changes). The first-pass readings stay in the page files with their `[?]`.

- Number marks (a `[?]` right after a digit) were removed in bulk (user, Dec 7 2026: "you will have to remove them with an optimal option"). Sample check of PDF pages 402 (Vol 34) and 357 (Vol 35) against the scans: ordinary pages had every sampled reference digit right; the densest page (Vol 35 p0357, tiny print) is genuinely hard to read, so some digits there may be wrong. Pages and counts: `number_marks_removed.tsv`; the marked text is in git history before this commit. Word and head marks remain.

- Head marks (a `[?]` in the first line of a page, the running head) removed in bulk (user, Dec 7 2026); counts in `head_marks_removed.tsv`. Only word marks remain.

- Word marks of Vol 34 resolved by the user's own corrected file (Dec 8 2026): all 925 marks, 4 unmarked edits. Every change is a row of `user_corrections_applied.tsv`. No `[?]` remains in Vol 34.

- Nirukta Vol 34 translation: the abbreviation ನಿ. in references was expanded inconsistently in the early windows (the brief said Nighantu, agents wrote Nirukta). Decision (Dec 9 2026, no question to the user): from window 164 it is written "Ni." as printed; a later script pass can unify the early windows. Not decided by the editor.
