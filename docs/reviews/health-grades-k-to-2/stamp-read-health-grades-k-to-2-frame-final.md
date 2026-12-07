STATUS: PASS
Line: frame health-grades-k-to-2 (trusted final read)

Read docs/courses/health-grades-k-to-2/frame.md in full against its frames.csv and course-list.csv rows, the 56 owned rows of data/progressions/health.csv (K 19, grade 1 20, grade 2 17), the grade 3 and grade 4 rows named by hands_on, the named PE rows (one hop), the NHES PreK-2 codes, and the frame.py calendar. Counts, placement, ownership, standards and safety controls hold: 17 units, 84 days (24 in units plus 4 course-level days a year), 30 minutes, once a week, 28 weeks a year; every owned row sits in exactly one unit; all 33 PreK-2 indicators are owned once and claimed in the right unit. As found, the read failed on five FIRMs: one handoff named the wrong later row and another left one out, one line contradicted itself about where sensitive units sit, and two retrieval days fell after the day that uses the assumed row. All five are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:212 | FIRM | handoff mismatch | g2-sh-bodies-grow-respect was handed to g3-sh-respect-all-people "Sensitive to sensitive"; its row's hands_on is g4-sh-body-changes, which assumes it, and g3-sh-respect-all-people is a core (not sensitive) row that assumes g2-meh-people-are-different instead (frame.py note: Seams does not name g4-sh-body-changes) | Row now reads `g4-sh-body-changes (grade 4; no grade 3 row picks it up) \| Sensitive to sensitive: body changes in grade 4` |
| frame.md:205 | FIRM | handoff missing | g2-meh-people-are-different hands_on includes g3-sh-respect-all-people (which assumes it); the table left it out, so "every pair above is answered at both ends" (line 217) was false | Added `g3-sh-respect-all-people` and "respect for every person" to the row |
| frame.md:89 | FIRM | self-contradiction | "Each year's sensitive units sit after its non-sensitive units (in grade 1, unit 11 follows unit 10) and right before the year-end check": in grade 1 a non-sensitive unit follows the sensitive one, and unit 10 is not right before the check | Now: "sit late in the year, after the non-sensitive units whose skills they practice (in grade 1, ordinary unit 11 follows unit 10 and ends the year), before the year-end check" |
| frame.md:249 | FIRM | ladder order | Unit 7 retrieved k-t-smoke-and-vapor on day 4, but g1-s-unsafe-feels-wrong (which assumes it and uses the found vape scene) is the day 3 content (the Check set cell puts its scene on day 3) | Retrieval now "k-t-smoke-and-vapor (kindergarten unit 4) on day 3, k-s-notice-a-choice and k-aod-medicine-safety (kindergarten unit 4) on day 4" |
| frame.md:248 | FIRM | ladder order | Unit 6 starts the g1-phw-daily-habits chart on day 1, but retrieved its assumed rows (k-phw-hand-washing, k-phw-sleep-rest) only on day 2 | Retrieval now "day 1 (k-phw-wellness-parts; k-phw-hand-washing and k-phw-sleep-rest for the habits chart that starts that day) and day 2 (k-phw-hand-washing for the germ habits)" |
| frame.md:243 | SOFT | runnability | Unit 1 day 2 has every child wash for real with "five minutes of the period kept for washing and drying"; at one sink, about 45 seconds a child for a class of 30 is over 20 minutes | Say that children wash in turns at the available sinks, and any child not reached washes under the teacher's eye at the next routine wash (before snack) the same day |
| frame.md:257 | SOFT | safety read | Unit 15's movement-break goal has children move (stretch, walk, recess game) but the unit lists only the sensitivity read | Add "safety (movement break)" to Agent reads and add unit 15 to the hands-on list on line 136 |
| frame.md:85 | SOFT | attribution | Unit 11's not-sensitive status is cited as "Cory, 2026-11-26, Desk q-health-family-1"; the row g1-sh-families-and-respect cites "owner decision, 2026-12-03" | Cite both, or align with the row's date |
| frame.md:326 | SOFT | completeness | For the lead item 2 lists the specials sharing a check week but leaves out grade 2 week 11 (computer science) and the arts courses in week 27 of every grade (frame.py calendar) | Add them; the rule (specials do not count) is unchanged |
| frame.md:15 | SOFT | precision | "weeks 29 to 32 hold the core subjects' year-end checks in kindergarten and grade 1 (and week 28 in grade 2)" implies grade 2's core checks cover week 30; they fall in 28, 29, 31 and 32 (line 139 is right) | "(in grade 2, weeks 28, 29, 31 and 32)" |

