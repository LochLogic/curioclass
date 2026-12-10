STATUS: PASS
Line: unit english-language-development-grades-k-to-2 13

I read “Shapes and charts,” grade 1 band days 299 to 320, against the ELD progression, frame, scope, day ledger and subject guidance. As found, the starter failed: its calendar and day list were usable, but a teacher had no assessment to give, no language sequence to teach and no way to act on a child's response. All seven hard faults were fixed in s13.md. Locations below refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:45 | FIRM | End-of-unit assessment | Both assessment tables contain placeholders. Neither a child's response nor the teacher's judgment is specified. | Supply a heard shape clue, an independent chart label and two private sets of oral chart tasks. Give keys, look-fors, seen and not-yet examples at each entry point, and accommodations. |
| s13.md:11 | FIRM | Language sequence | The plan never shows how children learn to report an attribute, compare chart rows or answer a reason. The promised withdrawal of supports is blank. | Model the host task on 299, rebuild sentences on 301, map a chart fact on 303, and move from partner talk to class reports and independent labels. Give each entry point its frames, cards and withdrawal days. |
| s13.md:59 | FIRM | Daily evidence | There is no exit for any of the 19 teaching days and no way to check whether practice prepares the child for the goal. | Add one fresh exit per day with the goal verb, response kind, practice task and a key or two contrasting responses. |
| s13.md:65 | FIRM | Error diagnosis and time | The error register, marking plan and response groups are blank. The two assessment days promise 30 individual hearings without allocating the teacher's time. | Tie four observable errors to a diagnostic check and repair. Schedule 15 conferences each day, independent paper work, marking and day 320 groups. |
| s13.md:22 | FIRM | Handoffs and retrieval | The plan supplies neither a usable former-year retrieval nor the return to the earlier vote. The grade 2 handoff is blank. | Give a two-part day 300 retrieval with repair, retrieve the unit 9 reason on 307 and send the unscored record to grade 2 for units 15 and 18. |
| s13.md:81 | FIRM | Access and family communication | The family note, access supports and sensitivity instructions are empty. A teacher cannot apply the required family-language and newcomer provisions. | Supply the English and Spanish notes, home-language rehearsal, entry and access supports, privacy controls and the sensitivity and Spanish read tasks. |
| s13.md:77 | FIRM | Teaching materials and sources | The plan does not identify what to put in front of the children, how to obtain the review text or where the teaching materials come from. | Identify the math units, review page, original models, charts and paper supplies. Identify the routine's credit and flag exact host-page records and licenses for checking. |
| s13.md:1 | SOFT | Title | “Unit 13: Unit 13” gives the teacher no topic. | Use the frame's title, “Unit 13: Shapes and charts.” |

Counts: 7 FIRM, 1 SOFT.

For the layer above: The 22-day section works as one. If the lead divides it in days.csv, keep days 299 to 306 together for “Describe a shape and read a chart” and days 307 to 320 for “Use chart facts with a listener.” This is optional.

For the layers below: none.

Checked:

- Read s13.md in full and with plan_facts.py. Compared all 22 rows, word for word, on day, school day, kind, goal, codes and note. Checked skills, retrievals, assessments and section ownership in the ledger. Every item belongs to 13.1.
- Checked the three named standards glosses, g1-ma-inform, its prerequisite and its grade 2 handoffs. Checked grade 1 SI Argue as review, the unit 7 geometry and unit 1 chart links, the unit 8 review and the grade 1 year-end check before this unit.
- Checked the ELD rubric, lens, approach and unit-plan fields. No course DEFAULTS.md was present. Checked talk before writing, all three entry points, withdrawal, home-language and disability access, the two-language note and host-source limits.
- Solved the new end tasks. Both clues select the third pair's big pentagon. Seven kite votes against four drum votes gives three more. The two oral charts have different least-voted shapes. Either a supporting or dissenting reply can pass with accurate evidence. Checked all 19 daily exits against their goals and practice.
- Checked timing for 30 children. Day 318 uses 5 + 3 + 18 + 4 = 30 minutes. Day 319 uses 3 + 18 + 7 + 2 = 30. Each 18-minute block holds 15 one-minute turns and 3 minutes for transitions. Paper marking takes 15 teacher minutes outside class. Day 320 uses 3 + 20 + 5 + 2 = 30.
- The first unitplan.py check named s13.md at expanded lines 11, 27, 28, 29 and 30 for writer markers, line 33 for 20 more, and line 125 for the Spanish note. It also reported the missing field 5 goal map. The final check printed `PASS docs/courses/english-language-development-grades-k-to-2/s13.md` and no u13 section-file lines.

**Late leans**

The school_year.py pack lists no late or overlapping lean for unit 13. The chart is retrieved from grade 1 math unit 1 and the shape work overlaps the scheduled geometry host.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, lines 46 to 78: wrote the independent listening, writing and talk items, keys, access options and entry-point examples.
2. Field 2, lines 9 to 25: added the model, partner routine, audience change, self-check and withdrawal schedule.
3. Field 5, lines 80 to 104: mapped all 19 teaching days to their exits and practice.
4. Fields 6 and 7, lines 106 to 121: linked error letters to repair groups and budgeted marking, individual turns and response time.
5. Fields 3 and 4, lines 27 to 44: restored the handoffs, host-teacher note, retrieval prompts and response to a miss.
6. Fields 2, 5, 9 and 10: supplied access, family notes and sensitivity controls.
7. Header and fields 8 and 10: named the hosts, paper materials, original texts, attribution and source checks.

unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.
<!-- read-hashes {"unit:english-language-development-grades-k-to-2:13":{"docs/courses/english-language-development-grades-k-to-2/s13.md":"a2457defb1df8f99"}} -->
