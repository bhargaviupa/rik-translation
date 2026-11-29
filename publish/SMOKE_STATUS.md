# Smoke test of the English build, all volumes (no PDFs)

*2026-11-29. `python3 publish/smoke_all.py`; stand-in for WeasyPrint, so only the PDF rendering is skipped. OK = builder ran, embedder ran, preface/contents/abbreviations filled (introduction too for Vols 1 and 5).*

| Vol | Result | Builder | Front-page slots filled | Note |
|---|---|---|---|---|
| 1 | FAIL | build_vol1.py full | original_preface | slots not filled: abbreviations, contents, introduction |
| 2 | FAIL | build_vol2.py full |  | slots not filled: abbreviations, contents, original_preface |
| 3 | FAIL | build.py 3 full |  | slots not filled: abbreviations, contents, original_preface |
| 4 | FAIL | build_vol45.py 4 full |  | slots not filled: abbreviations, contents, original_preface |
| 5 | FAIL | build_vol45.py 5 full |  | slots not filled: abbreviations, contents, introduction, original_preface |
| 6 | FAIL | build_vol45.py 6 full |  | slots not filled: abbreviations, contents, original_preface |
| 7 | FAIL | build_vol45.py 7 full | original_preface | slots not filled: abbreviations, contents |
| 8 | FAIL | build_vol45.py 8 full | original_preface | slots not filled: abbreviations, contents |
| 9 | FAIL | build_vol45.py 9 full |  | slots not filled: abbreviations, contents, original_preface |
| 10 | FAIL | build_vol45.py 10 full |  | slots not filled: abbreviations, contents, original_preface |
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
| 22 | FAIL | none |  | no English builder in build_all.builder() |
| 23 | OK | volbook.py 23 eng | abbreviations,contents,original_preface |  |
| 24 | FAIL | none |  | no English builder in build_all.builder() |
| 25 | FAIL | none |  | no English builder in build_all.builder() |
| 26 | OK | volbook.py 26 eng | abbreviations,contents,original_preface |  |
| 27 | FAIL | volbook.py 27 eng |  | FileNotFoundError: [Errno 2] No such file or directory: '/home/user/rik-translation/vol27/frontmatter_en.json' |
| 28 | OK | volbook.py 28 eng | abbreviations,contents,original_preface |  |
| 29 | OK | volbook.py 29 eng | abbreviations,contents,original_preface |  |
| 30 | OK | volbook.py 30 eng | abbreviations,contents,original_preface |  |

16 of 30 volumes pass.
