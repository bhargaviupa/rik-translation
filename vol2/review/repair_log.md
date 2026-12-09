
- **Nov 17 2026, glosses of quoted passages replaced by the marker `**GLOSS**`** (user: glosses are to come from our own edition, requirement B3.5): 160 labelled glosses in exact forms replaced whole by `tools/rv/gloss_marker.py 2 --write`; every removed gloss is kept in `review/glosses_removed.tsv` (line, form, text); 69 labelled lines in other forms left unchanged and listed in `review/glosses_left.tsv`. Checked: 682 changes of all volumes listed before writing, 30 read before and after, none damaged; marker count equals removed rows.
# Vol 2 repair log

- Nov 17 2026: file opened for the agreed clean-up pass (user, Nov 17 2026). Step A1: counts and proposal written (`cleanup_proposal.md`); text unchanged.
- Nov 17 2026: user decision: `[?]` after a number/reference is retained for the user's review (112 marks by script); not removed in Part A.
- Nov 17 2026: user decision: `[?]` on lines with Devanagari retained (237; IAST twins 57 proposed to stay with them).
- Nov 17 2026: user decision: `[sic]` (143) retained.
- Nov 17 2026, kind `oldnotes` (tools/rv/cleanup_remarks.py 2 oldnotes): 3 old mid-file "Progress:"/"Target for next session" note pairs (6 lines) and the closing block (progress note, "This pass", "Open flags", "scan ends here": 6 lines) removed; one trailing `**Progress note:** Done through printed p. 808` written. Checked: git diff shows only removed lines; 30 samples read.
- Nov 17 2026, kind `notes`: 156 whole-line italic notes `*( … )*` in which every clause is a process remark of an exact form (page-header notes, "Saṃhitā accents as printed; Pada unaccented", "English as printed", "re-read from the better scan", "Grammar characterized, sūtras kept", numeral-pass notes) removed whole; notes with any other sentence (content, reading notes, first-person, marks) stay. Page-header notes carried the running head with its varga number: the text of each is in removed_remarks.tsv. Checked: diff shows only these lines removed, no empty notes, no new triple blank lines; 30 samples read before/after (all clean).
- Nov 17 2026, kind `clauses`: in 68 notes that mix a process remark with content, only the whole sentences of the exact process forms (page-header sentence, "Saṃhitā accents as printed; Pada unaccented", "English as printed", "re-read from the better scan", "Grammar characterized, sūtras kept", numeral-pass sentences) were taken out; the rest of the note stays as written (old text and new text in removed_remarks.tsv, column 4 "old ==> new"). A splitter bug (a digit counted as an abbreviation) had hidden notes whose header ended in a number; fixed in `cleanup_remarks.py`. 30 samples read before/after.
- Nov 17 2026, kind `tentative` (user: keep the gloss, drop the remark): 121 lines — trailing `[tentative…]` tags on Gloss lines, `Gloss (mine; tentative):` → `Gloss:`, `— mine and tentative` / `: mine and tentative.` after a quoted gloss, `gloss mine and tentative:` prefix removed; the gloss text is untouched. Then 2 more whole notes (about glosses being mine) removed by the `notes` kind. Left (listed for the user, mixed with other content or with a `[?]` explanation): the notes at the places where "tentative" is still in the file (about 24). 30 samples read.
- Nov 17 2026, kind `asprinted` (user: mark goes, number stays): the exact tag ` [as printed]` removed in 105 lines (146 places); forms with more in the bracket (`[as printed, for 8-1-72]`, `[as printed; …]`, 100 places) stay for the user's review. Old text of each line in removed_remarks.tsv. Checked by script: no new space-before-punctuation, `( `, or double space; 12 samples read.
- Nov 17 2026: after Part A kinds, `[?]` (429 left, none removed) listed by kind in open_readings.tsv; refs_marked.tsv regenerated for the new line numbers.
- Nov 17 2026, Part B step 1–2 (no change to the text): `publish/tools/accents/accent_compare.py` (shared tool) reads the Vol 2 layout (Roman label `**॥ Saṃhitā-pāṭhaḥ ॥**`, `> ` lines, `॥N॥` end, trailing `[accent ?]`); `accent_volume.py` now also recognises that label. Report: `vol2/review/accent_report.tsv` (176 rows). 176 Ṛks in the file = 176 in the reference for sūktas 3–19, numbers agree one by one.
- Nov 17 2026, Part B step 3 (user: replace with the reference's): `accent_replace.py 2 --sukta 3 19 --write` replaced the Saṃhitā lines of 93 Ṛks (50 accent differences, 43 letter differences) with the reference's, cut at its dandas into our line count, our own `॥N॥` kept, marks after visarga/anusvāra (project rule); 176 of 176 now equal in `accent_compare.py`. Checks: no mark after/before a virama, no doubled pluta digit with marks, no dotted circle, 20 replaced verses read; 42 `[accent ?]` tags on block lines then removed. Nothing changed outside the Saṃhitā lines.
- Nov 17 2026, kind `firstperson` (user: remove the first-person notes): in whole-line notes, every sentence with I/my/me/mine **outside quotations and italics** and a remark word (print, read, reference, digit, flag …) removed; 73 notes touched (about 50 whole notes, the rest rewritten without those sentences). Not touched: notes mentioning "tentative" (user keeps them for review), first-person words inside glosses/translations ("I approach you …"), inline brackets. One explanatory sentence naming `[sic]` went with its note (the 142 `[sic]` marks in the text are unchanged); 16 explanatory mentions of `[?]` went with their notes (the 413 `[?]` marks in the text are unchanged).
- Nov 17 2026, kind `asprinted2` (user: remove `[as printed…]`): every bracket `[…as printed…]` without Devanagari, `*`, `[sic]` or a leading `?` removed in 69 lines (81 places, including `[as printed, for 8-1-72]`: the standard number named there is in removed_remarks.tsv). 22 brackets with Sanskrit or `[sic]` stay.
- Nov 17 2026, merge into main: main had meanwhile replaced 160 labelled glosses by `**GLOSS**` (`gloss_marker.py`) in the same file, so the two versions of the English file conflicted in 93 places. Resolution: main's file taken as the base and the whole clean-up re-run on it by the same scripts, in the same order (oldnotes, notes, clauses, tentative, asprinted, firstperson, asprinted2, 42 `[accent ?]` tags, accent_replace of the 93 Ṛks). Result: `[?]` 413, `[sic]` 142, tentative 23 (the rest of the glosses having gone to GLOSS), 176 of 176 Ṛks equal to the reference. `removed_remarks.tsv`, `open_readings.tsv`, `refs_marked.tsv` regenerated for the merged text; `verse_corrections.tsv` rewritten by the same run.
- 2026-11-18: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: en deva 1852, en latin 2990, en latin-twin 622; every change is a row of review/refs_applied.tsv.

## Second pass: accent doubts (tag ACCENT)
- The verses of the volume are the accented verses of the reference (and agree with Wikisource apart from its conventions): the doubts about the accents of the old reading are settled; 93 end marks and 23 remark lines removed (`tools/rv/qmark_cleanup.py 2 accent`). Rows: old line numbers of the file before this edit.
  - line 514: end mark: `tā́ nā́satyā vṛktábarhiṣaḥ |* [accent ?]` → `vā́kavaḥ sutā́ nā́satyā vṛktábarhiṣaḥ |*`
  - line 517: remark deleted: `*(Accents read from the better scan. [accent ?]: the print has the svarita stroke over स्रा of दस्रा with a do` → ``
  - line 910: end mark: `ṣitó víprajūtaḥ sutā́vataḥ |* [accent ?]` → ` yāhi dhiyéṣitó víprajūtaḥ sutā́vataḥ |*`
  - line 913: remark deleted: `*(Accents read from the better scan. [accent ?]: the print has a further small mark above व of सुताव॑तः, not i` → ``
  - line 2967: end mark: `ā́ntsupāráḥ sunvatáḥ sákhā |* [accent ?]` → `yo3vánirmahā́ntsupāráḥ sunvatáḥ sákhā |*`
  - line 2968: end mark: `*tasmā íṃdrāya gāyata ||10||* [accent ?]` → `> *tasmā íṃdrāya gāyata ||10||*`
  - line 2970: remark deleted: `*(Accents read from the better scan; [accent ?]: on this page the print shows through from the back, and the m` → ``
  - line 5244: remark deleted: `*(In the second line the svarita strokes stand over "sa" and "gi" in the print; their placement is doubtful, h` → ``
  - line 5252: end mark: `*samasminnṛṃjate giraḥ ||9||* [accent ?]` → `> *samasminnṛṃjate giraḥ ||9||*`
  - line 5486: remark deleted: `*(In the first line the print has, over "gā" of "gāthinaḥ," a svarita stroke as well as the anudātta bar; only` → ``
  - line 5493: end mark: `ád índram arkébhir arkíṇaḥ |* [accent ?]` → `gāthíno bṛhád índram arkébhir arkíṇaḥ |*`
  - line 5718: remark deleted: `*(The print sets the svarita stroke over "sū" (not over "ryaṃ"), and over "bhi" of "gobhir" both a stroke and ` → ``
  - line 5725: end mark: `asa ā́ sūryaṃ rohayad diví |* [accent ?]` → `ghā́ya cákṣasa ā́ sūryaṃ rohayad diví |*`
  - line 5726: end mark: `í góbhir ádrim airayat ||3||* [accent ?]` → `> *ví góbhir ádrim airayat ||3||*`
  - line 6199: remark deleted: `*(Saṃhitā accents as printed (p. 295); Pada unaccented. In "kṣitīnām" only the bar under "kṣi" is printed; the` → ``
  - line 6207: end mark: `índraḥ páñca kṣitī́nām ||9||* [accent ?]` → `> *índraḥ páñca kṣitī́nām ||9||*`
  - line 6417: remark deleted: `*(In the second line the print sets a svarita stroke over "va" of "varṣiṣṭham" (not expected after "saham"), h` → ``
  - line 6425: end mark: `varṣiṣṭham ūtáye bhara ||1||* [accent ?]` → `> *varṣiṣṭham ūtáye bhara ||1||*`
  - line 6674: remark deleted: `*(Line 1: the strokes stand over "ma" of "mahitvam" and over "tva…"; line 2: a stroke over "dyau," and over "ś` → ``
  - line 6681: end mark: `a nú mahitvám astu vajríṇe |* [accent ?]` → `raḥ paráś ca nú mahitvám astu vajríṇe |*`
  - line 6682: end mark: `aúr ná prathinā́ śávaḥ ||5||* [accent ?]` → `> *dyaúr ná prathinā́ śávaḥ ||5||*`
  - line 6771: remark deleted: `*(The bar under "sya" of "tokasya" is faint, hence [accent ?].)*` → ``
  - line 6778: end mark: `śata náras tokásya sánitau |* [accent ?]` → `hé vā yá ā́śata náras tokásya sánitau |*`
  - line 6996: remark deleted: `*(Saṃhitā marks as read from the print; Pada unaccented. On this page several strokes seem to stand one syllab` → ``
  - line 7003: end mark: `hūtaya ūtaya indra mā́vate |* [accent ?]` → `́ hi te víbhūtaya ūtaya indra mā́vate |*`
  - line 7004: end mark: `adyaś cít santi dāśuṣe ||9||* [accent ?]` → `> *sadyaś cít santi dāśuṣe ||9||*`
  - line 7067: remark deleted: `*(In the second line strokes stand over "drā," "ma" and the final "ye"; placement doubtful, hence [accent ?].)` → ``
  - line 7075: end mark: `> *índrāya sómapītáye ||10||* [accent ?]` → `> *índrāya sómapītáye ||10||*`
  - line 8050: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: the stroke in यूथेन stands between थे and न; read as on` → ``
  - line 8058: end mark: `i yūthéna vṛṣṇír ejati ||2||* [accent ?]` → `rthaṃ cetati yūthéna vṛṣṇír ejati ||2||*`
  - line 8188: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: the stroke in सचेन्द्र stands between चे and न्द्र; rea` → ``
  - line 8196: end mark: `dra yajñáṃ ca vardhaya ||4||* [accent ?]` → ` vaso sácendra yajñáṃ ca vardhaya ||4||*`
  - line 8276: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: the stroke in सुतेषु stands between ते and षु; read as ` → ``
  - line 8284: end mark: `ṇo rāráṇat sakhyéṣu ca ||5||* [accent ?]` → `thā sutéṣu ṇo rāráṇat sakhyéṣu ca ||5||*`
  - line 8713: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: a stroke over स of सहस्र followed by a bar under ह, as ` → ``
  - line 8721: end mark: `dhī́ sahasrásā́m ṛṣim ||11||* [accent ?]` → `sū́ tira kṛdhī́ sahasrásā́m ṛṣim ||11||*`
  - line 8803: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 1: the stroke at the start stands over the right edge of प` → ``
  - line 8810: end mark: `íra imā́ bhavantu viśvátaḥ |* [accent ?]` → `ā girvaṇo gíra imā́ bhavantu viśvátaḥ |*`
  - line 8811: end mark: `ṣṭā bhavantu júṣṭayaḥ ||12||* [accent ?]` → `ṛ́ddhayo júṣṭā bhavantu júṣṭayaḥ ||12||*`
  - line 9182: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 1: a second bar stands low under स्य of वलस्य, below the s` → ``
  - line 9189: end mark: `gómató 'pāvar adrivo bílaṃ |* [accent ?]` → `aṃ valásya gómató 'pāvar adrivo bílaṃ |*`
  - line 9346: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: a bar under वां and a stroke over स्यु of श्रवांस्युत्त` → ``
  - line 9354: end mark: `téṣāṃ śrávāṃsy ut tira ||7||* [accent ?]` → `a médhirās téṣāṃ śrávāṃsy ut tira ||7||*`
  - line 9862: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 2: a stroke is printed over र of रक्षस्विनः as well as ove` → ``
  - line 9870: end mark: `*agne tváṃ rakṣasvinaḥ ||5||* [accent ?]` → `> *agne tváṃ rakṣasvinaḥ ||5||*`
  - line 10671: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 1: bars under रा, मि and म, none visible under प्रि; line ` → ``
  - line 10678: end mark: `iyam asmín yajñá úpa hvaye |* [accent ?]` → `ṃsam ihá priyam asmín yajñá úpa hvaye |*`
  - line 10679: end mark: `ádhujihvaṃ haviṣkṛ́tam ||3||* [accent ?]` → `> *mádhujihvaṃ haviṣkṛ́tam ||3||*`
  - line 11028: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 1: the bars are crowded under नक्तो and सास्मि — [accent ?` → ``
  - line 11035: end mark: `péśasāsmín yajñá úpa hvaye |* [accent ?]` → `ktoṣā́sā supéśasāsmín yajñá úpa hvaye |*`
  - line 11132: remark deleted: `*(Saṃhitā accents as printed; Pada unaccented. Line 1: the first stroke stands over सु, not over ता — [accent ` → ``
  - line 11139: end mark: ` hvaye hótārā dáivyā kavī́ |* [accent ?]` → `ujihvā́ úpa hvaye hótārā dáivyā kavī́ |*`
  - line 12088: end mark: `*havíṣmanto araṃkṛ́taḥ ||5||* [accent ?]` → `> *havíṣmanto araṃkṛ́taḥ ||5||*`
  - line 12281: end mark: `́dho 'gne pátnīvatas kṛdhi |* [accent ?]` → `trām̐ ṛtāvṛ́dho 'gne pátnīvatas kṛdhi |*`
  - line 12282: end mark: `mádhvaḥ sujihva pāyaya ||7||* [accent ?]` → `> *mádhvaḥ sujihva pāyaya ||7||*`
  - line 12365: end mark: `ḍyās té te pibantu jihváyā |* [accent ?]` → `ájatrā yá īḍyās té te pibantu jihváyā |*`
  - line 12440: end mark: ` *vipro hótehá vakṣati ||9||* [accent ?]` → `> *vipro hótehá vakṣati ||9||*`
  - line 12526: end mark: `ā mitrásya dhā́mabhiḥ ||10||* [accent ?]` → `> *píbā mitrásya dhā́mabhiḥ ||10||*`
  - line 12604: end mark: `emáṃ no adhvaráṃ yaja ||11||* [accent ?]` → `> *semáṃ no adhvaráṃ yaja ||11||*`
  - line 12799: end mark: `ṛtúnā́ tvā viśántv índavaḥ |* [accent ?]` → `sómaṃ píba ṛtúnā́ tvā viśántv índavaḥ |*`
  - line 12872: end mark: `yáṃ hi ṣṭhā́ sudānavaḥ ||2||* [accent ?]` → `> *yūyáṃ hi ṣṭhā́ sudānavaḥ ||2||*`
  - line 13111: end mark: `́ vaha sādáyā yóniṣu triṣú |* [accent ?]` → `devā́m̐ ihā́ vaha sādáyā yóniṣu triṣú |*`
  - line 13192: end mark: `ed dhi sakhyám astṛtam ||5||* [accent ?]` → `> *táved dhi sakhyám astṛtam ||5||*`
  - line 13407: end mark: `ṇaso grā́vahastāso adhvaré |* [accent ?]` → `ṇodā́ dráviṇaso grā́vahastāso adhvaré |*`
  - line 13626: end mark: `eṣṭrā́d ṛtúbhir iṣyata ||9||* [accent ?]` → `> *neṣṭrā́d ṛtúbhir iṣyata ||9||*`
  - line 13707: end mark: `ṛtúbhir dráviṇodo yájāmahe |* [accent ?]` → `ā turī́yam ṛtúbhir dráviṇodo yájāmahe |*`
  - line 13775: end mark: ` mádhu dī́dyagnī śucivratā |* [accent ?]` → `inā píbataṃ mádhu dī́dyagnī śucivratā |*`
  - line 13873: end mark: `santya ṛtúnā yajñanī́r asi |* [accent ?]` → `rhapatyena santya ṛtúnā yajñanī́r asi |*`
  - line 13874: end mark: `*devā́n devayaté yaja ||12||* [accent ?]` → `> *devā́n devayaté yaja ||12||*`
  - line 14136: end mark: `aha índraṃ prayaty adhvaré |* [accent ?]` → `rātár havāmaha índraṃ prayaty adhvaré |*`
  - line 14208: end mark: `hi háribhir indra keśíbhiḥ |* [accent ?]` → `sutám ā́ gahi háribhir indra keśíbhiḥ |*`
  - line 14209: end mark: ` *suté hi tvā hávāmahe ||4||* [accent ?]` → `> *suté hi tvā hávāmahe ||4||*`
  - line 14271: end mark: `*gauró ná tṛṣitáḥ piba ||5||* [accent ?]` → `> *gauró ná tṛṣitáḥ piba ||5||*`
  - line 14351: end mark: `ā́m̐ indra sáhase piba ||6||* [accent ?]` → `> *tā́m̐ indra sáhase piba ||6||*`
  - line 15118: end mark: `ayethām índrāvaruṇa rāyá ā |* [accent ?]` → `ukāmáṃ tarpayethām índrāvaruṇa rāyá ā |*`
  - line 15472: end mark: `vayáṃ sanéma ní ca dhīmahi |* [accent ?]` → `r íd ávasā vayáṃ sanéma ní ca dhīmahi |*`
  - line 15473: end mark: `> *syād utá prarécanam ||6||* [accent ?]` → `> *syād utá prarécanam ||6||*`
  - line 15556: end mark: `aháṃ huvé citrā́ya rādhase |* [accent ?]` → `varuṇa vām aháṃ huvé citrā́ya rādhase |*`
  - line 15650: end mark: `nu vāṃ síṣāsantīṣu dhīṣvā́ |* [accent ?]` → `varuṇa nū́ nu vāṃ síṣāsantīṣu dhīṣvā́ |*`
  - line 15651: end mark: `ábhyaṃ śárma yacchatam ||8||* [accent ?]` → `> *asmábhyaṃ śárma yacchatam ||8||*`
  - line 15750: end mark: `utír índrāvaruṇa yā́ṃ huvé |* [accent ?]` → `aśnotu suṣṭutír índrāvaruṇa yā́ṃ huvé |*`
  - line 15751: end mark: `m ṛdhā́the sadhástutim ||9||* [accent ?]` → `> *yā́m ṛdhā́the sadhástutim ||9||*`
  - line 15998: end mark: `hā́ vasuvít puṣṭivárdhanaḥ |* [accent ?]` → `́n yó amīvahā́ vasuvít puṣṭivárdhanaḥ |*`
  - line 15999: end mark: ` naḥ siṣaktu yás turáḥ ||2||* [accent ?]` → `> *sá naḥ siṣaktu yás turáḥ ||2||*`
  - line 16110: end mark: `o dhūrtíḥ praṇaṅ mártyasya |* [accent ?]` → `áṃso áraruṣo dhūrtíḥ praṇaṅ mártyasya |*`
  - line 16111: end mark: `rakṣā ṇo brahmaṇaspate ||3||* [accent ?]` → `> *rakṣā ṇo brahmaṇaspate ||3||*`
  - line 16210: end mark: `i yám indro bráhmaṇaspátiḥ |* [accent ?]` → `ó ná riṣyati yám indro bráhmaṇaspátiḥ |*`
  - line 16211: end mark: `> *somo hinóti mártyam ||4||* [accent ?]` → `> *somo hinóti mártyam ||4||*`
  - line 16282: end mark: `até soma índraś ca mártyam |* [accent ?]` → ` brahmaṇaspaté soma índraś ca mártyam |*`
  - line 16283: end mark: ` *dakṣiṇā pātv áṃhasaḥ ||5||* [accent ?]` → `> *dakṣiṇā pātv áṃhasaḥ ||5||*`
  - line 16376: end mark: `aṃ priyám índrasya kā́myam |* [accent ?]` → `átim ádbhutaṃ priyám índrasya kā́myam |*`
  - line 16377: end mark: `saníṃ medhā́m ayāsiṣam ||6||* [accent ?]` → `> *saníṃ medhā́m ayāsiṣam ||6||*`
  - line 16464: end mark: `yati yajñó vipaścítaś caná |* [accent ?]` → `ṛté na sidhyati yajñó vipaścítaś caná |*`
  - line 16465: end mark: `a dhīnā́ṃ yógam invati ||7||* [accent ?]` → `> *sa dhīnā́ṃ yógam invati ||7||*`
  - line 16530: end mark: `ṃ prā́ñcaṃ kṛṇoty adhvarám |* [accent ?]` → `i havíṣkṛtiṃ prā́ñcaṃ kṛṇoty adhvarám |*`
  - line 16531: end mark: `*hótrā devéṣu gacchati ||8||* [accent ?]` → `> *hótrā devéṣu gacchati ||8||*`
  - line 16634: end mark: `mam ápaśyaṃ sapráthastamam |* [accent ?]` → `ṃ sudhṛ́ṣṭamam ápaśyaṃ sapráthastamam |*`
  - line 16635: end mark: `*divó na sádmamakhasam ||9||* [accent ?]` → `> *divó na sádmamakhasam ||9||*`
  - line 16774: end mark: `aráṃ gopīthā́ya prá hūyase |* [accent ?]` → `cā́rum adhvaráṃ gopīthā́ya prá hūyase |*`
  - line 16775: end mark: `marúdbhir agna ā́ gahi ||1||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||1||*`
  - line 16874: end mark: `yo mahás tava krátuṃ paráḥ |* [accent ?]` → `evó na mártyo mahás tava krátuṃ paráḥ |*`
  - line 16875: end mark: `marúdbhir agna ā́ gahi ||2||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||2||*`
  - line 16948: end mark: `idúr víśve devā́so adrúhaḥ |* [accent ?]` → `hó rájaso vidúr víśve devā́so adrúhaḥ |*`
  - line 16949: end mark: `marúdbhir agna ā́ gahi ||3||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||3||*`
  - line 17050: end mark: `m ānṛcúr ánādhṛṣṭāsa ójasā |* [accent ?]` → ` ugrā́ arkám ānṛcúr ánādhṛṣṭāsa ójasā |*`
  - line 17051: end mark: `marúdbhir agna ā́ gahi ||4||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||4||*`
  - line 17154: end mark: `saḥ sukṣatrā́so riśā́dasaḥ |* [accent ?]` → ` ghorávarpasaḥ sukṣatrā́so riśā́dasaḥ |*`
  - line 17155: end mark: `marúdbhir agna ā́ gahi ||5||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||5||*`
  - line 17238: end mark: `rocané diví devā́sa ā́sate |* [accent ?]` → `ākasyā́dhi rocané diví devā́sa ā́sate |*`
  - line 17239: end mark: `marúdbhir agna ā́ gahi ||6||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||6||*`
  - line 17316: end mark: `tān tiráḥ samudrám arṇavám |* [accent ?]` → `yanti párvatān tiráḥ samudrám arṇavám |*`
  - line 17317: end mark: `marúdbhir agna ā́ gahi ||7||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||7||*`
  - line 17380: end mark: `íbhis tiráḥ samudrám ójasā |* [accent ?]` → `nvánti raśmíbhis tiráḥ samudrám ójasā |*`
  - line 17381: end mark: `marúdbhir agna ā́ gahi ||8||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||8||*`
  - line 17440: end mark: `ītaye sṛjā́mi somyáṃ mádhu |* [accent ?]` → `tvā pū́rvapītaye sṛjā́mi somyáṃ mádhu |*`
  - line 17441: end mark: `marúdbhir agna ā́ gahi ||9||* [accent ?]` → `> *marúdbhir agna ā́ gahi ||9||*`
- 2026-11-26: tools/rv/refs_apply.py: reference names made uniform by the one list (../../../tmp/claude-0/-home-user-rik-translation/c297b4c4-404a-5969-9329-baebf0e5ffee/scratchpad/refs_unify.tsv), numbers untouched: ; every change is a row of review/refs_applied.tsv.
- 2026-11-26: tools/rv/refs_apply.py: reference names made uniform by the one list (rv/references.tsv), numbers untouched: kn kannada 966; every change is a row of review/refs_applied.tsv.
- 2026-11-28 front matter: the editor's Pīṭhike (source lines 105-181 of vol2/html/rig_2_1.md) inserted as '## ಪೀಠಿಕೆ' before the first printed page of the Kannada file (tools/rv/kn_front.py); no change to the English file.
- 2026-11-28 (user: the preface must stand at the very top of the English file, as in the Kannada file): the English Preface section moved, unchanged, to directly under the title line (no line added, lost or changed; checked by script). It had been below the source/page-numbering notes (Vols 1–10) or the status note (Vol 14). Vols 7 and 8: the translator's note said 'placed here between the contents…'; reworded to say it is at the head of the file and where it stands in the book.

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (86 entries, 16 sūktas, pp. 2–783); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-28 — English contents written into the md as the standard "## Table of Contents" section by publish/tools/frontmatter/contents_to_md.py (86 entries, 16 sūktas, pp. 2–783); user-authorised edit (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md).

- 2026-11-29: tools/rv/cleanup_remarks.py 2 all --write (REQUIREMENTS B4.6, B2.6): session 0, paren 352, ownnote 246, twin 0, leaders 0 lines; every removal is a row of review/removed_remarks.tsv.

- 2026-11-29 (English review PDF): line 3655, one long italic note of ours reworded so that it no longer opens with a page heading of the working file and no longer speaks in the first person ("Page headers: …", "as I read them", "the page is crowded"); the statement about what pp. 159–161 contain is kept. Shared fix: printfix.page_headings now also removes "Page N (upper|lower) — Sūkta N, Rik N" locators (94 in Vol 2).

- 2026-11-29 English review PDF (docs/prompts/pdf/VOL2.md): tools/rv/cleanup_remarks.py 2 all --write: paren 352, ownnote 246 (session 0, twin 0, leaders 0), every removal a row of review/removed_remarks.tsv; open_readings.tsv rewritten (537 marks). Samples of whole-line removals read before writing: only process remarks ("as printed in the source", "Page headers …", "numerals as printed"). Shared print step: page headings with (upper|lower) locators no longer print; front-page slots now also found in old builders (preface headed "Translator's Preface", contents as the heading "Table of Contents").

- 2026-12-01 (English review PDF, build 13): no text of the volume changed. Shared print step: sūkta headings in one form (17), Ṛk section titles (920), word meaning one entry per line (122 blocks), printed English of the edition not printed (172 blocks), sentence joined over a heading (1), contents rows without "The Nth sūkta, beginning", no empty pages (was 15), pdf_check tests empty pages and links. Not done: making-footnotes (F56), gods list (F59), Wikisource fill of the three Sanskrit layers (F60), opening pages (F61).

- 2026-12-05 — tools/rv/normalize_opening.py: 3 lines of the head of the text taken out (invocation repeated by the print step's opening, Sanskrit aṣṭaka/adhyāya lines); list in review/opening_removed.tsv.

- legacy_to_rk.py: 1069 heading lines (page, Ṛk and sūkta headings) of the page-structured file brought to the standard marks (page headings, #### Ṛk N); all old headings in review/legacy_headings.tsv; no other line touched.

### 2026-12-07 second pass, batch e1-127.tsv
| page | old → new | why |
|---|---|---|
| 15 | `धतुं [?] वि` → `धतुं वि` | SECOND-PASS Q2: Kannada p. 15 has purubhujemamedhatuṃ viṣṇāpve in the quotation; mark was the old reader's doubt |
| 15 | `medhatuṃ [?] ` → `medhatuṃ ` | SECOND-PASS Q2: Kannada p. 15 has the same words; IAST twin of the Devanagari edit |
| 83 | `ni. 2-23 [?] |` → `ni. 2-23 |` | SECOND-PASS Q2: Kannada p. 83 prints ni. 2-23 |
| 83 | `(Nirukta 2-23 [?])` → `(Nirukta 2-23)` | SECOND-PASS Q2: Kannada p. 83 prints ni. 2-23 |
| 83 | `(**क्वन्** [?])` → `(**क्वन्**)` | SECOND-PASS Q2: Kannada p. 83 has kvan-mattayāntaḥ in the grammar line |
| 84 | `Ṛ. Saṃ. 6-6[?]-1[?] [?].` → `Ṛ. Saṃ. 6-61-2.` | SECOND-PASS Q1: Kannada p. 84 reads Ṛ. Saṃ. 6-61-2 after the Saraswati quotation |
| 85 | `उ. सू. ४-१९६ [?])` → `उ. सू. ४-६३६)` | SECOND-PASS Q1: Kannada p. 85 reads (Ṛ-dhātu) udake nuṭ ca (u. sū. 4-636); p. 83 Bhāṣya block prints 4-196, page 85 taken as printed |
| 86 | `Part II, page 3 [?])` → `Part II, page 2)` | SECOND-PASS Q1: Kannada p. 86 reads Ṛ. Saṃ. Bhāga II, pēju 2 |
| 86 | `6th, 7th and 10th [?] Ṛks` → `6th, 9th and 10th Ṛks` | SECOND-PASS Q1: Kannada p. 86 reads 5, 6, 9, 10 neya ṛkkugaḷalliyū |
| 91 | `Uṇ. Sū. 3-3[?]8 [?])` → `Uṇ. Sū. 6-308)` | SECOND-PASS Q1: Kannada p. 91 reads u. sū. 6-308 after the list khaṣpa śilpa … |
| 98 | `पा. सू. ६-२-१०२ [?],` → `पा. सू. ६-२-११७,` | SECOND-PASS Q1: Kannada p. 98 reads (pā. sū. 6-2-117) after sormanasī ālomoṣasī |
| 113 | `(Ni. 2-1[?])` → `(Ni. 3-9)` | SECOND-PASS Q1: Kannada p. 113 reads (ni. 3-9) after the twenty-eight wealth-words |
| 114 | `(Ni. 3-8 [?])` → `(Ni. 3-8)` | SECOND-PASS Q2: Kannada p. 114 reads (ni. 3-8) for śarma |

### 2026-12-07 second pass, batch e1-127_2.tsv
| page | old → new | why |
|---|---|---|
| 114 | `Phiṭ-sūtra [number as printed "4-1[?]"])` → `Phiṭ-sūtra 82)` | SECOND-PASS Q1: Kannada p. 114 reads ēvādīnām antaḥ (phi. sū. 82) |
| 133 | `(उ. सू. २-२२५ [?])` → `(उ. सू. २-२२५)` | SECOND-PASS Q2: Kannada p. 133 reads rāteḍaiḥ (u. sū. 2-225) |
| 139 | `(*pratiṣṭutiḥ* [?]), (4)` → `(*pratiṣṭutiḥ*), (4)` | SECOND-PASS Q2: Kannada p. 139 reads (3) pratiṣṭutiḥ |
| 155 | `प्रणेतन [?] गच्छेतां` → `प्रणेतन गच्छतां` | SECOND-PASS Q1: Kannada p. 155 reads saṃtevātaḥ praṇetana gacchatāṃ-samaṅgāniyajatraiḥ (word divided at a line end); Devanagari made with sp_sanskrit.py |
| 155 | `praṇetana [?] gacchetāṃ` → `praṇetana gacchatāṃ` | SECOND-PASS Q1: IAST twin of q67; made with sp_sanskrit.py from Kannada gacchatāṃ |
| 164 | `३-१-३-७ [?];` → `३-१-३-७;` | SECOND-PASS Q2: Kannada p. 164 reads āgamā anudāttāḥ (pā. sū. 3-1-3-7) |
| 166 | `[?]-12-3;` → `2-12-3;` | SECOND-PASS Q1: Kannada p. 166 reads 2-12-3 ; 3-30-22 ; … |
| 168 | `(पा. सू. ६-१-९७; printed "6-1-62" [?])` → `(पा. सू. ६-१-६७)` | SECOND-PASS Q1: Kannada p. 169 (the same quotation) reads atoguṇe (pā. sū. 6-1-67); 6-1-97 and 6-1-62 are not in the Kannada |
| 184 | `(उ. सू. ४-१८८; printed here "14-628" [?])` → `(उ. सू. १४-६२८)` | SECOND-PASS Q1: Kannada p. 185 reads sarvadhātubhyo'sun (u. sū. 14-628); applied as printed, listed in open.tsv |
| 200 | `(फि. सू. ८२ [?];` → `(फि. सू. ८२;` | SECOND-PASS Q2: Kannada p. 200 reads ēvādīnām antaḥ (phi. sū. 82) |
| 202 | `"ata parī[?] gahi"-ending` → `"ataḥ pari jmannā gahi"-ending` | SECOND-PASS Q1: Kannada p. 202 reads atahparijmannāgahi ṛkkinavaregū; made with sp_sanskrit.py |
| 202 | `(Ā. Sū. 6-4 [?]).` → `(Ā. Sū. 6-4).` | SECOND-PASS Q2: Kannada p. 202 reads ā. 6-4 |
| 209 | `(Ni. 2-27 [?])` → `(Ni. 2-27)` | SECOND-PASS Q2: Kannada p. 209 reads (ni. 2-27) |
| 218 | `पा. सू. ८-१-१९; printed "8-1-18" [?])` → `पा. सू. ८-१-१९)` | SECOND-PASS Q1: Kannada p. 218 prints pā. sū. 8-1-19 (āmantritasya); no 8-1-18 in the Kannada |
| 233 | `परि. २३ [?], the first digit unclear)` → `परि. २३)` | SECOND-PASS Q2: Kannada p. 233 reads (pari. 23) |
| 237 | `उ. सू. १-३७** [?] (the last digit unclear)` → `उ. सू. १-३७**` | SECOND-PASS Q2: Kannada p. 237 reads u. sū. 1-37 |
| 240 | `पा. सू. १-१-५२ [?], the last digits unclear)` → `पा. सू. १-१-५३)` | SECOND-PASS Q1: Kannada p. 241 reads alontyasya (pā. sū. 1-1-53) |
| 240 | `उ. सू. १-३७ [?], the last digit unclear)` → `उ. सू. १-३७)` | SECOND-PASS Q2: Kannada p. 242 reads mṛgayyādayaś ca (u. sū. 1-37) |
| 243 | `धा. १९, … [?], the numbers unclear)` → `धा. १९, ६३-६७)` | SECOND-PASS Q1: Kannada p. 243 reads janī jṛṣ … (dhā 19, 63-67) |
| 243 | `(धा. १९-६९ [?])` → `(धा. १९-६९)` | SECOND-PASS Q2: Kannada p. 243 reads dhā. 19-69 |
| 243 | `पा. सू. ३-१-९७ [?], the last digit unclear)` → `पा. सू. ३-१-९७)` | SECOND-PASS Q2: Kannada p. 243 reads ṇyantādaco yat (pā. sū. 3-1-97) |
| 246 | `नि. ७-१ [?] ।` → `नि. ७-१ ।` | SECOND-PASS Q2: Kannada p. 246 reads ni. 7-1 |
| 246 | `ni. 7-1 [?] |` → `ni. 7-1 |` | SECOND-PASS Q2: Kannada p. 246 reads ni. 7-1 |
| 246 | `(Nirukta 7-1 [?])` → `(Nirukta 7-1)` | SECOND-PASS Q2: Kannada p. 246 reads ni. 7-1 |
| 248 | `(printed "५-७-३" [?], the` → `(printed "५-७-३", the` | SECOND-PASS Q2: Kannada p. 248 prose reads (5-7-3); p. 246 block reads 5-3-7 |
| 252 | `पा. सू. ६-१-१८२ [?] ।` → `पा. सू. ६-१-१२२ ।` | SECOND-PASS Q1: Kannada p. 252 reads pā. sū. 6-1-122 |
| 252 | `pā. sū. 6-1-182 [?] |` → `pā. sū. 6-1-122 |` | SECOND-PASS Q1: IAST twin of q96; Kannada p. 252 reads 6-1-122 |
| 257 | `आ. ७-२ [?] ।` → `आ. ७-२ ।` | SECOND-PASS Q2: Kannada p. 257 reads ā. 7-2 |
| 257 | `ā. 7-2 [?] |` → `ā. 7-2 |` | SECOND-PASS Q2: Kannada p. 257 reads ā. 7-2 |
| 257 | `ref. "7-2" [?], the first digit unclear)` → `ref. "7-2")` | SECOND-PASS Q2: Kannada p. 258 reads (ā. sū. 7-2) |
| 257 | `(Ā. Sū. 7-2 [?])` → `(Ā. Sū. 7-2)` | SECOND-PASS Q2: Kannada p. 258 reads (ā. sū. 7-2) |
| 261 | `**7-2-6 [?]** (the first digit unclear)` → `**7-2-6**` | SECOND-PASS Q2: Kannada p. 261 reads maitrāyaṇīya saṃhitā 7-2-6 |
| 261 | `(Ni. 2-23 [?], the numerals unclear)` → `(Ni. 2-23)` | SECOND-PASS Q2: Kannada p. 261 reads (ni. 2-23) |
| 261 | `(उ. सू. २-२४१ [?], the bhāṣya` → `(उ. सू. २-२४१, the bhāṣya` | SECOND-PASS Q2: Kannada p. 262 reads (u. sū. 2-241) |
| 266 | `उ. सू. ४-[?], the printed figures look like "५५८")` → `उ. सू. ४-५५८)` | SECOND-PASS Q1: Kannada p. 266 reads (u. sū. 4-558) |
| 266 | `उ. सू. ५-[?], the figures unclear)` → `उ. सू. ५-७२२)` | SECOND-PASS Q1: Kannada p. 267 reads (u. sū. 5-722) |
| 271 | `उ. सू. ४-६७ [?])` → `उ. सू. ४-६२८)` | SECOND-PASS Q1: Kannada p. 271 reads (u. sū. 4-628) |
| 271 | `उ. सू. ४-६८ [?])` → `उ. सू. ४-६-७२)` | SECOND-PASS Q1: Kannada p. 271 reads (u. sū. 4-6-72); applied as printed, listed in open.tsv |
| 271 | `उ. सू. ४-५०३ as printed [?])` → `उ. सू. ४-५०५)` | SECOND-PASS Q1: Kannada p. 272 reads (u. sū. 4-505) |
| 274 | `"Ni. 3-9" as printed [?];` → `"Ni. 3-9" as printed;` | SECOND-PASS Q2: Kannada p. 273 reads ni. 3-9 |
| 274 | `फि. सू. ५९ [?])` → `फि. सू. ५९)` | SECOND-PASS Q2: Kannada p. 275 reads (phi. sū. 59) |
| 276 | `उ. सू. ३-१५२ [?])` → `उ. सू. ३-१५२)` | SECOND-PASS Q2: Kannada p. 276 Bhāṣya block reads u. sū. 3-152 |
| 277 | `उ. सू. ३-४०२ [?];` → `उ. सू. ३-४०२;` | SECOND-PASS Q2: Kannada p. 277 reads (u. sū. 3-402) |
| 279 | `उ. सू. २-१७० [?];` → `उ. सू. २-१७०;` | SECOND-PASS Q2: Kannada p. 279 reads (u. sū. 2-170) |
| 281 | `(Ni. 2-21 [?], the first digit unclear)` → `(Ni. 2-21)` | SECOND-PASS Q2: Kannada p. 281 reads (ni. 2-21) |
| 284 | `ऋ. सं. ८-६४-६ [?])` → `ऋ. सं. ८-७५-६)` | SECOND-PASS Q1: Kannada p. 284 reads ṛ. saṃ. 8-75-6 (vṛṣṇe codasva suṣṭutiṃ) |
| 287 | `उ. सू. १-१४२ [?], the figures unclear)` → `उ. सू. १-१३७)` | SECOND-PASS Q1: Kannada p. 287 reads artistusu (u. sū. 1-137) |
| 288 | `ऋ. सं. ८-६४-६ [?], the middle figures unclear)` → `ऋ. सं. ८-७५-६)` | SECOND-PASS Q1: Kannada p. 288 reads (ṛ. saṃ. 8-75-6) |
| 293 | `उ. सू. १-१५४ [?], the last digit unclear;` → `उ. सू. १-१५४;` | SECOND-PASS Q2: Kannada p. 293 reads (u. sū. 1-154) |
| 293 | `उ. सू. ४-६९१ [?];` → `उ. सू. ४-६३१;` | SECOND-PASS Q1: Kannada p. 294 reads (u. sū. 4-631) |
| 296 | `(Ni. "3-7" as read [?], the digits small)` → `(Ni. 3-7)` | SECOND-PASS Q2: Kannada p. 296 reads (ni. 3-7) |
| 305 | `उ. सू. ४-५४७ [?];` → `उ. सू. ४-५४७;` | SECOND-PASS Q2: Kannada p. 305 reads (u. sū. 4-547) |
| 316 | `उ. सू. २-१२[?], the last digit unclear;` → `उ. सू. २-१८३;` | SECOND-PASS Q1: Kannada p. 316 reads (u. sū. 2-183) |
| 316 | `उ. सू. २-३३[?])` → `उ. सू. २-२५१)` | SECOND-PASS Q1: Kannada p. 317 reads (u. sū. 2-251) |
| 316 | `उ. सू. १-१३६[?], the figures unclear;` → `उ. सू. १-१३६;` | SECOND-PASS Q2: Kannada p. 317 prints (u. sū. 1.1-36): the digits 1-136 agree with the English, separators as the English has them |
| 322 | `(Ni. "2-24" as read [?])` → `(Ni. 2-24)` | SECOND-PASS Q2: Kannada p. 322 reads (ni. 2-24) |
| 322 | `(Ni. "3-9" as read [?])` → `(Ni. 3-9)` | SECOND-PASS Q2: Kannada p. 322 reads (ni. 3-9) |

### 2026-12-07 second pass, batch e1-127_3.tsv
| page | old → new | why |
|---|---|---|
| 240 | `पा. सू. ८-३-५९ [?], the print is blurred here)` → `पा. सू. ८-५-५१)` | SECOND-PASS Q1: Kannada p. 241 reads ādeśapratyayayoḥ (pā. sū. 8-5-51) at abibhyuṣā; applied as printed, listed in open.tsv |

### 2026-12-07 second pass, batch e128-254.tsv
| page | old → new | why |
|---|---|---|
| 323 | `४-५५८ [?]` → `३-५५७` | SECOND-PASS Q1: Kannada p. 323 reads the form put here [q128] |
| 330 | `"१-११-३८" as printed [?]` → `"१-११-२८"` | SECOND-PASS Q1: Kannada p. 330 reads the form put here [q129] |
| 332 | `8-92-2[?], the last digit unclear` → `8-92-28` | SECOND-PASS Q1: Kannada p. 332 reads the form put here [q130] |
| 341 | `१-१४२ [?], the figures unclear` → `१-१३७` | SECOND-PASS Q1: Kannada p. 341 reads the form put here [q131] |
| 341 | `सू. २-१६४ [?]; the Bhāṣ` → `सू. २-१६४; the Bhāṣ` | SECOND-PASS Q2: Kannada p. 341 agrees with the English; only the mark removed [q132] |
| 344 | `"3-9" as printed [?]); so` → `"3-9"); so` | SECOND-PASS Q1: Kannada p. 344 reads the form put here [q133] |
| 344 | `"3-9" as printed [?]).` → `"3-9").` | SECOND-PASS Q1: Kannada p. 344 reads the form put here [q134] |
| 345 | `सू. ४-६४५ [?]; the Bhāṣ` → `सू. ४-६४५; the Bhāṣ` | SECOND-PASS Q2: Kannada p. 345 agrees with the English; only the mark removed [q135] |
| 346 | `सू. १-१४९ [?], the root` → `सू. १-१४९, the root` | SECOND-PASS Q2: Kannada p. 346 agrees with the English; only the mark removed [q136] |
| 346 | `सू. ४-६३१ [?]) — after ` → `सू. ४-६३१) — after ` | SECOND-PASS Q2: Kannada p. 346 agrees with the English; only the mark removed [q137] |
| 354 | `ṃ. 1-27-9 [?]; 2-31-3; ` → `ṃ. 1-27-9; 2-31-3; ` | SECOND-PASS Q2: Kannada p. 354 agrees with the English; only the mark removed [q138] |
| 358 | `३-४०६ [?]` → `३-४०३` | SECOND-PASS Q1: Kannada p. 358 reads the form put here [q139] |
| 358 | `३-४०५ [?]` → `३-४०२` | SECOND-PASS Q1: Kannada p. 358 reads the form put here [q140] |
| 358 | `४-४९८ [?], the figures unclear` → `९-४९७` | SECOND-PASS Q1: Kannada p. 358 reads the form put here [q141] |
| 360 | `सू. ४-६२८ [?]; the Bhāṣ` → `सू. ४-६२८; the Bhāṣ` | SECOND-PASS Q2: Kannada p. 360 agrees with the English; only the mark removed [q142] |
| 360 | `३-३२८ [?]` → `३-३७८` | SECOND-PASS Q1: Kannada p. 360 reads the form put here [q143] |
| 379 | `ū. 2-2-42 [?], as print` → `ū. 2-2-42, as print` | SECOND-PASS Q2: Kannada p. 379 agrees with the English; only the mark removed [q145] |
| 411 | `2-170 [?] as printed, the second digit 7 or 2)` → `2-170)` | SECOND-PASS Q1: Kannada p. 411 reads the form put here [q147] |
| 425 | `3-21 [?] as printed; the second digit could be 2 or 7)` → `3-21)` | SECOND-PASS Q1: Kannada p. 425 reads the form put here [q153] |
| 432 | `(printed "8-1-2" [?], i.e. 8-1-72)` → `(8-1-7)` | SECOND-PASS Q1: Kannada p. 432 reads the form put here [q155] |
| 432 | `(printed "6-3-132" [?], i.e. 6-3-137)` → `(6-3-137)` | SECOND-PASS Q1: Kannada p. 432 reads the form put here [q156] |
| 433 | `6-1-97 [?], last digit unclear` → `6-1-98` | SECOND-PASS Q1: Kannada p. 433 reads the form put here [q157] |
| 433 | `56 [?], first digit unclear` → `56` | SECOND-PASS Q2: Kannada p. 433 reads the form put here [q158] |
| 433 | `92 [?], second digit 2 or 7` → `92` | SECOND-PASS Q2: Kannada p. 433 reads the form put here [q159] |
| 437 | `"Ṛ. Saṃ. 1-3-9" as printed [?]` → `"Ṛ. Saṃ. 1-3-9"` | SECOND-PASS Q2: Kannada p. 437 reads the form put here [q160] |
| 437 | `3-4-79 [?], printed digits unclear` → `3-4-97` | SECOND-PASS Q1: Kannada p. 437 reads the form put here [q161] |
| 442 | `2-283 [?] as printed)` → `2-275)` | SECOND-PASS Q1: Kannada p. 442 reads the form put here [q162] |
| 446 | `4-638 [?])` → `4-628)` | SECOND-PASS Q1: Kannada p. 446 reads the form put here [q163] |
| 448 | `पश्यते [?]` → `पठ्यते` | SECOND-PASS Q1: Kannada p. 448 reads the form put here [q164] |
| 448 | `। आ. ७-१२ [?] । इति ॥` → `। आ. ७-१२ । इति ॥` | SECOND-PASS Q2: Kannada p. 448 agrees with the English; only the mark removed [q165] |
| 448 | `paśyate [?] pra vo` → `paṭhyate pra vo` | SECOND-PASS Q1: Kannada p. 448 reads the form put here [q166] |
| 448 | `| ā. 7-12 [?] | iti ||*` → `| ā. 7-12 | iti ||*` | SECOND-PASS Q2: Kannada p. 448 agrees with the English; only the mark removed [q167] |
| 448 | `yana 7-12 [?])." *(The ` → `yana 7-12)." *(The ` | SECOND-PASS Q2: Kannada p. 448 agrees with the English; only the mark removed [q169] |
| 451 | `4-638 [?])` → `4-628)` | SECOND-PASS Q1: Kannada p. 451 reads the form put here [q170] |
| 463 | `. "4-578" [?]; the bhāṣ` → `. "4-578"; the bhāṣ` | SECOND-PASS Q2: Kannada p. 463 agrees with the English; only the mark removed [q178] |
| 464 | `कस्माददुपदेशादुत्तरस्य [?]` → `तस्माददुपदेशादुत्तरस्य` | SECOND-PASS Q1: Kannada p. 464 reads the form put here [q181] |
| 464 | `kasmādadupadeśāduttarasya [?]` → `tasmādadupadeśāduttarasya` | SECOND-PASS Q1: Kannada p. 464 reads the form put here [q183] |
| 466 | `2; 8-14-7 [?]; 8-24-30;` → `2; 8-14-7; 8-24-30;` | SECOND-PASS Q2: Kannada p. 466 agrees with the English; only the mark removed [q185] |
| 473 | `Sū. "1-9" [?]): after *` → `Sū. "1-9"): after *` | SECOND-PASS Q2: Kannada p. 473 agrees with the English; only the mark removed [q187] |
| 474 | `6-1-182 [?])` → `6-1-122)` | SECOND-PASS Q1: Kannada p. 474 reads the form put here [q188] |
| 476 | `i. "7-27" [?]) — thus p` → `i. "7-27") — thus p` | SECOND-PASS Q2: Kannada p. 476 agrees with the English; only the mark removed [q189] |
| 477 | `. "12-17" [?]) — he exp` → `. "12-17") — he exp` | SECOND-PASS Q2: Kannada p. 477 agrees with the English; only the mark removed [q190] |
| 477 | `i. "6-20" [?]).` → `i. "6-20").` | SECOND-PASS Q2: Kannada p. 477 agrees with the English; only the mark removed [q193] |
| 478 | `6-62-3 [?])` → `6-37-3)` | SECOND-PASS Q1: Kannada p. 478 reads the form put here [q194] |
| 478 | `. "4-549" [?]): after *` → `. "4-549"): after *` | SECOND-PASS Q2: Kannada p. 478 agrees with the English; only the mark removed [q195] |
| 478 | `. "3-292" [?]): after *` → `. "3-292"): after *` | SECOND-PASS Q2: Kannada p. 478 agrees with the English; only the mark removed [q196] |
| 481 | `"1-138" [?])` → `"1-137")` | SECOND-PASS Q1: Kannada p. 481 reads the form put here [q197] |
| 481 | `-sū. "59" [?]) the firs` → `-sū. "59") the firs` | SECOND-PASS Q2: Kannada p. 481 agrees with the English; only the mark removed [q198] |
| 485 | `d 5-5-6-1 [?]; Tai. Brā` → `d 5-5-6-1; Tai. Brā` | SECOND-PASS Q2: Kannada p. 485 agrees with the English; only the mark removed [q199] |
| 486 | `d "2-3-9" [?]); so *ved` → `d "2-3-9"); so *ved` | SECOND-PASS Q2: Kannada p. 486 agrees with the English; only the mark removed [q200] |
| 490 | `"3-4-79" [?])` → `"3-4-97")` | SECOND-PASS Q1: Kannada p. 490 reads the form put here [q201] |
| 497 | `ibhā. 35" [?]), so it d` → `ibhā. 35"), so it d` | SECOND-PASS Q2: Kannada p. 497 agrees with the English; only the mark removed [q202] |
| 497 | `. "2-266" [?]; the bhāṣ` → `. "2-266"; the bhāṣ` | SECOND-PASS Q2: Kannada p. 497 agrees with the English; only the mark removed [q203] |
| 504 | `6-1-1 [?];` → `7-1-1;` | SECOND-PASS Q1: Kannada p. 504 reads the form put here [q204] |
| 506 | `"2-215" [?];` → `"2-218";` | SECOND-PASS Q1: Kannada p. 506 reads the form put here [q205] |
| 511 | `. "2-265" [?]; the bhāṣ` → `. "2-265"; the bhāṣ` | SECOND-PASS Q2: Kannada p. 511 agrees with the English; only the mark removed [q206] |
| 512 | `आह्वाने चाप [?]` → `आह्वानेच्छा` | SECOND-PASS Q1: Kannada p. 512 reads the form put here [q207] |
| 512 | `āhvāne cāpa [?]` → `āhvānecchā` | SECOND-PASS Q1: Kannada p. 512 reads the form put here [q208] |
| 517 | `"7-4-69" [?]` → `"7-469"` | SECOND-PASS Q1: Kannada p. 517 reads the form put here [q209] |
| 521 | `ibhā. 96" [?]) a rule p` → `ibhā. 96") a rule p` | SECOND-PASS Q2: Kannada p. 521 agrees with the English; only the mark removed [q210] |
| 522 | ` "6-3-45" [?] [sic]; th` → ` "6-3-45" [sic]; th` | SECOND-PASS Q2: Kannada p. 522 agrees with the English; only the mark removed [q211] |
| 530 | ` "2-1-52" [?]), "karmad` → ` "2-1-52"), "karmad` | SECOND-PASS Q2: Kannada p. 530 agrees with the English; only the mark removed [q214] |
| 541 | `ित्यादेशः [?] । तस्य रु` → `ित्यादेशः । तस्य रु` | SECOND-PASS Q2: Kannada p. 541 agrees with the English; only the mark removed [q216] |
| 541 | `ityādeśaḥ [?] | tasya r` → `ityādeśaḥ | tasya r` | SECOND-PASS Q2: Kannada p. 541 agrees with the English; only the mark removed [q217] |
| 544 | `. "2-159" [?]; the bhāṣ` → `. "2-159"; the bhāṣ` | SECOND-PASS Q2: Kannada p. 544 agrees with the English; only the mark removed [q219] |
| 544 | `"6-4-32" [?]` → `"6-4-37"` | SECOND-PASS Q1: Kannada p. 544 reads the form put here [q220] |
| 544 | `"6-7-193" [?] [sic]` → `"6-1-193" [sic]` | SECOND-PASS Q1: Kannada p. 544 reads the form put here [q221] |
| 560 | `st member [?]; in the S` → `st member; in the S` | SECOND-PASS Q2: Kannada p. 560 agrees with the English; only the mark removed [q222] |
| 561 | `"10-110-7" [?]` → `"18-110-7"` | SECOND-PASS Q1: Kannada p. 561 reads the form put here [q223] |
| 562 | `. "7-2-7" [?] they are ` → `. "7-2-7" they are ` | SECOND-PASS Q2: Kannada p. 562 agrees with the English; only the mark removed [q224] |
| 562 | `"10-70-7" [?] *purohita` → `"10-70-7" *purohita` | SECOND-PASS Q2: Kannada p. 562 agrees with the English; only the mark removed [q225] |
| 563 | `"8-3-5?" [?]` → `"8-3-51"` | SECOND-PASS Q1: Kannada p. 563 reads the form put here [q226] |
| 564 | `६-१-१०४ [?]` → `६-१-१०५` | SECOND-PASS Q1: Kannada p. 564 reads the form put here [q227] |
| 564 | `pā. sū. 6-1-104 [?]` → `pā. sū. 6-1-105` | SECOND-PASS Q1: Kannada p. 564 reads the form put here [q228] |
| 564 | `"6-1-104" [?]` → `"6-1-105"` | SECOND-PASS Q1: Kannada p. 564 reads the form put here [q229] |
| 565 | `च सकर्माण [?] आसीदन्तु ` → `च सकर्माण आसीदन्तु ` | SECOND-PASS Q2: Kannada p. 565 agrees with the English; only the mark removed [q230] |
| 565 | `sakarmāṇa [?] āsīdantu ` → `sakarmāṇa āsīdantu ` | SECOND-PASS Q2: Kannada p. 565 agrees with the English; only the mark removed [q231] |
| 566 | `s "74–75" [?].)` → `s "74–75".)` | SECOND-PASS Q2: Kannada p. 566 agrees with the English; only the mark removed [q232] |
| 567 | ` "2-4-82" [?]): Bhāguri` → ` "2-4-82"): Bhāguri` | SECOND-PASS Q2: Kannada p. 567 agrees with the English; only the mark removed [q233] |
| 567 | `. "4-628" [?]), *guṇa*,` → `. "4-628"), *guṇa*,` | SECOND-PASS Q2: Kannada p. 567 agrees with the English; only the mark removed [q234] |
| 567 | ` "6-3-45" [?]); *matup*` → ` "6-3-45"); *matup*` | SECOND-PASS Q2: Kannada p. 567 agrees with the English; only the mark removed [q235] |
| 568 | `"7-1-166" [?]), making ` → `"7-1-166"), making ` | SECOND-PASS Q2: Kannada p. 568 agrees with the English; only the mark removed [q236] |
| 568 | `"6-?-104" [?]` → `"6-1-105"` | SECOND-PASS Q1: Kannada p. 568 reads the form put here [q237] |
| 568 | `. "4-628" [?]), *guṇa*,` → `. "4-628"), *guṇa*,` | SECOND-PASS Q2: Kannada p. 568 agrees with the English; only the mark removed [q238] |
| 569 | `. "2-266" [?]); *laghūp` → `. "2-266"); *laghūp` | SECOND-PASS Q2: Kannada p. 569 agrees with the English; only the mark removed [q239] |
| 569 | `-3-108-9" [?]); "na vid` → `-3-108-9"); "na vid` | SECOND-PASS Q2: Kannada p. 569 agrees with the English; only the mark removed [q240] |
| 570 | `. ४-४-११७ [?] । इति घच्` → `. ४-४-११७ । इति घच्` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q241] |
| 570 | `. ६-१-८-५ [?] । इति श्र` → `. ६-१-८-५ । इति श्र` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q243] |
| 570 | `सू. १-१३८ [?] । प्रत्यय` → `सू. १-१३८ । प्रत्यय` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q244] |
| 570 | `. 4-4-117 [?] | iti gha` → `. 4-4-117 | iti gha` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q245] |
| 570 | `yudāttatvā[?]dghacaścit` → `yudāttatvādghacaścit` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q246] |
| 570 | `. 6-1-8-5 [?] | iti śru` → `. 6-1-8-5 | iti śru` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q247] |
| 570 | `sū. 1-138 [?] | pratyay` → `sū. 1-138 | pratyay` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q248] |
| 570 | `"4-4-117" [?]), *iya* f` → `"4-4-117"), *iya* f` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q249] |
| 570 | `"6-1-8-5" [?]; *asmākam` → `"6-1-8-5"; *asmākam` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q250] |
| 570 | `. "1-138" [?]), *ākam* ` → `. "1-138"), *ākam* ` | SECOND-PASS Q2: Kannada p. 570 agrees with the English; only the mark removed [q251] |
| 571 | `"6-1-8-5" [?]; "Tvaṣṭṛ ` → `"6-1-8-5"; "Tvaṣṭṛ ` | SECOND-PASS Q2: Kannada p. 571 agrees with the English; only the mark removed [q252] |
| 572 | `"4-4-117" [?]) with *ag` → `"4-4-117") with *ag` | SECOND-PASS Q2: Kannada p. 572 agrees with the English; only the mark removed [q253] |
| 574 | `"6-1-8-5" [?]) shows th` → `"6-1-8-5") shows th` | SECOND-PASS Q2: Kannada p. 574 agrees with the English; only the mark removed [q254] |

