# Prompt: start the English translation of a Nirukta volume (paste into the session that finished transcribing)

You are continuing the Kannada → English translation of Yaska's Nirukta (1949–52 Kannada edition: Nirukta text, Skandasvamin's Sanskrit commentary, H. P. Venkata Rao's Kannada explanation). Your volume N has been transcribed from page scans. Vols 34 and 35 are finished by the route below; copy it exactly. Read `CLAUDE.md`, `tools/nk/BRIEF.md` and `vol35/STATUS.md` first. Do not invent a new route; fix the shared tool (`tools/nk/nk.py`) if it blocks you.

## 1. Before any translation: the source text must be clean
The translator must never see these, so remove them first (as for Vols 34/35, logged in `volN/review/`):
- **No `?` / `[?]` marks.** Every doubtful-letter mark must be resolved from the user's corrected text file (the user supplies `…_kannada_text_corrected.md`; apply it, log each change in `volN/review/user_corrections_applied.tsv`). Never resolve a mark from memory or from another edition. A mark that cannot be resolved from the corrected file is removed and the place becomes a `**NOTE**` later; the translator never writes `?` or `[?]`.
- **No number marks** (`4-?`, `[?]` inside numbers) and **no running-head marks**: remove them, list what was removed in `volN/review/number_marks_removed.tsv` and `head_marks_removed.tsv`. A number is never guessed.
- Page files `volN/work/scan_pages/pNNNN.md` are the base; the combined file is `volN/work/Nirukta_VolN_Kannada_Text_first_pass.md`. Text is never "corrected" by you except from the user's file.

## 2. No page breaks in the English
- The English file contains **no page numbers, no PDF/book page references, no running heads, no `---` page separators, no "continued" lines**.
- The planner (`python3 tools/nk/nk.py plan N`) cuts windows of whole **paragraphs** (about 9,000 Kannada letters, about 5 PDF pages) and **joins a paragraph that continues over a page break into one paragraph** when the previous one has no sentence-final punctuation. A paragraph that still starts or ends mid-sentence is translated as it stands, never completed from memory.
- Paragraph ids `PNnnnnn` appear only as hidden `<!-- Pid -->` comments in the built file; `nk.py rebuild N` writes `volN/Nirukta_VolN_English_Translation.md` from the per-window `en.md` files, with one trailing line `**Progress note:** Done through PDF page K`. Only `nk.py` writes the output file.

## 3. Headings and sections (what the English file shows)
- First line of the built file: `# Nirukta, Vol N: English translation`. There are **no other markdown headers (#, ##)** and nothing bold except the marks below; a heading of the book is an ordinary paragraph of its own, translated plainly:
  - section opening `ಅಥ … ಖಂಡಃ` → "Now the thirty-sixth section."; closing `ಇತಿ … ಖಂಡಃ` → "Thus the thirty-sixth section is concluded." (or "Thus ends the twenty-fifth section ..." as the Kannada says).
  - adhyaya/pada headings and the Introduction title: the plain English of the Kannada, one line, no numbering of your own.
- Write each heading **once** ("Now the third section.", never "Now the third section. The third section."). Re-read every heading line before running `done`.
- Do not add titles, summaries or section names the Kannada does not have.

## 4. Sanskrit: three layers by script, the translator types no Devanagari or IAST
- Every Sanskrit sentence/verse/term is copied **letter for letter from kn.md inside `⟦ ⟧`** (Kannada letters); the script (`tools/rv/convert.py kn2deva`, then `publish/tools/translit/add_iast.py`) makes Devanagari + IAST. The English has **no diacritics at all** (write Indra, Agni, Yaska, Nirukta, khanda).
- A copy starts and ends at a space; a sandhi-joined word is never cut (end the copy before it and give that word in English); a copy never crosses a danda (split at it); a danda never stands outside a copy; no replacement or Latin/Devanagari letter inside a copy; every paragraph with a danda needs at least one copy; a paragraph that is only Sanskrit still gets its English after each copy.

## 5. Notes instead of question marks
- No `?`, `[?]`, `[sic]`, "as printed", "as supplied", "in the print", translator's remarks, brackets of comment, or clauses about spelling/dots/gaps/fused words.
- Where the Kannada is garbled, a number is impossible or stray, a reference looks misprinted, or the sense needs the editor: write `**NOTE**{the Kannada words concerned and the question}` right after the place. The script moves the braces' text to `volN/review/notes.tsv` (the mark stays in the English as **NOTE**). Per CLAUDE.md these are settled by the default rule (English kept as written); never hand the user a list to review.
- Numbers exactly as printed (Kannada numerals → Western digits); a printed number that looks wrong is copied as printed with a NOTE; a spelled-out number stays in words; never add a number the Kannada lacks. References keep their form: `ನಿ.` is written "Ni."; other abbreviations Anglicised as printed (Nigha., Vai. Sha., Tai. Sam.); a misprinted abbreviation is written as printed with a NOTE, never corrected from memory.

## 6. The loop (agent route; the API route was tried and skipped)
1. `python3 tools/nk/nk.py plan N` (windows in `volN/nk/windows.json`).
2. One **fresh Sonnet agent per batch of five windows**, one agent at a time, with the prompt used for Vol 35 (see git history of this session or `tools/nk/BRIEF.md`): per window `python3 tools/nk/nk.py next N` (once per window, never after the fifth), read `WIN/TASK.md`, write `WIN/en.md`, run `python3 tools/nk/nk.py done N WIN --note "…"` until it prints `VERIFIED` (it checks, builds, commits, pushes). Agents run no git command.
3. After each batch: append its token count to `volN/parts/batch_costs.md`, `git add -f volN`, commit, push; check `python3 tools/nk/nk.py audit N | head -1`. Never two writers on one volume; do not commit while an agent is running.
4. Read each agent's report for slips the gates miss (remark-like clauses, doubled headings, backtick quotes) and fix them with exact-once edits, then `nk.py recheck N` and `nk.py rebuild N`.
5. At the end: write `volN/STATUS.md` (copy the shape of `vol35/STATUS.md`, honest weaknesses), `recheck N` = 0 problems, `rebuild N`, the number of `**NOTE**` in the English equals the rows of `volN/review/notes.tsv`, commit and push to the session branch.
- Merge into `main` only when the user says so. No pull request, no force-push.
- Usage limit: if an agent is cut off, wait for the reset, then continue from the last pushed window (`audit N` says how many are done).

## 7. Honest report at the end
State windows done, paragraphs, NOTE count, agent tokens, and the known weaknesses (the gates check structure, not sense; no independent reader has checked the volume).
