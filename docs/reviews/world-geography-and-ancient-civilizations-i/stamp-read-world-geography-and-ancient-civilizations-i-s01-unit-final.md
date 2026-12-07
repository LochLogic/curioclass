STATUS: PASS
Line: unit world-geography-and-ancient-civilizations-i 01 (trusted final read)

Read docs/courses/world-geography-and-ancient-civilizations-i/s01.md in full against the frame's unit 1 row, seams, models, cross-subject and check lines, the scope's unit 1 section, days.csv days 1 to 10, the rows ss6-social-science-lenses and ss6-timeline-deep-time (one hop to ss5-civil-rights-research, ss5-revolution-causes, ss4-exploration), the social studies lens, STANDARD.md, DEFAULTS.md and the named codes. As found, the unit was sound in content: the compelling question, supporting questions, Drehem tablet (confirmed on the museum page: "Cuneiform tablet: balanced account of Dugga", ca. 2039 BCE, 11.217.3, Drehem, public domain), the timeline arithmetic (items 4 and 5, exits 5 and 6 all recomputed and right), the minutes (every day sums to 50; day 9 items 36 of 40) and the safety lines all hold. It failed on three mechanical or internal faults: the generated day list was stale against days.csv (notes for days 2 and 3 lacked the retrieval tasks), the plan gave section 1.1 ownership of the timeline and climate codes taught in sections 1.2 and 1.3, and the days.csv retrieval tasks on days 2 and 3 had no minutes because the day table's openings did something else. All three were fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:156-157 | FIRM | mechanical field vs data | Day list notes for days 2 and 3 omit the days.csv retrieval tasks (ss5-civil-rights-research; ss5-revolution-causes) | Day list table rebuilt for unit 1 only from days.csv (unit_skeleton build and swap_day_list) |
| s01.md:21, 54, 55, 168 | FIRM | contradicts days.csv / self | "Section 1.1 owns all parts" and items 4 and 5 owned by section 1.1, but MA.6.T2.8 is taught in section 1.2 (days 4 to 6) and MA.6.T2.1 in section 1.3 (days 7 and 8); exit heading says section 1.1 for days 1 to 8 | Line 21: "Section 1.1 owns MA.6.T1.1, MA.6.T1.3 and D1.1.6-8; section 1.2 owns MA.6.T2.8; section 1.3 owns MA.6.T2.1."; item 4 owner section 1.2, item 5 section 1.3; heading "Exit tickets, sections 1.1 to 1.3." |
| s01.md:196-197, 212 | FIRM | retrieval days vs days.csv; minutes | Field 4 (and days.csv) put retrieval tasks on days 2 and 3 before the sort and the investigation, but U6 opens those days with "Recall fields" and "Retrieve evidence types" and every other minute is used (5+10+20+13+2; 5+18+15+10+2), so the required retrieval has no slot | U6 day 2 opens "Field 4 retrieval (grade 5 source log), 5 minutes"; day 3 "Field 4 retrieval (grade 5 cause chain), 5 minutes"; U8 "Day 2: grade 5 source log (field 4). Day 3: grade 5 cause chain (field 4)." |
| s01.md:18 | SOFT | spelling | "livestock centre" (UK spelling); "it does not verify them" has no clear referent | "livestock center"; say what the label does not verify |
| s01.md:39 | SOFT | consistency | Day 2 retrieval calls the card "this clay tablet card from Ur", while the hook stresses the tablet is from Drehem | "from Ur's kingdom" or name the card's own find place |
| s01.md:147 | SOFT | check set | Tennessee 2024 not compared, which the frame asks of every unit plan | Compare from a hand-downloaded copy and record the result |
| s01.md:173 vs 53 | SOFT | exit vs assessment | Day 2 exit ("Who authorizes canal repairs?") is close to assessment item 3 (the authorization question), so item 3 is near-practiced | Give item 3 a question from another field |
| s01.md:51-55 | SOFT | one ask | Items 1, 2 and 4 bundle several asks (scored as components, so it runs, but each is long for grade 6) | Split into lettered parts on the student page |
| s01.md:29 | SOFT | handoff | Returns name no grade 7 handoff although the row hands on to ss7-comparing-societies (frame seams) | Add "Grade 7 ss7-comparing-societies reuses the timeline" |
| s01.md:178 | SOFT | wording | Day 7 exit "six kilometers inland" has no reference point | "six kilometers inland of the old shore" |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header day span, sections and their days, kinds counts, compelling question, codes per day and assessed day 9 against frame, scope and days.csv.
- Retrieval tasks on days 2, 3 and 4 against days.csv and the frame seams; no readiness check, as the scope sets.
- Every exit and end-of-unit item for one goal, new case, verb match and arithmetic (items 4 and 5, exits 5 and 6 recomputed).
- Facts: Drehem tablet (museum page fetched), Puzrish-Dagan, Beyer and others 2021 (Nature Communications), deMenocal and others 2000 on the African Humid Period, no-year-zero counting, century of 1450 BCE.
- Minutes of all ten days and the assessment item times.
- Safety: natural climate change only, no belief asked, Native peoples present tense in the sensitivity study, invented cases labeled.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Day list table (lines 156-157) rebuilt from days.csv for unit 1 only.
2. Section ownership corrected on lines 21, 54, 55 and 168.
3. Day 2 and day 3 openings in U6 (lines 196-197) and U8 (line 212) now hold the days.csv retrieval tasks.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:1": {"docs/courses/world-geography-and-ancient-civilizations-i/s01.md": "eb6b35653a82078a"}} -->
