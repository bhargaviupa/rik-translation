# Smoke test of the English build, all volumes (no PDFs)

*2026-11-29. `python3 publish/smoke_all.py`; stand-in for WeasyPrint, so only the PDF rendering is skipped. OK = builder ran, embedder ran, preface/contents/abbreviations filled (introduction too for Vols 1 and 5).*

| Vol | Result | Builder | Front-page slots filled | Note |
|---|---|---|---|---|
| 1 | FAIL | build_vol1.py full | abbreviations,original_preface | slots not filled: contents, introduction |
| 2 | FAIL | build_vol2.py full | abbreviations | slots not filled: contents, original_preface |
| 3 | FAIL | build.py 3 full | abbreviations | slots not filled: contents, original_preface |
| 4 | FAIL | build_vol45.py 4 full | abbreviations | slots not filled: contents, original_preface |
| 5 | FAIL | build_vol45.py 5 full | abbreviations | slots not filled: contents, introduction, original_preface |
| 6 | FAIL | build_vol45.py 6 full | abbreviations | slots not filled: contents, original_preface |
| 7 | FAIL | build_vol45.py 7 full | abbreviations,original_preface | slots not filled: contents |
| 8 | FAIL | build_vol45.py 8 full | abbreviations,original_preface | slots not filled: contents |
| 9 | FAIL | build_vol45.py 9 full | abbreviations | slots not filled: contents, original_preface |
| 10 | FAIL | build_vol45.py 10 full | abbreviations | slots not filled: contents, original_preface |
| 11 | OK | volbook.py 11 eng | abbreviations,contents,original_preface |  |
| 12 | OK | volbook.py 12 eng | abbreviations,contents,original_preface |  |
| 13 | OK | volbook.py 13 eng | abbreviations,contents,original_preface |  |
| 14 | OK | volbook.py 14 eng | abbreviations,contents,original_preface |  |
| 15 | OK | volbook.py 15 eng | abbreviations,contents,original_preface |  |
| 16 | OK | volbook.py 16 eng | abbreviations,contents,original_preface |  |
| 17 | OK | volbook.py 17 eng | abbreviations,contents,original_preface |  |
| 18 | OK | volbook.py 18 eng | abbreviations,contents,original_preface |  |
| 19 | OK | volbook.py 19 eng | abbreviations,contents,original_preface |  |
| 20 | OK | volbook.py 20 eng | abbreviations,contents,original_preface |  |
| 21 | OK | volbook.py 21 eng | abbreviations,contents,original_preface |  |
| 22 | OK | volbook.py 22 eng | abbreviations,contents,original_preface |  |
| 23 | OK | volbook.py 23 eng | abbreviations,contents,original_preface |  |
| 24 | OK | volbook.py 24 eng | abbreviations,contents,original_preface |  |
| 25 | OK | volbook.py 25 eng | abbreviations,contents,original_preface |  |
| 26 | OK | volbook.py 26 eng | abbreviations,contents,original_preface |  |
| 27 | OK | volbook.py 27 eng | abbreviations,contents,original_preface |  |
| 28 | OK | volbook.py 28 eng | abbreviations,contents,original_preface |  |
| 29 | OK | volbook.py 29 eng | abbreviations,contents,original_preface |  |
| 30 | OK | volbook.py 30 eng | abbreviations,contents,original_preface |  |

20 of 30 volumes pass.