### 2026-12-07 second pass, batch e128-254_2.tsv
| page | old → new | why |
|---|---|---|
| 570 | `pratyayādyudāttatvādghacaścittvād` → `pratyayādyudāttatvā[?]dghacaścittvād` | SECOND-PASS Q2: reverted: the Devanagari twin (q242) cannot be applied because the Kannada has non-words there (patyaya, tattā, dvacaś); twin edits go together or not at all [q |

### 2026-12-07 second pass, batch e255-381.tsv
| page | old → new | why |
|---|---|---|
| 574 | `"1-136" [?]` → `"1-136"` | SECOND-PASS Q2: Kannada p. 574 agrees with the English; only the mark removed [q255] |
| 575 | `"38" [?]` → `"38"` | SECOND-PASS Q2: Kannada p. 575 agrees with the English; only the mark removed [q256] |
| 577 | `"10-70-10" [?]` → `"10-70-10"` | SECOND-PASS Q2: Kannada p. 577 agrees with the English; only the mark removed [q257] |
| 578 | `"2-266" [?]` → `"2-266"` | SECOND-PASS Q2: Kannada p. 578 agrees with the English; only the mark removed [q258] |
| 583 | `आ. ८-९१ [?]` → `आ. ८-९१` | SECOND-PASS Q2: Kannada p. 583 agrees with the English; only the mark removed [q259] |
| 583 | `ā. 8-91 [?]` → `ā. 8-91` | SECOND-PASS Q2: Kannada p. 583 agrees with the English; only the mark removed [q260] |
| 583 | `"8-91" [?]` → `"8-91"` | SECOND-PASS Q2: Kannada p. 583 agrees with the English; only the mark removed [q261] |
| 598 | `"3-73" [?]` → `"3-353"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q262] |
| 599 | `"1-81" [?]` → `"1-81"` | SECOND-PASS Q2: Kannada p. 599 agrees with the English; only the mark removed [q263] |
| 601 | `"25" [?]` → `"28"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q264] |
| 601 | `"677" [?]` → `"677"` | SECOND-PASS Q2: Kannada p. 601 agrees with the English; only the mark removed [q265] |
| 602 | `"7-4-2?" [?]` → `"7-8-2"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q266] |
| 602 | `"12" [?]` → `"12"` | SECOND-PASS Q2: Kannada p. 602 agrees with the English; only the mark removed [q267] |
| 606 | `"4-51" [?]` → `"4-491"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q268] |
| 609 | `"3-385" [?]` → `"3-385"` | SECOND-PASS Q2: Kannada p. 609 agrees with the English; only the mark removed [q269] |
| 610 | `"7-3-37" [?]` → `"7-3-37"` | SECOND-PASS Q2: Kannada p. 610 agrees with the English; only the mark removed [q270] |
| 610 | `"83" [?]` → `"93"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q271] |
| 612 | `"3-1-124" [?]` → `"3-1-124"` | SECOND-PASS Q2: Kannada p. 612 agrees with the English; only the mark removed [q272] |
| 612 | `"6-1-185" [?]` → `"6-1-185"` | SECOND-PASS Q2: Kannada p. 612 agrees with the English; only the mark removed [q273] |
| 619 | `उ. सू. २-१२२ [?]` → `उ. सू. २-१२२` | SECOND-PASS Q2: Kannada p. 619 agrees with the English; only the mark removed [q274] |
| 619 | `u. sū. 2-122 [?]` → `u. sū. 2-122` | SECOND-PASS Q2: Kannada p. 619 agrees with the English; only the mark removed [q275] |
| 620 | `"2-122" [?]` → `"2-122"` | SECOND-PASS Q2: Kannada p. 620 agrees with the English; only the mark removed [q276] |
| 621 | `"2-2-64" [?]` → `"2-2-64"` | SECOND-PASS Q2: Kannada p. 621 agrees with the English; only the mark removed [q277] |
| 621 | `"2-128" [?]` → `"2-278"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q278] |
| 625 | `"4-473" [?]` → `"4-513"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q279] |
| 625 | `"2-159" [?]` → `"2-159"` | SECOND-PASS Q2: Kannada p. 625 agrees with the English; only the mark removed [q280] |
| 625 | `"1-96" [?]` → `"1-96"` | SECOND-PASS Q2: Kannada p. 625 agrees with the English; only the mark removed [q281] |
| 625 | `"1-97" [?]` → `"1-87"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q282] |
| 628 | `ऋ. सं. १-१४-४ [?]` → `ऋ. सं. १-१४-४` | SECOND-PASS Q2: Kannada p. 628 agrees with the English; only the mark removed [q283] |
| 628 | `ṛ. saṃ. 1-14-4 [?]` → `ṛ. saṃ. 1-14-4` | SECOND-PASS Q2: Kannada p. 628 agrees with the English; only the mark removed [q284] |
| 628 | `"1-14-4" [?]` → `"1-14-4"` | SECOND-PASS Q2: Kannada p. 628 agrees with the English; only the mark removed [q285] |
| 634 | `"7-1-25" [?]` → `"7-1-28"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q286] |
| 641 | `"4-491" [?]` → `"4-491"` | SECOND-PASS Q2: Kannada p. 641 agrees with the English; only the mark removed [q289] |
| 644 | `"4-628" [?]` → `"4-628"` | SECOND-PASS Q2: Kannada p. 644 agrees with the English; only the mark removed [q290] |
| 646 | `"8-2-77" [?]` → `"8-2-77"` | SECOND-PASS Q2: Kannada p. 646 agrees with the English; only the mark removed [q291] |
| 648 | `7-46-4 [?]` → `7-46-4` | SECOND-PASS Q2: Kannada p. 648 agrees with the English; only the mark removed [q292] |
| 648 | `3-56-8 [?]` → `3-56-8` | SECOND-PASS Q2: Kannada p. 648 agrees with the English; only the mark removed [q293] |
| 650 | `paribhāṣā 96 [?]` → `paribhāṣā 49` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q294] |
| 650 | `उ. सू. २-५० [?]` → `उ. सू. २-५०` | SECOND-PASS Q2: Kannada p. 650 agrees with the English; only the mark removed [q295] |
| 650 | `u. sū. 2-50 [?]` → `u. sū. 2-50` | SECOND-PASS Q2: Kannada p. 650 agrees with the English; only the mark removed [q296] |
| 651 | `"2-50" [?]` → `"2-50"` | SECOND-PASS Q2: Kannada p. 651 agrees with the English; only the mark removed [q297] |
| 658 | `"1-10" [?]` → `"1-10"` | SECOND-PASS Q2: Kannada p. 658 agrees with the English; only the mark removed [q301] |
| 662 | `"6-1-6" [?]` → `"6-1-16"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q302] |
| 662 | `"6-1-5" [?]` → `"6-1-5"` | SECOND-PASS Q2: Kannada p. 662 agrees with the English; only the mark removed [q303] |
| 669 | `"93-1" [?]), when an` → `"93-1"), when an` | SECOND-PASS Q2: Kannada p. 669 agrees with the English; only the mark removed [q304] |
| 669 | `"93-1" [?]) the *guṇa*` → `"93-1") the *guṇa*` | SECOND-PASS Q2: Kannada p. 669 agrees with the English; only the mark removed [q305] |
| 670 | `"4-660" [?]` → `"4-660"` | SECOND-PASS Q2: Kannada p. 670 agrees with the English; only the mark removed [q306] |
| 670 | `"4-666" [?]` → `"4-666"` | SECOND-PASS Q2: Kannada p. 670 agrees with the English; only the mark removed [q307] |
| 674 | `"6-4-45" [?]` → `"6-4-45"` | SECOND-PASS Q2: Kannada p. 674 agrees with the English; only the mark removed [q308] |
| 678 | `"4-552" [?]` → `"4-557"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q309] |
| 679 | `"4-628" [?]` → `"4-628"` | SECOND-PASS Q2: Kannada p. 679 agrees with the English; only the mark removed [q310] |
| 679 | `"2-4-54-9" [?]` → `"2-4-54-19"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q311] |
| 679 | `"2-173" [?]` → `"2-182"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q312] |
| 681 | `"3-296" [?]` → `"3-256"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q313] |
| 682 | `"4-5-552" [?]` → `"4-5-557"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q314] |
| 689 | `"5-2-11" [?]` → `"5-7-11"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q315] |
| 690 | `सप्तम्याः [?] सुपां` → `सप्तम्याः सुपां` | SECOND-PASS Q2: Kannada p. 690 agrees with the English; only the mark removed [q316] |
| 690 | `saptamyāḥ [?] supāṃ` → `saptamyāḥ supāṃ` | SECOND-PASS Q2: Kannada p. 690 agrees with the English; only the mark removed [q317] |
| 692 | `[as read; for 2-3-2] [?]` → `[as read; for 2-3-2]` | SECOND-PASS Q2: Kannada p. 692 agrees with the English; only the mark removed [q318] |
| 694 | `"1-13[?]" [?]` → `"1-137"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q319,q320] |
| 694 | `"8-2-6[?]" [?]` → `"8-2-69"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q321,q322] |
| 694 | `"2-[?]" [?]` → `"2-266"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q323,q324] |
| 694 | `"8-3-5[?]" [?]` → `"8-3-51"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q325,q326] |
| 695 | `"4-[?]" [?]` → `"4-628"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q327,q328] |
| 702 | `[as read; for 6-2-139] [?]` → `[as read; for 6-2-139]` | SECOND-PASS Q2: Kannada p. 702 agrees with the English; only the mark removed [q329] |
| 709 | `समो[?] मो` → `समो मो` | SECOND-PASS Q2: Kannada p. 709 agrees with the English; only the mark removed [q330] |
| 709 | `samo[?] mo` → `samo mo` | SECOND-PASS Q2: Kannada p. 709 agrees with the English; only the mark removed [q331] |
| 712 | `"4-628" [?]` → `"4-628"` | SECOND-PASS Q2: Kannada p. 712 agrees with the English; only the mark removed [q332] |
| 717 | `"2-26" [?]` → `"2-26"` | SECOND-PASS Q2: Kannada p. 717 agrees with the English; only the mark removed [q336] |
| 721 | `"3-1-26" [?]` → `"2-1-26"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q337] |
| 724 | `3-77 [?]` → `3-77` | SECOND-PASS Q2: Kannada p. 724 agrees with the English; only the mark removed [q338] |
| 726 | `"12-27" [?]` → `"12-27"` | SECOND-PASS Q2: Kannada p. 726 agrees with the English; only the mark removed [q340] |
| 726 | `"3-362" [?]` → `"3-357"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q341] |
| 729 | `"3-53" [?]` → `"3-33"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q342] |
| 730 | `"1-77" [?]` → `"1-77"` | SECOND-PASS Q2: Kannada p. 730 agrees with the English; only the mark removed [q343] |
| 733 | `"4-628" [?]` → `"4-628"` | SECOND-PASS Q2: Kannada p. 733 agrees with the English; only the mark removed [q344] |
| 735 | `"4-83" [?]` → `"4-82"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q345] |
| 735 | `"1-3-7" [?]` → `"1-3-7"` | SECOND-PASS Q2: Kannada p. 735 agrees with the English; only the mark removed [q346] |
| 738 | `"114" [?]` → `"115"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q347] |
| 738 | `"4-628" [?]` → `"4-628"` | SECOND-PASS Q2: Kannada p. 738 agrees with the English; only the mark removed [q348] |
| 746 | `"4-83" [?]` → `"4-82"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q349] |
| 758 | `"2-2-1-5" [?]` → `"2-2-1-5"` | SECOND-PASS Q2: Kannada p. 758 agrees with the English; only the mark removed [q350] |
| 759 | `"1-153" [?]` → `"1-152"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q351] |
| 760 | `4-79 [?]` → `4-79` | SECOND-PASS Q2: Kannada p. 760 agrees with the English; only the mark removed [q353] |
| 760 | `3-86 [?]` → `3-86` | SECOND-PASS Q2: Kannada p. 760 agrees with the English; only the mark removed [q354] |
| 761 | `"4-5[?]" [?]` → `"4-519"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q355,q356] |
| 762 | `"1-2-5" [?]` → `"1-2-5"` | SECOND-PASS Q2: Kannada p. 762 agrees with the English; only the mark removed [q357] |
| 764 | `"3-366" [?]` → `"3-366"` | SECOND-PASS Q2: Kannada p. 764 agrees with the English; only the mark removed [q358] |
| 768 | `"1-7" [?]` → `"1-7"` | SECOND-PASS Q2: Kannada p. 768 agrees with the English; only the mark removed [q359] |
| 769 | `"2-208" [?]` → `"2-208"` | SECOND-PASS Q2: Kannada p. 769 agrees with the English; only the mark removed [q360] |
| 772 | `"4-57" [?]` → `"4-497"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q361] |
| 773 | `"4-139" [?]` → `"4-579"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q362] |
| 773 | `"4-138" [?]` → `"4-578"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q363] |
| 776 | `4-167 [?]` → `4-167` | SECOND-PASS Q2: Kannada p. 776 agrees with the English; only the mark removed [q366] |
| 777 | `"4-11" [?]` → `"4-11"` | SECOND-PASS Q2: Kannada p. 777 agrees with the English; only the mark removed [q367] |
| 777 | `(Ni. [?])` → `(Ni. "2-23")` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q368] |
| 778 | `"4-602" [?]` → `"4-607"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q369] |
| 786 | `"2-166" [?]` → `"2-166"` | SECOND-PASS Q2: Kannada p. 786 agrees with the English; only the mark removed [q370] |
| 787 | `1-78 [?]` → `1-78` | SECOND-PASS Q2: Kannada p. 787 agrees with the English; only the mark removed [q371] |
| 787 | `"3-2" [?]` → `"3-2"` | SECOND-PASS Q2: Kannada p. 787 agrees with the English; only the mark removed [q372] |
| 787 | `"3-13" [?]` → `"3-13"` | SECOND-PASS Q2: Kannada p. 787 agrees with the English; only the mark removed [q373] |
| 788 | `"2-241" [?]` → `"2-242"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q374] |
| 788 | `(U. Sū. "1-77" [?])` → `(U. Sū. "1-77")` | SECOND-PASS Q2: Kannada p. 788 agrees with the English; only the mark removed [q375] |
| 790 | `"2-26" [?]` → `"2-26"` | SECOND-PASS Q2: Kannada p. 790 agrees with the English; only the mark removed [q376] |
| 793 | `"384" [?]` → `"384"` | SECOND-PASS Q2: Kannada p. 793 agrees with the English; only the mark removed [q377] |
| 795 | `"4-631" [?]` → `"4-6-31"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q378] |
| 797 | `"2-170" [?]` → `"2-170"` | SECOND-PASS Q2: Kannada p. 797 agrees with the English; only the mark removed [q379] |
| 797 | `"4-640" [?]` → `"4-640"` | SECOND-PASS Q2: Kannada p. 797 agrees with the English; only the mark removed [q380] |
| 805 | `"2-170" [?]` → `"2-160"` | SECOND-PASS Q1: Kannada reads the form put here (neighbouring page searched) [q381] |

### 2026-12-07 second pass, batch e255-381_2.tsv
| page | old → new | why |
|---|---|---|
| 654 | `"2-50" [?]` → `"2-208"` | SECOND-PASS Q1: Kannada p. 654 reads 2-208 [q300] |
- Vol 2 line 5361: label '॥ Anuvāda (Kannada rendering of the above) ॥' set to the form of the other Anuvāda labels; no other word touched (Dec 7 2026).
- 2026-12-09: tools/rv/kn_sukta_heads.py: 17 Sūkta headings placed before the Sāyaṇa introduction of their sūkta (A3/N9), Preface ended at printed p. 1 (Maṇḍala heading: added); only heading and blank lines changed.
- 2026-12-09: tools/rv/en_headings_missing.py: 0 Sūkta headings added before the title block of their sūkta, 0 headings completed with the Maṇḍala, Maṇḍala heading added (heading lines only; no other text changed).
