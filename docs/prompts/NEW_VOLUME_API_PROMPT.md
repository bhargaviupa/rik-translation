# Prompt for a session that translates a NEW volume by the Batch API (the Vol 30 route)

Paste into a new Claude Code session on the repo `bhargaviupa/rik-translation` (Sonnet is enough for the dispatcher; the reader agents of step 9 are Opus). Replace **N** by the volume number. Written Nov 27 2026 from Vols 23, 30, 27, 28, 22 and 13, which were all made this way: each took one session, 80–212 windows, **$4–13 of API money**, and none needed more than a few dozen hand repairs.

You are the **dispatcher**. You do not translate and you start no translator agents: windows are sent to the API as one batch, scripts check and commit them, you repair what the scripts cannot. Read first: `CLAUDE.md`, `docs/HANDBOOK.md` §5 (new volume), §6a (the API route), §11 (finishing checklist), `docs/LESSONS.md` (last twenty entries), `docs/prompts/CLEANUP_SETTLE_PROMPT.md` (how doubts are settled and what to look for), `vol30/STATUS.md` and `vol28/STATUS.md` (finished examples). Do not read other volumes.

## 0. What the user decides, and when to stop

- **Money:** ask once, in one question: the ceiling for the whole volume (suggest $15–20; real costs: $0.058 per window of six pages, about $0.58 per 10 windows; Vol 30 with 212 windows $11.81). The estimate that `plan` prints is high (the real cost is 45–75 % of its low end). A yes with a ceiling covers `submit`, the preface, re-sent windows and the accent `--api` run. Never print `RIK_API_KEY`. No retries (`--retries`) unless the user says so.
- **Git:** branch `claude/volN` (or the session's branch); commit and push after every step; never force-push; no pull request. **Merge into `main` only on the user's word** (they usually say it after the QA samples; merge in a separate worktree, see step 11).
- **Stop and tell the user** only when: `audit N` fails without a visible reason; the scope does not fit the text (a sūkta out of sequence, a missing page range); a stage costs more than twice its estimate; the usage limit is near (commit and push first). Everything else is repaired by you and logged, without questions.

## 1. Inputs (the user uploads the machine-read files)

1. `git fetch origin main && git switch -c claude/volN origin/main`; `pip install indic-transliteration rapidfuzz openpyxl anthropic`; `python3 tools/rv/ws_index.py build` (the Wikisource index; once per container).
2. The files arrive as `rig_N_1.md`, `rig_N_2.md`, … (page images embedded as base64, a `Markdown source` first line, a `Pages: n/n` footer). Copy them to `volN/html/inK.md`, then:
   - `python3 tools/rv/extract_figures.py N volN/html/inK.md --write` for each (pictures out to `volN/html/figures/`; **two files can name a picture alike** (`fig_line00100.jpg`): after extracting, `grep -o "figures/fig_line[0-9]*\.jpg" volN/html/*.md | sort | uniq -d` and rename the first one, as Vol 28 had to);
   - remove the lines `Pages: n/n` and `Markdown source`;
   - `python3 tools/rv/merge_md.py volN/html/rig_N.md in1.md in2.md … --write` (lossless; if it refuses at the seam, join by hand with a `---` page separator between the last page of one file and the first of the next); delete the `inK.md` files afterwards.
3. `python3 tools/rv/html_pages.py volN/html/rig_N.md` → page range, **printed page numbers it did not find**, anomalies. For each missing number look at the page: (a) a page without a running head (a sūkta's first page: `|| ಶ್ರೀಃ ||`) → insert `<!-- page P -->` before it; (b) a head the splitter does not recognise (an OCR variant of the title, a full stop after the number) → extend `html_pages.py` (shared tool, small change, say so in `docs/LESSONS.md`); (c) a **page that is not in the text at all** (the sentence breaks between P−1 and P+1; Vol 28 lacked 162, 604, 605) → do not invent it; write it in `volN/review/page_flags.md` and tell the user at the end, the volume is translated without it.
4. Printed p. 1 has no head: insert `<!-- page 1 -->` before the opening ॐ of the body. Anything after the last printed page (an appendix introduction) goes to a separate file `volN/html/appendix_….md`, not into the page text.
5. Find in the text: where the preface (ಮುನ್ನುಡಿ / ಪೀಠಿಕೆ), the contents and the abbreviations are (line numbers → `volN/html/_layout.json`), the scope (Maṇḍala, sūkta range from the title page, the contents and the first sūkta heading).
6. `python3 tools/rv/batch.py new N --mandala M --start-page 1 --source "volN/html/rig_N.md@1-LAST"`; then bring `volN/volcfg.json` to the conventions of `vol28/volcfg.json`: `"window": 6`, `"mandalas": [...]`, `"note_style": "NOTE"`, `"no_iast_blocks": ["bhashya"]`, `"grammar": "sanskrit"`, `"layout": "subheads"`, `"printed_english_label": "English translation"` (or `"English translation (H. H. Wilson)"` for Maṇḍala 1), `"branch"`/`"branches"`; remove `scan` and `numerals` entries and the `volN/numerals` folder. Create `volN/STATUS.md` from `docs/STATUS_TEMPLATE.md`, `volN/parts/`, `volN/review/`.
7. `python3 tools/rv/batch.py audit N` must pass ("done through printed p. 0"). Commit and push.

## 2. Word meanings before anything is sent (so the API does not translate misread words)

`python3 tools/rv/pratipada_check.py N --source` (free), `python3 tools/rv/pratipada_apply.py N` previews the certain one-letter corrections, `... N --write` applies and logs them (`volN/data/source_fixes.tsv`, `review/repair_log.md`). Use `--from-page P` for a volume that is already partly translated. If more than a third of the Ṛks are `noref`, the layout or the page range is wrong: stop and say so. Rows left (`fix`, `near`, `absent`) are not touched. Commit and push.

## 3. Preface (one request)

`python3 tools/rv/api_front.py N FIRST LAST preface` (line numbers from `_layout.json`; costs $0.10–0.30; checks must say PASS; run it in the background, it takes minutes). It is installed **after the whole volume is collected**, with `... preface --install`, when no window job runs (check the cost line afterwards: the install step may send the request again).

## 4. Plan, estimate, submit

`python3 tools/rv/api_batch.py plan N --windows 400` (free; prepares every window, counts tokens, prints the estimate; it prints "no further window" when the text ends). Check the window count against the pages (6 pages per window). On the user's ceiling: `python3 tools/rv/api_batch.py submit N --windows 400` (one batch; batches end in 5–60 minutes). Commit and push. Wait in the background: `until python3 tools/rv/api_batch.py status N | grep -qi ended; do sleep 120; done`.

## 5. Collect, with the repair loop

`python3 -u tools/rv/collect_loop.py N claude/volN > /tmp/loop.log 2>&1` (run in the background; **nothing else may write to the repository while it runs**; the hook "uncommitted changes / unpushed commit" during this time is the loop's own work: do not commit by hand). `collect` writes every answer, runs `done` per window in page order (build, all gates, commit, push) and stops at the first failing gate; the loop repairs the faults it knows (doubled Ṛk headings, a quoted Pratipadārtha line, a cut-off answer) and starts `collect` again; at any other fault it prints `MANUAL:` and the gate text and ends. The loop is new (Nov 27 2026): read its log after the first stop.

Repair a `MANUAL` stop by hand in the window folder (`volN/work/wPPPP/en.md` or `kn.md`), then `python3 tools/rv/batch.py done N volN/work/wPPPP --note "…"`, add one line to `volN/review/repair_log.md`, start the loop again (finished windows are skipped). The faults seen on Vols 13, 22, 28 and how each was repaired:

| gate text | cause | repair |
|---|---|---|
| "no remarks such as 'as supplied'…" | the translator left a remark (`[sic as printed]`, `[as printed: …]`, a placeholder `[This block … is placed below]`) | delete it (and put a misplaced block under its Ṛk label) |
| "Sanskrit word typed in Latin letters inside double quotes" / "inline ⟦…⟧ segment not in kn.md" | IAST typed, or a quotation copied without its comma | replace by `⟦…⟧` copied exactly from `kn.md`, or leave the word out |
| "English references without Kannada twin: ['6-4-16']" | a sūtra number in the composed grammar differs from the Kannada (typed from memory) | set it to the Kannada's number, even if the print is wrong |
| "blocks under the label of another section: [[bN]]" | a label lost in the supplied text at a page break (`*ಪದಪಾಠಃ*`, `*ಸಾಯಣಭಾಷ್ಯಂ*`), or the window skipped one block number | insert the label with `batch.py fix N WIN kn "OLD" "NEW"`; or renumber `[[bN]]` after the skipped number |
| "unbalanced ⟪ ⟫" | a grammar entry runs across a page break | close the first half with ⟫ |
| "kn.md still has a [figure: …] line" | a picture in the text | open the picture (Read): if it only repeats blocks that are there, remove the line with `batch.py fix`; else copy its text letter by letter into `kn.md` |
| "no `### Printed p. N` heading" / "no <en>" | the answer was cut off | `python3 tools/rv/api_window.py N P1,P2,…,P6` re-sends that window (about $0.1), then `done` |
| VERIFY FAIL "Saṃhitā labels … sub-headings" | the window put a Ṛk heading, Saṃhitā heading and block before the Anuvāda (or doubled the heading) | `collect_loop.py` removes the doubled pair; a block before the Anuvāda: move it under the Saṃhitā heading that follows, delete the first heading pair and the stray remark |

## 6. Finishing steps (free, by script)

1. `batch.py audit N`, `check_labels.py N`, `check_inline.py`, `batch.py rkheads N --dry-run` ("nothing to change").
2. `python3 tools/rv/api_front.py N FIRST LAST preface --install`; then `audit N`.
3. `python3 tools/rv/kn_headings.py N` (preview; WARNs about a misprinted sūkta number in a Kannada title line are normal, the heading follows the English order; a sūkta line printed twice is folded) then `--write`.
4. Sūkta and Ṛk structure against the Wikisource index (`CLEANUP_SETTLE_PROMPT.md` section 3, item 2: count the `## Sūkta` and `#### Ṛk` headings and compare with the table `rik` of `refs/wikisource/index/ws.sqlite`): every sūkta present, in order, each Ṛk count equal to `refs/wikisource/index/ws.sqlite`; a sūkta without a "Number of Ṛks" particulars line → write it from the Kannada lines.
5. `python3 tools/rv/notes_resolve.py N --write` (every NOTE row settled by the default rule; marks stay, no list for the user). Before it: test the premise of any NOTE that says "not located in the supplied text".
6. `python3 publish/tools/accents/accent_volume.py N --html refs/mandala/rv_mandalaM.html` (report; add `--api` only inside the ceiling), `python3 tools/rv/annotate_report.py N`.
7. `volN/STATUS.md` (scope, source, cost from `volN/parts/batch_costs.md`, repairs, counts, open items), `PUBLICATION_TODO.md` (one dated line), commit, push.

## 7. Quality check by independent readers (HANDBOOK §11 item 5)

Two **read-only Opus agents** in parallel, each 24 pages (12 spread evenly, 12 with "Special Topics"; different pages for the second), the task text of `CLEANUP_SETTLE_PROMPT.md` section 5, each writing only `volN/review/qa_sample.md` / `qa_sample_2.md`. Repair every ERROR and every MINOR that is not derived Sanskrit; **count each kind of fault over the whole volume** (a missing particulars line, a truncated quotation) before assuming the sample found them all; one line per repair in `repair_log.md`; commit, push.

## 8. Report to the user (a few plain lines)

Scope, pages, windows, cost, how many repairs and of which kinds, the QA counts and what is left unrepaired (derived Sanskrit, grammar Kannada words), pages missing from the text, and what needs the user (the front-matter scan PDF for the print build; nothing else). Say that the merge to `main` waits for their word.

## 9. Merge (only when the user says so)

In a separate worktree, so that no running job is disturbed: `git fetch origin; git worktree add -B mainmergeN /tmp/mainwt origin/main; cd /tmp/mainwt; git merge --no-ff claude/volN -m "Merge Vol N …"`; a conflict in `docs/LESSONS.md` or `PUBLICATION_TODO.md` or a `volN` file that `main` also has: keep both sides (for `volN` files keep the branch's version); `git push origin mainmergeN:main`; remove the worktree. Check afterwards that `origin/main` equals the merge commit.

## 10. What stays the same as in Vol 30

The route (supplied text → page splitter → pratipada fix → preface → one batch → collect → repairs → kn headings → notes settled → QA samples), the conventions in `volcfg.json`, the gates, and the rules of `CLAUDE.md` (no translator remarks, Sanskrit copied and never typed, the supplied text is the base, append-only output files). What is new since Vol 30: the repair loop (`collect_loop.py`), `notes_resolve.py`, `legacy_compare.py` (only for a volume that had an older translation: `volN/legacy/`), the Pratipadārtha `--from-page`, the head variants in `html_pages.py`, and the two parallel QA readers.
