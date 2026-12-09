# Vol 35 (Nirukta, adhyayas 7-14): English translation status

- **Source:** the user's corrected Kannada text (`vol35/work/scan_pages/`), 1,002 PDF pages. Every `[?]` mark was removed or settled before translation (`review/DECISIONS.md`).
- **Translation:** `vol35/Nirukta_Vol35_English_Translation.md`, complete: 201 windows of whole paragraphs, 6,059 paragraphs, made by Sonnet agents with `tools/nk/nk.py`. Every window passed the script gates (paragraph ids, Sanskrit copies equal to the Kannada letter for letter, numbers, remarks, Sanskrit presence). Last `recheck 35`: 0 problems; `audit 35`: 201/201 windows, one progress note ("Done through PDF page 1002").
- **Sanskrit:** every Sanskrit sentence is a `⟦ ⟧` copy from the Kannada, converted by script to Devanagari + IAST. The translator typed no Devanagari or IAST.
- **Decisions without the user:** 429 `**NOTE**` marks in the text = 429 rows in `review/notes.tsv` (garbled Kannada, impossible printed numbers, stray numerals, doubtful reference abbreviations). Per CLAUDE.md they are settled by the default rule (English kept as written); nothing is for the user to review.
- **Known weaknesses (not verified by an independent reader):**
  1. No QA sample by independent readers has been done yet (the Ṛgveda route has two); the gates check structure, not sense.
  2. Where the Kannada has a Sanskrit word fused to the next word, or a dash/quote/dots attached, the copy stops before it and that word appears in English only, so some Sanskrit quotations are partly English-only.
  3. Reference abbreviations are written in Anglicised form as printed (Ni., Nigha., Tai. Sam., ...), not checked against one list; windows before about 100 may differ slightly from later ones.
  4. Remark-like clauses and doubled headings were caught by hand in windows 31, 32, 106, 142, 156, 176; the gates do not catch these, so a few may remain elsewhere.
- **Cost:** agent tokens per batch of 5 windows were about 176,000-278,000 (list in `parts/batch_costs.md`, total 8.7M logged); no API money spent.
