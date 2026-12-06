STATUS: PASS
Line: ss english-language-arts-grade-9 (trusted final read)

I read docs/courses/english-language-arts-grade-9/scope-and-sequence.md in full and the scope columns of all 160 rows of data/plans/english-language-arts-grade-9/days.csv. I judged them against frame.md, the course's frames.csv and course-list.csv rows, and the 24 grade 9 rows in data/progressions/ela.csv (ela-excluded.csv excludes nothing). The scope agrees with the frame on unit count, order and day spans (22, 28, 13, 18, 11, 17, 14 and 25 = 148, plus 12 check and respond days = 160 in 32 weeks of 50 minutes). It also agrees on the check placements, weeks, seams, cross-subject timing and safety controls. Every owned row is taught before it is assessed, and all of its codes exist. The read found 8 FIRM faults. Four were in the scope: a unit name that differs from the frame, a stale retrieval day, a check 1 passage length that contradicts the frame, and the day 93 cold passage left unchosen although the frame names it. A fifth fault, two author or place names with corrupted characters, was also in the scope. Three were in days.csv: a day 50 note that contradicts the scope's last-use rule, and two end-of-unit days whose codes claim evidence the task does not collect. All 8 are fixed in the scope's home. The read passes after the fixes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:115 | FIRM | contradicts frame | Unit 5 is titled "Speaking for the union, 1796 to 1863"; the frame's name is "Appeals for union, 1796 to 1863" | Heading changed to "Unit 5. Appeals for union, 1796 to 1863" |
| scope-and-sequence.md:16 | FIRM | scope vs days.csv | The prerequisite table says unit 2 grade 8 rows are retrieved on days 23, 24, 28 and 29. days.csv retrieves e8-narrative-writing on day 32, and day 29 retrieves nothing. | Changed to "Unit 2, days 23 to 32" and "Retrieve on days 23, 24, 28 and 32" |
| scope-and-sequence.md, reserved texts, Check 1 row | FIRM | contradicts frame | The check 1 nonfiction entry passage is 250 to 350 words; the frame sets about 500 to 700 words, three or four questions and about 15 minutes | Changed to "about 500 to 700 words on 65, with three or four questions in about 15 minutes before the timed paragraph" |
| scope-and-sequence.md, reserved texts, row 93; days.csv day 93 | FIRM | frame placement not carried | The frame (Seams) names the Second Inaugural's last paragraphs as day 93's cold passage. The scope and day 93 said "exact source to choose". | Row 93 now names Lincoln's Second Inaugural Address (1865), the last three paragraphs from "Neither party expected" to the end, in library/gettysburg/text.md: 387 counted words, inside the 300 to 450 limit. The passage is kept out of day 90 and all practice. Its biblical language is read as historical rhetoric, never as scripture, and no student states or performs a belief. Day 93's note names the same passage. |
| scope-and-sequence.md:247, :257 | FIRM | wrong name | The course text record printed "Zitkala-?a" and "Gal?pagos" (corrupted characters) | Changed to "Zitkala-Ša" and "Galápagos" |
| days.csv day 50 | FIRM | scope vs days.csv | The note says e4-grammar was "last used grade 5" and e6-pronouns "last used grade 7". The scope (prerequisite table, Rule 2 recheck) says the last teaching or assessment was in grades 4 and 6, and that the grade 5 and 7 mentions are retrieval only. | The note now reads "last taught or assessed grade 4; grade 5 retrieval only" and "last taught or assessed grade 6; grade 7 retrieval only" |
| days.csv day 128 | FIRM | unsupported assessment claim | This end-of-unit day's codes claimed SL.9-10.1a to 1d, L.9-10.4b, L.9-10.6, W.9-10.9b and W.9-10.10. No listed skill or task collects them, and the scope's assessment ledger for day 128 lists only W.2a to 2f, research, style, process and publication. | Removed those eight codes |
| days.csv day 152 | FIRM | unsupported assessment claim | The codes claimed L.9-10.4b and L.9-10.6, but the task is only the motive chart (the ledger lists only the character work) | Removed the two codes |
| scope-and-sequence.md:81, :97, :123 | SOFT | naming | The unit 1, 3 and 6 headings shorten the frame's titles (the date span, the regions and the subtitle are dropped) | Accepted. The unit plans can restore the full titles. |
| scope-and-sequence.md, Barbara Allen row | SOFT | fact to verify | "Child Ballad 84A, 1882 volume": ballad 84 appears to be in volume 2 (parts III to IV, about 1885 to 1886), not the 1882 volume. I could not confirm this on a primary page. | Verify and correct when the copy is filed |
| days.csv days 14, 30, 32, 36, 38, 41, 54, 59, 63, 88, 91, 109, 125 to 127, 155, 158 | SOFT | codes vs skills | On teaching or respond days, a code sits outside the listed skills. Day 158's W.9-10.10 belongs to e9-w-analysis-routine. | Accepted |
| days.csv days 104, 109 | SOFT | sequencing | SL.9-10.3 (judging a speaker) is coded before the speaker source on day 107 | Accepted |
| scope-and-sequence.md:129; days.csv day 102 | SOFT | precision | "Correlation/causation taught days 47 to 59" is the span of Algebra I unit 3. The row is taught on days 53 to 59. | Accepted |
| scope-and-sequence.md, unit load ledger | SOFT | product name | "Codex finding 1" names a product in a planning page | Accepted, for the lead |

