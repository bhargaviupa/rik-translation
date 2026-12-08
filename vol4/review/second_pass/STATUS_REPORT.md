# Vol 4 second pass — status report
*Made by `python3 tools/rv/sp_report.py 4` from `findings.tsv`, `questions.tsv`, `batches.tsv`, `open.tsv`; updated 2026-12-07. Format: `docs/SECOND_PASS_REPORT.md`.*

## 1. State
- **Stage:** S2 limited: [?] marks done
- **Pages read:** 571 (1–571)
- **Findings:** 140 — applied 67, kept/not applied 73 (English kept: misprints and doubts settled by rule; see part 5); edits ok 59, failed 0
- **Reader tokens (batches so far):** 281k; per page 0.5k
- **Last commit:** pending

## 2. Batches
| Batch | Pages | Findings | Applied | Edits ok / failed | Kept / not applied | Tokens | Commit | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | 1–571 | 140 | 67 | 59 / 0 | 0 | 281k | pending | limited pass, marks only: 140 [?] seen, 67 removed (38 corrected), 73 kept |

## 3. Findings by kind
| Kind | Applied | Kept / not applied | Total |
|---|---|---|---|
| Q2 | 29 | 73 | 102 |
| Q1 | 38 | 0 | 38 |

By reader: R1 140

## 4. Open items (not findings)
- none recorded

## 5. Questions for the editor
**0 open questions** in `questions.tsv` (the editor decides only what the rules cannot: nothing else is asked).

Settled by rule, no reading needed: 17 Kannada misprints where the English is kept (`kn_misprints.tsv`); 57 places where the English is kept unchanged and listed for the scholar sample (`decided_by_default.tsv`). Impossible or odd printed numbers applied as printed are in part 4.

## 6. Files
`vol4/review/second_pass/findings.tsv` · `questions.tsv` · `batches.tsv` · `open.tsv` · `edits/` (edit files and results) · `../repair_log.md` (every English repair, heading "second pass") · `../../data/source_fixes.tsv` (edits of the supplied Kannada)

## 7. Next
the next page batch; then S3 totals (re-run the S0 checks), S4 coverage, S5 pictures, S6 records
