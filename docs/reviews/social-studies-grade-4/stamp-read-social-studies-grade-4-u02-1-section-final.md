STATUS: PASS
Line: section social-studies-grade-4 2.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-4/u02-1.md in full and every piece of courses/social-studies-grade-4/u02-1/ that is not a day file (opener, key-exits, record, family, source-log, question-board, country-atlas, goods-map, practice-17 to practice-22, exit-17 to exit-22, and the SVGs they show: town-bus, country-atlas-canada, country-atlas-mexico, goods-connections, chapala-map). I judged them against s02.md, the days.csv rows for days 17 to 22, the items.csv rows s02-X17 to X22 and the practice rows, DEFAULTS, UNIT-PLAN.md and the lens. Days, kinds, goals, codes, exits and minutes agree with days.csv. Every day adds up to 40 minutes. Exit stems and keys match items.csv and the unit plan's E17 to E22. Each exit uses a new case and is taught before it is asked. Invented records are labeled as made up, and no child is asked to disclose anything personal. Verdict as found: no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u02-1.md:78 | SOFT | agreement | J's wrong-beside-right is placed on day 18, but s02 field 6 says "J on 19". | Either move the J contrast to day 19 or record the day 18 placement in s02. |
| courses/social-studies-grade-4/u02-1/practice-18.md:11 | SOFT | practice | The sheet prints each source's kind label, and practice-19.md:10 and practice-20.md:10 print the notice's maker, date, audience and purpose. P18, P19 and P20 become copying tasks. | Print the records without their labels and keep the labels on the teacher copy. |
| docs/courses/social-studies-grade-4/u02-1.md:120 | SOFT | readiness | For a miss on the day 18 biography retrieval, s02 field 4 asks for five minutes with a filled grade 3 note frame. The plan gives the retrieval two minutes and has no miss route. | Name where a biography-retrieval miss is repaired. |
| courses/social-studies-grade-4/u02-1/family.md:18 | SOFT | family note | The note drops s02 field 9's second ask ("whose experience another source might add"). | Add that question to the English and Spanish lines. |
| courses/social-studies-grade-4/u02-1/exit-22.md:12 | SOFT | source | "Map origin: INEGI, 2010" still has browser-check status (plan line 222). The date is unverified. | The lead opens the INEGI map in a browser and confirms the year before printing. |
| courses/social-studies-grade-4/u02-1/goods-connections.svg:1 | SOFT | key | The key says only "Arrow = goods moving". Day 31's P31 expects the tail to be read as the origin. | Add "tail = where goods start; arrowhead = where they go". |

Counts: 0 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s02.md field 5's Owner column gives "section 2.1" for every Q row. The section plans split them: Q2 to 2.1, Q1/Q3/Q4 to 2.3, Q5 to 2.4, and Q6/E10 to 2.5, and items.csv puts E1 to E6 in unit 2.5. Set each Owner cell to match. s02.md field 6 says "J on 19", but the section places it on 18. Amend one of them.
For the layers below: none

Checked:
- Day rows against days.csv (kind, goal, codes, opens and minutes); every day totals 40 minutes.
- E17 to E22 stems, keys and error letters against items.csv and s02 field 5; each exit is a new case and is taught first.
- Pieces: invented labels, metadata, SVG content, Lake Chapala in Mexico, Ottawa in Ontario.
- Safety and sensitivity: no disclosure, students may pass, the family note covers students aged 18 and over.
- Talk turns (pairs work in parallel; six heard take 4.5 minutes).
- unitplan.py, plan.py, printday.py and keypages.py.
Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py PASS for u02-1.md. plan.py shows no FAIL for days 17 to 22, only the note on day 17 (team choice is set-up). gate.py reports 0 new failing lines against the baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:2.1": {"courses/social-studies-grade-4/u02-1/country-atlas.md": "3179fbed36712448", "courses/social-studies-grade-4/u02-1/exit-17.md": "e1382678997eb872", "courses/social-studies-grade-4/u02-1/exit-18.md": "08effaeb637cab70", "courses/social-studies-grade-4/u02-1/exit-19.md": "2ba0d689780189a8", "courses/social-studies-grade-4/u02-1/exit-20.md": "2d9f03da9b256755", "courses/social-studies-grade-4/u02-1/exit-21.md": "efbfc7d6d9be1ef7", "courses/social-studies-grade-4/u02-1/exit-22.md": "aec85fd86065316f", "courses/social-studies-grade-4/u02-1/family.md": "7ca20b31dc06736e", "courses/social-studies-grade-4/u02-1/goods-map.md": "7141d4354d65484a", "courses/social-studies-grade-4/u02-1/key-exits.md": "ecf8277e839bd047", "courses/social-studies-grade-4/u02-1/opener.md": "c524735a8dc04ae8", "courses/social-studies-grade-4/u02-1/practice-17.md": "7ca51f51e8197ac4", "courses/social-studies-grade-4/u02-1/practice-18.md": "f0154debb0f768ef", "courses/social-studies-grade-4/u02-1/practice-19.md": "cf64882cde2c9dbf", "courses/social-studies-grade-4/u02-1/practice-20.md": "9380a1435a3271b1", "courses/social-studies-grade-4/u02-1/practice-21.md": "20ea2c8b6f9402cb", "courses/social-studies-grade-4/u02-1/practice-22.md": "3c9bf6b308ed7afd", "courses/social-studies-grade-4/u02-1/question-board.md": "fc8d06425c9ada81", "courses/social-studies-grade-4/u02-1/record.md": "cb0fcc8cef4b2476", "courses/social-studies-grade-4/u02-1/source-log.md": "927a51b12eee4853", "docs/courses/social-studies-grade-4/u02-1.md": "d0c475786b502f16"}} -->
