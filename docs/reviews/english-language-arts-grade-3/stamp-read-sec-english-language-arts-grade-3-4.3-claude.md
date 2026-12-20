STATUS: PASS
Line: section english-language-arts-grade-3 4.3

I read the section plan docs/courses/english-language-arts-grade-3/u04-3.md in full and its pieces: opener, four-category-sheet, discussion-record and cards-exits-128-132. I read the shared pieces the days lean on (g3-u4-01, -03, -04, p131, the two-column chart). I read s04.md and the days.csv, items.csv, handbacks.csv, errors.csv, materials.csv and wrongs.csv rows for days 128-132. I read DEFAULTS, ENGINES, and the day pages for day-to-plan agreement. Four plan or piece FIRMs were found and fixed. Two data FIRMs remain in the layer above (see Data fixes), so the day report is FAIL. The section plan and pieces are internally consistent.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md §3 (Items owned) | FIRM | other | Plan gave RI.3.9 15, RI.3.2 8, L.3.1a/f 10, RI.3.1 7 minutes. Unit plan s04.md (rows 131) owns 12, 6, 8 + 8, 6. | Set 12 / 6 / 16 (8 each) / 6; sum stays 40. |
| u04-3.md §5 | FIRM | other | "6-box note sheet", but the piece and §1 have four boxes. | "a printed four-box note sheet (the four-category sheet)". |
| u04-3.md §6 day 129 Teach | FIRM | content | "tagged point from section 4": section 4 is "How People Use Water", and the chart key (P129-8) draws on section 6. | "section 6". |
| u04-3.md §6 day 130 | FIRM | timing | On your own 20 min held reading 7+8, marking, book log, town text reread and 15 min N07. About 3 (read) + 1 + 2 + 4 (town text ~390 words) + 15 = 25 > 20. | Reading and marking about 5 min, N07 15 min, town text stays on the desk. |
| u04-3.md §6 day 130 Share | FIRM | timing | "five minutes for each child to state a takeaway" read literally is 150 min. | "five minutes in all ... to the circle". |
| cards-exits-128-132.md and u04-3.md §3 Exit 131 | FIRM | content | Quote "take out germs and smells" and "the particles" is not what step 4 says. Text: "catch particles ... also remove some germs and, with special charcoal, bad smells." It overclaims germ removal. | Quote the text exactly; key says "remove some germs and smells". The CSV row is still wrong (Data fixes). |
| u04-3.md §11 | SOFT | other | "Still to make" lists P131A/B, four-category sheet, discussion record, exit cards, which now exist as drafts. | Reword when the lead stamps. |
| u04-3.md §3 Exit 132 key | SOFT | key | Model answer "a family may wait" is not on the cards, which error A in the same row names as wrong. | Data row change below. |
| u04-3.md §3 Exit 130 / items | SOFT | engine | P130-10 (ask a detail question) shares the exit's shape. | None needed. |
| u04-3.md §6 day 130 Teach | SOFT | handoff | Models a section 8 line ("leaky pipe") before section 8 is read. | None. |

Counts: 6 FIRM (all fixed in plan or pieces), 4 SOFT.
Items whose printed task or key changed: none (the plan and card piece copy of s04-X131 was changed to match the source text; the CSV row was not touched).
Data fixes for the lead:
- items.csv s04-X131: stem quote to "The filters catch particles that are still left. They also remove some germs and, with special charcoal, bad smells."; answer "They stands for the filters. The filters catch particles and remove some germs and smells." Same wording in s04.md assessment row 131 (line 423).
- items.csv s04-P132-8v2: text B quote "Water for drinking must be cleaned first." is not in Water on Earth. Use "Polluted water can harm fish, plants, and people. A river may supply a town with water that needs treatment. At a treatment plant, workers clean the water before it goes to homes." Key: "Both say workers clean the water before it goes to homes. Only B says polluted water can harm fish and plants."
- items.csv s04-X132 answer: drop "a family may wait" (not on the cards), e.g. "...because the tap stays dry. A dry tap in the afternoon means no water then. So A comes first."
- items.csv s04-A9 stem: "The workers checks the pump. It report the damage." per s04.md (faulty strip) so error I is testable.
- items.csv s04-X129v2 stem: "or deep wells" is the source wording; "which are deep wells with pumps" is not (SOFT).
For the layer above:
- s04.md P131B grammar strip prints "They report the damage", which is also A9's key, on the child's page. Change the strip's second sentence to a verb the fix does not print (e.g. "They log the damage.", faulty "It log the damage").
- s04.md line 423 (exit 131 key) overclaims, same as above.
For the layers below: day 131 and 132 pages inherit the data faults above; day 130 and 131 page minutes were fixed to the plan.
Checked / not checked:
- Checked: plan against unit plan, days.csv, items, handbacks, errors, materials; piece text against sources; minutes for each day.
- Not checked: rubric scoring wording beyond the unit plan rows; art (none read).
The read found 6 FIRM. Fixed and re-checked: (1) minutes 12/6/16/6 in §3; (2) four-box sheet in §5; (3) section 6 in §6 day 129; (4) day 130 On your own timing; (5) day 130 takeaway wording; (6) exit 131 quote in the card piece and §3. Also "Dictate the words again and move" in day 129 warm-up (clarity).
Checks after fixes: clean (daycheck 0 FAIL; unitplan.py PASS for u04-3.md; dayshape triage no line for my days). Note: I ran `git status` once by mistake early in the read (output discarded).

<!-- read-hashes {"section:english-language-arts-grade-3:4.3": {"courses/english-language-arts-grade-3/u04-3/cards-exits-128-132.md": "df2b9c86a76d5829", "courses/english-language-arts-grade-3/u04-3/discussion-record.md": "977b307dc8ce6de4", "courses/english-language-arts-grade-3/u04-3/four-category-sheet.md": "e8db0811af27cba7", "courses/english-language-arts-grade-3/u04-3/opener.md": "f55cdcf34895950c", "docs/courses/english-language-arts-grade-3/u04-3.md": "dc630d342e06a356"}} -->