Counts: 5 FIRM, 5 SOFT.

For the layer above:
- data/progressions/health.csv row g2-sh-bodies-grow-respect (grade 2) notes: delete "Send the note directly to a student who is 18 or older. The student makes their own leave-out or consent choice, including at home, under the school's applicable rules. For a younger student, follow the school or family leave-out process." and keep "follow the school or family leave-out process" as "The school or family decides on leaving it out." The 18-or-older text does not apply to a grade 2 course. The frame does not repeat it, so this does not fail the frame.

For the layers below:
- Scope and sequence: unit 6 day 1 holds the hand-washing and sleep retrieval for the habits chart; unit 7 retrieves k-t-smoke-and-vapor on day 3.

Checked:
- frames.csv: 17 units, 84 days, 30 to 30 minutes, 1 a week, 84 weeks, year; course-list rows `file:health&grade:K|1|2`, 28 weeks a year.
- Unit days: K 5+6+5+6+2 = 24, grade 1 4+6+5+5+2+2 = 24, grade 2 5+5+6+4+2+2 = 24; 72 + 12 check and respond days = 84. Week ranges: K units in weeks 1 to 11 and 14 to 26, grade 1 and grade 2 units in weeks 1 to 10 and 13 to 26, checks in weeks 11/12 and 27, respond days in weeks 12/13 and 28. Body names on day 3 = week 3, family note in week 1. Unit 9 ends in week 22, leaving 10 weeks.
- Placement by script: all 56 rows placed once, nothing foreign; no intra-grade assumes; every assumes and hands_on pair checked at both ends (K to 1, 1 to 2, 2 to grade 3 and 4).
- NHES: 33 PreK-2 codes exist; owned K 10, grade 1 14, grade 2 9; each unit's Owned standards cell matches its rows; `~` codes are named as practice only. The two-topic count for standards 2 to 8 holds with sensitive rows removed.
- Course-level check weeks vs frame.py calendar: K core 14 to 17 and 29 to 32; grade 1 14 to 16, 19, 29 to 32; grade 2 14 to 16, 18 to 20, 28, 29, 31, 32. Health checks fall in weeks 11/12 and 27, clear of these.
- Facts: CDC hand washing steps (wet, lather, scrub about 20 seconds, rinse, dry); "most grown-ups do not smoke or vape" (true for US adults); 28 x 30 minutes = 14 hours against the 2007 NHES 40-hour PreK-2 figure; 911 practiced on a toy phone only; the named PE rows exist and agree on which course goes first.
- Safety and sensitivity controls match the row notes: body names, disclosure handling, food and allergies, helmets not shared, pictures only for medicines and tobacco, no child playing a pressurer.
- `frame.py check health-grades-k-to-2`: 0 failures before and after the fixes. One note before the fixes, now gone.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 212: the handoff row now reads "| g2-sh-bodies-grow-respect | 17 | g4-sh-body-changes (grade 4; no grade 3 row picks it up) | Sensitive to sensitive: body changes in grade 4 |".
2. Line 205: the row now reads "| g2-meh-people-are-different | 14 | g3-phw-influences-on-health; g3-meh-listening; g3-sh-respect-all-people | Influences on health; careful listening in several places; respect for every person |".
3. Line 89: now reads "Each year's sensitive units sit late in the year, after the non-sensitive units whose skills they practice (in grade 1, ordinary unit 11 follows unit 10 and ends the year), before the year-end check, and no course-level check samples a sensitive unit".
4. Line 249 (unit 7): now reads "k-t-smoke-and-vapor (kindergarten unit 4) on day 3, k-s-notice-a-choice and k-aod-medicine-safety (kindergarten unit 4) on day 4, all the year before".
5. Line 248 (unit 6): now reads "Retrieval tasks open day 1 (k-phw-wellness-parts; k-phw-hand-washing and k-phw-sleep-rest for the habits chart that starts that day) and day 2 (k-phw-hand-washing for the germ habits), all kindergarten unit 1, the year before".
`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 5 FIRM found, 5 fixed; 5 SOFT. Fixes: the g2-sh-bodies-grow-respect handoff now names g4-sh-body-changes, and g3-sh-respect-all-people is added to g2-meh-people-are-different's handoff; the line on where sensitive units sit no longer contradicts itself; the retrieval days in units 6 and 7 now come no later than the day that uses each row. Layer above: delete the 18-or-older note sentences from the g2-sh-bodies-grow-respect row in health.csv.

<!-- read-hashes {"frame:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/frame.md": "394f5d3c16feca11"}} -->