Counts: 8 FIRM, 6 SOFT.

For the layer above: none.
For the layers below:
- s05.md (if it names day 93's text) should name the Second Inaugural's last three paragraphs.
- The unit plan or section that writes check 1 should use a 500 to 700 word nonfiction passage.
- The gate baseline holds 8 UK-spelling lines ("practises") rendered from s01.md to s08.md. They are not in the scope.
- Day 158's skills should list e9-w-analysis-routine for W.9-10.10.

Checked:
- Days are numbered 1 to 160 with no gaps. Stretch counts: 22, 28, 13, 18, 11, 17, 14, 25 and C 12. Kinds are valid. school_day is blank, which is correct for a course that meets every day.
- Weeks hold at 5 days a week: unit spans, check weeks 13 to 14, 20 and 32, due days 44, 116, 128 and 150 in weeks 9, 24, 26 and 30, days 42 to 43 in week 9, day 146 in week 30.
- All 24 grade 9 rows are placed, and each is taught before its assessment. Every `assumes` row is retrieved at first use (unit 2's narrative-writing on day 32). No row from another grade or course is claimed. All codes exist in the CCSS file.
- Count arithmetic: packets 1 to 9 = 43592 words; the return selections = 28027 (days 35 and 36 = 3776 + 3654); the per-day minutes at 150 wpm; the unit load ledger (15706, 71619, 11370, 15501, 4300, 5100, 6300, 26278); 13 of 23 anchors informational = 56.5 percent.
- Every fold-table row and every shorter-path allocation totals its period (50, 40 or 35 minutes). 160 x 50 = 8000 minutes, 150 x 50 = 7500. Conferences: 6 x 5 x 90 seconds = 45 minutes.
- Cross-course claims against those courses' days.csv: Algebra I unit 3 is days 47 to 59; Biology unit 7 ends day 112, unit 9 runs days 124 to 140, and its report is on day 139; World History I unit 10 is days 138 to 155, and its displays and questions finish by day 15; grade 8 ELA days 94 to 95 (myth sources); civics days 16 to 19 (Declaration).
- Second Inaugural paragraph counts from the library copy: 118 + 195 + 74 = 387.
- Dates and attributions for the anchors, paired texts and independent books. The Millay date matches the frame.
- sequence.py check: 0 failures. frame.py check: english-language-arts-grade-9, 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md: the unit 5 heading now matches the frame.
2. scope-and-sequence.md: the unit 2 prerequisite row now says days 23 to 32, with retrieval on 23, 24, 28 and 32.
3. scope-and-sequence.md: the check 1 nonfiction passage is now 500 to 700 words, as the frame sets.
4. scope-and-sequence.md and days.csv day 93: the cold passage is now Lincoln's Second Inaugural Address, last three paragraphs (387 words), with the religious-language control.
5. scope-and-sequence.md: Zitkala-Ša and Galápagos are spelled correctly.
6. days.csv day 50: the last-use note now agrees with the scope.
7. days.csv day 128: eight unsupported codes removed.
8. days.csv day 152: two unsupported codes removed.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-9": {"docs/courses/english-language-arts-grade-9/scope-and-sequence.md": "75c5f93713a08342", "data/plans/english-language-arts-grade-9/days.csv": "95d69ca67b7b2a14"}} -->
