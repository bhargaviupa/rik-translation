# Design: English translation of the Nirukta (Vols 34, 35) by the Batch API

Written Dec 8 2026. Status: DESIGN, nothing built, no money spent. Budget ceiling given by the user: **$20 for the whole job**.

## 1. What the source is (measured on the corrected first-pass text)
Per page (PDF page): running head, then paragraphs. A paragraph is either a Nirukta passage (Sanskrit in Kannada script, ends at a danda) followed after "—" by Skandasvāmin's commentary (Sanskrit in Kannada script) and Venkata Rao's Kannada explanation, or plain Kannada commentary. Structure markers: `ಅಥ … ಖಂಡಃ` (a khaṇḍa begins), `ಇತಿ … ಖಂಡಃ` (it ends), `ಖಂಡ. N ]` in running heads.
| | Vol 34 | Vol 35 |
|---|---|---|
| characters | 1.82 M | 1.75 M |
| Kannada letters | 1.48 M | 1.45 M |
| paragraphs | 4,701 | 6,077 |
| khaṇḍa lines | 323 | 259 |
| longest paragraph | 1,817 | 2,906 |
No paragraph is longer than 3,000 characters, so a paragraph is a safe unit that is never cut.

## 2. What the Ṛgveda route gives and what it cannot
Reusable as they are: the batch mechanics of `tools/rv/api_batch.py` (prepare, submit, status, collect, cost log), the repair loop idea of `collect_loop.py`, `tools/rv/convert.py` (Kannada→Devanagari), `publish/tools/translit/add_iast.py` (Devanagari→IAST), the rules of CLAUDE.md (translator types no Devanagari/IAST; no remarks; supplied text is the base; append-only; commit and push every step).
Not usable: `batch.py` windows, the Ṛk/sūkta/Pada/Sāyaṇa block gates, Wikisource Ṛk checks, Pratipadārtha. They are built for verse blocks. The Nirukta is prose and commentary.
Decision: **new, small, shared tools in `tools/nk/`**, written once for both volumes (no per-volume code). They call into `tools/rv` only for the batch client, converters and cost log.

## 3. Unit of work
**Window = whole paragraphs, about 8,000 Kannada letters (about 5 pages), cut only between paragraphs and never inside a khaṇḍa heading.** Roughly 185 windows per volume, 370 in all. Each paragraph gets an id `[Pnnnn]` (volume, running number) before it is sent; the answer must return every id in order. Page marks `<!-- PDF page N -->` travel with the text so the answer can say which pages it covers.
Why not larger: a cut-off answer is the most common failure; at 5 pages each answer is about 4–6k tokens, far from any output limit.

## 4. The request (system prompt, cached; same for all windows)
1. Task: translate Yāska's Nirukta with Skandasvāmin's commentary and Venkata Rao's Kannada explanation, paragraph by paragraph, faithfully, plain scholarly English, no summary, nothing left out, nothing added.
2. **Sanskrit rule:** the translator never writes Devanagari or IAST. Every Nirukta word, quotation, Vedic verse, grammatical rule or technical term that must appear in Sanskrit is copied from the Kannada exactly, inside `⟦ ⟧`. A script turns each into Devanagari + IAST. Long Sanskrit passages that are only quoted (a Vedic verse, a Nirukta line) are not translated twice: each Nirukta sentence gets one `⟦ ⟧` copy followed by its English meaning as the commentary gives it.
3. **Numbers:** copy every number and every reference (Ṛgveda, Nighaṇṭu, Pāṇini sūtra) as printed; convert Kannada numerals to Western digits; never correct, never add one. No `[?]`, no `[sic]`, no remarks. A place that needs an editor's decision is marked `**NOTE**{question}`; the script moves the question to `review/notes.tsv`. Settled by the default rule (English kept, row in `decided_by_default.tsv`), no list for the user (CLAUDE.md second-pass rule).
4. Glossary of fixed renderings (built once from a pilot, shown in the prompt): khaṇḍa, nighaṇṭu, nirvacana, nāma, ākhyāta, upasarga, nipāta, bhāva, sattva, the six modifications of being, etc. Terms the translator is unsure of are left as `⟦ ⟧` copies with a gloss, never invented.
5. Format of the answer: `### Printed p. N` is not used; instead, per paragraph: `[Pnnnn]` newline English. Headings (khaṇḍa lines) are returned as `## Khaṇḍa k` exactly in the supplied order.

