# Decisions for the repair stage (user, Dec 7 2026)

- Running-head marks (`[?]` on the first line of a page) are ignored: this volume does not need to match the original page numbers. The six failing heads of `scan_check.py` (Vol 35: pages 45, 288, 384, 515, 689, 779) are left as they are.
- Number marks (`[?]` after a digit) are ignored for now; only a 2-page pilot of Vol 35 was repaired (`reread_applied.tsv`, 28 changes). The first-pass readings stay in the page files with their `[?]`.

- Number marks (a `[?]` right after a digit) were removed in bulk (user, Dec 7 2026: "you will have to remove them with an optimal option"). Sample check of PDF pages 402 (Vol 34) and 357 (Vol 35) against the scans: ordinary pages had every sampled reference digit right; the densest page (Vol 35 p0357, tiny print) is genuinely hard to read, so some digits there may be wrong. Pages and counts: `number_marks_removed.tsv`; the marked text is in git history before this commit. Word and head marks remain.

- Head marks (a `[?]` in the first line of a page, the running head) removed in bulk (user, Dec 7 2026); counts in `head_marks_removed.tsv`. Only word marks remain.

- Word marks removed in bulk (user, Dec 7 2026); the reader's best reading stays. Each place is a row in `word_marks_removed.tsv` (page, line, word, mark position). No `[?]` remains in the volume.
