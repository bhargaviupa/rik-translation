# Vol 34 (Nirukta, adhyayas 1-6): English translation status

- **Source:** the user's corrected Kannada text (`vol34/work/scan_pages/`, corrected by the user Dec 8 2026), 1,042 PDF pages. Every `[?]` mark was removed or settled before translation (`review/DECISIONS.md`).
- **Translation:** `vol34/Nirukta_Vol34_English_Translation.md`, made by Sonnet agents with `tools/nk/nk.py` (214 windows of whole paragraphs, 4,742 paragraphs). Every window passed the script gates (paragraph ids, Sanskrit copies equal to the Kannada letter for letter, numbers, remarks, Sanskrit presence). Last `recheck 34`: 0 problems.
- **Sanskrit:** every Sanskrit sentence is a `⟦ ⟧` copy from the Kannada, converted by script to Devanagari + IAST. The translator typed no Devanagari or IAST.
- **Decisions without the user:** the translation carries 290 `**NOTE**` marks, each with its question in `review/notes.tsv` (garbled Kannada, impossible printed numbers, stray numerals). Per CLAUDE.md they are settled by the default rule (English kept as written); nothing is for the user to review.
- **Known weaknesses (not verified by an independent reader):**
  1. No QA sample by independent readers has been done yet (the Ṛgveda route has two); the gates check structure, not sense.
  2. Windows 28-33: Sanskrit copies were added afterwards in groups at the start of each paragraph, not next to each rendering.
  3. The abbreviation `ನಿ.` in references: windows 1-163 expanded it as Nighantu or Nirukta, windows 164-214 write "Ni." as printed.
  4. Windows 1-6 were translated before the corrected text was complete; 20 paragraphs were checked against the corrections, only the copies were repaired.
  5. A few windows of the closing material (211, 212, 214) were generated partly by script by the agent (index-like lists); read them first if a reader checks.
- **Cost:** agent tokens per batch of 5 windows were 184,000-276,000 (list in `parts/batch_costs.md`); no API money spent.
