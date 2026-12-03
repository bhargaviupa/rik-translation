# Archive

Files that are no longer used by any current step, kept out of the way (moved here on Nov 13 2026 at the user's request).

- `archive/volN/tools/` — the scripts each scan-period volume grew for itself (Vols 1–6, 10, 13, 14) and the helper scripts of Vol 12.
- `archive/volN/review/` — the old edit lists, note lists and scripts that lay in `volN/review/` (`.txt`, `.py`, `.sh`).
- `archive/notes/` — old session reports (Vols 1–6, combined report) and a Vol 25 note on open marks (moved Nov 29 2026).
- `archive/references/` — review and working files of the Nov 17–20 2026 reference consolidation (moved Nov 29 2026; the live list is `rv/references.tsv`).
- `archive/tools_rv/` — shared scripts no longer used by any step: `run_volume.py` (never run end to end), and `refs_guess.py`, `refs_guess_checks.py`, `refs_final.py` (tools of the Nov 17–20 2026 reference consolidation; they write into `archive/references/`). Moved Nov 29 2026.
- `archive/volN/` (Dec 3 2026, per-volume clean-up; paths mirror the original, e.g. `archive/vol12/START_PROMPT.md` was `vol12/START_PROMPT.md`): old session prompts and state files that a volume's own `STATUS.md` calls obsolete (Vols 10–14), the Vol 12 reader test, Vol 22's `rig_22_merged/ordered/review.md` (history versions; the marked master `rig_22_marked.md` stays), Vol 10's built `rig_10_1.html`, Vol 17's old-printer `Vol17_working_copy_English.md` and `Vol17_review_copy_*.pdf` (replaced by `vol17_full_Eng/Kan.pdf`), Vol 14's two doubt-triage backups, Vol 26's `check_images`, Vol 7/17 `page_ii`/`page_iii` page strips, Vol 11's pilot README, Vol 17's `data/decisions_work`. Older `STATUS.md`/`README.md` lines may still name the former paths; read them as `archive/volN/…`.
- Also `archive/volN/` (Dec 3 2026, second group): the old scan-based versions kept for comparison — Vol 11 `…_scan_English_Translation.md` and `…_scan_Kannada_Text.md`, Vol 13 `legacy/` (old English PDF, `…_scan.md`, `vol13_full.pdf`), Vol 14 `…_scan_English_Translation.md`, Vol 1 `kannada/` (`…_OLD_scan_html.md`, `…_Kannada_Review.md`) — and Vol 26's raw `html/rig_26.machine_read.md` (`rig_26.md` is the working source). The comparison tools (`legacy_compare.py`, `legacy_refs.py`, `compare_translations.py`) take paths as arguments: point them at `archive/volN/…` to re-run.

Nothing here is read by `tools/rv/` or `publish/`. The one script that was still in use, `vol14/tools/accents.py`, moved to `publish/tools/accents/accents.py`.
Old runbooks and state files in the volume folders still name the former paths (`volN/tools/…`); read them as `archive/volN/tools/…`.
