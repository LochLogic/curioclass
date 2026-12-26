STATUS: PASS
Line: section english-language-arts-grade-5 2.1

I read the section plan u02-1.md in full, all 13 non-day pieces (opener, family, record, forest-feeding-links, forest-layers, visit-record, source-notes, dictation-45, word and sentence cards with reserves, word-strategy-45), and texts g5-u2-01, 02, 03 and the word reference where days use them. I checked them against s02, days.csv rows 42-47, items, wrongs, handbacks, ENGINES and DEFAULTS. The plan and pieces agree with the data (minutes, items, keys, hand-backs). Three FIRM faults were found in the plan and pieces and fixed. Mechanical checks are clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/english-language-arts-grade-5/u02-1.md:131-134, 150-151, 168-169, 180-181, 205-206, 223-224 | FIRM | engine / handoff | Plan Skills Together and Recall word lists differed from the day pages and from items.csv cues. They also guided hidden forms: day 42 dictated "biologist" while S42 keys "biologists", and day 45 mapped "biography" while S45 keys "biographies". | Plan lines now carry the pages' lists (42 biomass, biomes, biotic, antibiotic, prediction; 43 spectator, respect, predict, biotic, biomass; 44 verdict, prediction, spectator, biotic, biomass; 45 predict, respect, biotic, biomass, biome; 46 constructed, instruct, instructor, form, forming; 47 instruct, instructor, building, forming, formed). The Recall cue words now match items P43 to P47 cue1. |
| courses/.../u02-1/word-card-45.md and word-card-45-reserve.md teacher_note; dictation-45.md teacher_note | FIRM | other | The notes said "Open after dictation" and "Dictate both forms before displaying either card". Plan, opener, day 45 and P45 all say read first, dictate after (spelling recall after reading). | Word cards: "Give after the guided words; collect before the sentence card." Dictation: "Dictate both forms after every card is read and closed." |
| u02-1.md:201 (S46 sequence) | SOFT | other | "Return to structure after collecting S46" sat in an earlier part than S46. | Moved to the S46 line (after collection). |
| u02-1.md:5 plan day 45 line | FIRM | one-adult | Plan day 45 Word study named no work for the 24 children not taking a probe turn (4.5 min live, 3.75 min station). | Added "Children not taking a turn read a released selection alone and log one line." |

Counts: 3 FIRM, 1 SOFT (the SOFT was fixed too).
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: see the days report (d045 and d047 fixed).
Checked / not checked:
- Checked: plan against s02 and days.csv; keys against the texts; handbacks.csv landing parts; the minutes of every part (all add to 60 and 30); I2 and I3 floors; pieces for keys on child pages (none) and safety (family note, previews).
- Not checked: art, and the grade 4 quotes beyond ledger.csv spot checks (day 42 and 43 terms match).
The read found 3 FIRM. Fixed and re-checked: (1) plan word lists synced; (2) piece notes corrected; (3) waiting-children work named.
Checks after fixes: clean (daycheck 0 FAIL, unitplan PASS, dayshape triage clean).

<!-- read-hashes {"section:english-language-arts-grade-5:2.1": {"courses/english-language-arts-grade-5/u02-1/dictation-45.md": "36c71fb7de698e9e", "courses/english-language-arts-grade-5/u02-1/family.md": "038cd43e4c52df3b", "courses/english-language-arts-grade-5/u02-1/forest-feeding-links.md": "1f344a318a05a2af", "courses/english-language-arts-grade-5/u02-1/forest-layers.md": "0eaf812b0671cd77", "courses/english-language-arts-grade-5/u02-1/opener.md": "f56ccb9f18673a4c", "courses/english-language-arts-grade-5/u02-1/record.md": "483939b24e88df2b", "courses/english-language-arts-grade-5/u02-1/sentence-card-45-reserve.md": "5d42af3387963e79", "courses/english-language-arts-grade-5/u02-1/sentence-card-45.md": "69420bc130fb8308", "courses/english-language-arts-grade-5/u02-1/source-notes.md": "20412a00fcd158a7", "courses/english-language-arts-grade-5/u02-1/visit-record.md": "c88626802dbe5790", "courses/english-language-arts-grade-5/u02-1/word-card-45-reserve.md": "73edabfb3817a012", "courses/english-language-arts-grade-5/u02-1/word-card-45.md": "260c241ea30ca705", "courses/english-language-arts-grade-5/u02-1/word-strategy-45.md": "febbbfb3de8100eb", "docs/courses/english-language-arts-grade-5/u02-1.md": "8461a332850c77dd"}} -->
