# Decisions for the repair stage (user, Dec 7 2026)

- Running-head marks (`[?]` on the first line of a page) are ignored: this volume does not need to match the original page numbers. The six failing heads of `scan_check.py` (Vol 35: pages 45, 288, 384, 515, 689, 779) are left as they are.
- Number marks (`[?]` after a digit) are ignored for now; only a 2-page pilot of Vol 35 was repaired (`reread_applied.tsv`, 28 changes). The first-pass readings stay in the page files with their `[?]`.

- Number marks (a `[?]` right after a digit) were removed in bulk (user, Dec 7 2026). See Vol 34 DECISIONS.md for the sample check. Pages and counts: `number_marks_removed.tsv`; the marked text is in git history. Word and head marks remain.

- Head marks (a `[?]` in the first line of a page, the running head) removed in bulk (user, Dec 7 2026); counts in `head_marks_removed.tsv`. Only word marks remain.

- Word marks of Vol 35 resolved by the user's own corrected file (Dec 8 2026): 435 marks, 309 changed, 126 confirmed; also 18 unmarked edits (running-head chapter numbers, a few words). Every change is a row of `user_corrections_applied.tsv`. No `[?]` remains in Vol 35.
- Vol 35 w31, w32: removed a remark-like clause, a repeated heading, backtick quotes (exact-once edits).