## 5. Script gates (free, run on every answer before it is accepted)
1. Every `[Pnnnn]` of the window appears once, in order; none extra.
2. Every `⟦…⟧` occurs letter for letter in that paragraph's Kannada (as `check_inline.py` does for the Ṛgveda).
3. Every number and reference in the English is in the Kannada paragraph; every Kannada numeral group of the paragraph is in the English (Kannada → Western).
4. Length ratio English/Kannada letters per paragraph within a band set from the pilot (catches omitted or doubled text); paragraph with Sanskrit only may be shorter.
5. No Devanagari, no IAST diacritics, no Kannada in the English outside `⟦ ⟧`; no remark words (`as supplied`, `as printed`, `sic`, `[?]`, `translator`); `**NOTE**{…}` count equals rows written.
6. Khaṇḍa headings: the sequence of `ಅಥ … ಖಂಡಃ` / `ಇತಿ … ಖಂಡಃ` equals the Kannada's.
A failing paragraph is re-sent alone (direct request, about 2 cents) up to twice, then settled by the default rule (English kept as the best answer, row in `decided_by_default.tsv`), never left for the user.
Second reader for Nirukta quotes only: `vol34/refs/Nirukta_Devanagari_MUM.txt` (root text). After the build, each `⟦…⟧` that is a Nirukta sentence is compared with it by script; mismatches are listed in `review/nirukta_text_diff.tsv` and, where the Kannada is wrong, handled by the source-fix rule. This tests the first-pass transcription as well.

## 6. Build and files
`tools/nk/build.py` assembles per volume `volN/Nirukta_VolN_English_Translation.md` (append-only, one progress note at the end, same as the Ṛgveda route) from the accepted answers: khaṇḍa headings, paragraphs in order, each `⟦ ⟧` replaced by `Devanagari (*IAST*)` on its own lines by script. A parallel `volN/Nirukta_VolN_Kannada_Text.md` is the corrected text. `volN/STATUS.md`, `volN/review/{repair_log.md,notes.tsv,decided_by_default.tsv}`. Commit and push after every collected batch.

## 7. Cost (estimate, NOT measured; the key is not set so tokens were not counted)
Assume 1 token per Kannada letter (worst case; real tokenisers are close to this for Kannada script).
- Input per volume: 1.5 M text + prompt (cached, 3k per window) ≈ 1.6 M tokens → batch rate $1/MTok ≈ **$1.6**.
- Output per volume: about 250,000 English words ≈ 330,000 tokens → batch rate $5/MTok ≈ **$1.7**.
- ≈ **$3.3 per volume, $7 for both**. Re-sends and gate repairs add 10–20 %. Safety factor 2 gives **$14, under the $20 ceiling.**
The first real number comes from a **pilot of 3 windows (about $0.10)**: it fixes the tokens-per-letter ratio, the length band for gate 4, and the glossary.

## 8. Order of work
1. Set `RIK_API_KEY` (user). Pilot: 3 windows from Vol 34 (a Nirukta-quote page, a pure commentary page, a khaṇḍa boundary), read by me line by line against the Kannada; adjust the prompt and the gates. Free besides $0.10.
2. `plan` for Vol 34 prints the window count and estimate from `count_tokens`; ask the user only if the estimate is over $8.
3. Submit Vol 34 as one batch; collect with a repair loop like `collect_loop.py` (known faults repaired, others printed as MANUAL).
4. Same for Vol 35 with the glossary extended from Vol 34.
5. Two independent read-only QA readers (24 pages each, English against Kannada, as in the Ṛgveda route) per volume; repairs counted over the whole volume, not only the sample.
6. Report in a few plain lines; merge into `main` only on the user's word.

## 9. Risks stated honestly
- The first-pass Kannada has unmarked transcription errors the corrected file may not cover; the English is only as good as that text. The Devanagari root text is the check for Nirukta quotations only, not for commentary or the Kannada explanation.
- Translation of Skandasvāmin's grammar-heavy Sanskrit is hard; terms the model cannot place will be copied in `⟦ ⟧` with a gloss, not guessed. A scholar's read of a sample is the only real test of accuracy; the gates test structure, not sense.
- The cost estimate is unmeasured until the pilot.
