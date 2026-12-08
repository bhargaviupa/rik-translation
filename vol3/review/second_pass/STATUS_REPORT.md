# Vol 3 second pass — status report
*Made by `python3 tools/rv/sp_report.py 3` from `findings.tsv`, `questions.tsv`, `batches.tsv`, `open.tsv`; updated 2026-12-07. Format: `docs/SECOND_PASS_REPORT.md`.*

## 1. State
- **Stage:** S2 limited: [?] marks done
- **Pages read:** 647 (1–647)
- **Findings:** 109 — applied 86, kept/not applied 23 (English kept: misprints and doubts settled by rule; see part 5); edits ok 86, failed 0
- **Reader tokens (batches so far):** 233k; per page 0.4k
- **Last commit:** pending

## 2. Batches
| Batch | Pages | Findings | Applied | Edits ok / failed | Kept / not applied | Tokens | Commit | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | 1–647 | 109 | 86 | 86 / 0 | 0 | 233k | pending | limited pass, marks only: 109 [?] seen, 86 removed (49 corrected), 23 kept; [sic] and GLOSS stay in the md (brief), the print strips them |

## 3. Findings by kind
| Kind | Applied | Kept / not applied | Total |
|---|---|---|---|
| Q2 | 32 | 23 | 55 |
| Q1 | 54 | 0 | 54 |

By reader: R1 109

## 4. Open items (not findings)
- none recorded

## 5. Questions for the editor
**0 open questions** in `questions.tsv` (the editor decides only what the rules cannot: nothing else is asked).

Settled by rule, no reading needed: 1 Kannada misprints where the English is kept (`kn_misprints.tsv`); 22 places where the English is kept unchanged and listed for the scholar sample (`decided_by_default.tsv`). Impossible or odd printed numbers applied as printed are in part 4.

## 6. Files
`vol3/review/second_pass/findings.tsv` · `questions.tsv` · `batches.tsv` · `open.tsv` · `edits/` (edit files and results) · `../repair_log.md` (every English repair, heading "second pass") · `../../data/source_fixes.tsv` (edits of the supplied Kannada)

## 7. Next
the next page batch; then S3 totals (re-run the S0 checks), S4 coverage, S5 pictures, S6 records
