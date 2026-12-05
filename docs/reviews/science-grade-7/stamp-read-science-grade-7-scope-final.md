STATUS: PASS
Line: ss science-grade-7 (trusted final read)

Read in full: docs/courses/science-grade-7/scope-and-sequence.md and data/plans/science-grade-7/days.csv (160 rows), against the frame (docs/courses/science-grade-7/frame.md), its rows in data/plans/frames.csv and data/plans/course-list.csv, the 18 grade 7 rows of data/progressions/science.csv (plus s5-conserve-weight and s6-state-change where `assumes` names them), DEFAULTS.md, AGENTS.md, and data/plans/calendar.csv for the cross-subject dates the scope cites. Unit count, order, names, day spans, section ranges, course-level check and respond days, minutes, weeks and the frame's readiness, response, condensation and addition placements all agree. The read found six FIRM faults: safety controls that did not match the frame and progression (bath-bomb mixing, seed allergy plans), a frame attribution the frame does not support (burning food), a ladder statement that counted a readiness response as a use, an end-window collection day whose codes field left out the code it collects, and an earlier row missing from the audit table the frame requires. All six are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 8, 10; scope-and-sequence.md:17 | FIRM | safety | Student mixing days said only "eye protection" and "small named bath-bomb ingredients". They left out the frame/progression controls: splash goggles, teacher-portioned ingredients, open cups on trays. Scope line 17 also left out portioning and trays. | Days 8 and 10: safety now reads "splash goggles for all mixing; only the named bath-bomb ingredients, teacher-portioned, in open cups on trays; no tasting; ..."; supplies now list open cups on a tray, teacher-portioned small amounts and splash goggles. Scope 17: "Student mixing uses only the named, teacher-portioned bath-bomb ingredients in open cups on trays, with splash goggles and no tasting." |
| days.csv days 72, 73, 86, 87; scope-and-sequence.md:55 | FIRM | safety (allergens) | Seed-activity days did not carry the frame and s7-photosynthesis control "Follow individual allergy plans for the seed activity and use supplied records where needed". The scope's unit 4 safety sentence did not carry it either. | Safety on all four days now starts "seeds and damp material: follow individual allergy plans, with supplied records where needed; ...". Scope 55 adds "individual allergy plans for the seed activity (with supplied records where needed)". |
| days.csv day 59; scope-and-sequence.md:41 | FIRM | unsupported claim | Both said burning food is "teacher-only, with eye protection and no nuts in the frame". The frame says no classroom burning (supplied combustion observations replace base lesson 11) and says nothing about nuts. | Both now say: "The frame allows no classroom burning of food; supplied qualitative combustion observations and gas/mass records replace it." |
| days.csv day 88 | FIRM | ladder / contradiction | The note said s5-new-substances is retrieved "from its last use, unit 1 day 10". Day 10 is a readiness response, which the scope (and frame rule) says is not a use. The progression row places the retrieval after the day 41 recheck, the day 43 response and the unit 3 use. | Note now reads "Retrieve s5-new-substances from its unit 3 recheck on day 41, response on day 43 and use with the unit 3 molecule evidence (the day 10 readiness response is not a use)." |
| days.csv day 123 | FIRM | CSV vs scope | Day 123 collects the MS-LS2-2 end evidence (its note, the scope and the standards table say so). Its codes and skills fields named only MS-LS2-5 / s7-biodiversity-solutions. Every other end-window collection day names the code it collects. | codes = "MS-LS2-5; MS-LS2-2"; skills = "s7-biodiversity-solutions; s7-interaction-patterns". |
| scope-and-sequence.md:134 (earlier-row audit) | FIRM | frame not carried | The frame says the scope lists every earlier row with its last use and treatment. s5-conserve-weight (an `assumes` of s7-reactions-atoms, last used grade 6 through s6-state-change) was missing from the table, although line 13 and day 5 treat it. | Added the row "s5-conserve-weight, open and closed weighing / 6, through s6-state-change / Retrieve day 5; atom-count explanation days 18 to 20". |
| days.csv days 20, 63, 64, 93, 94, 123 to 126, 155, 156 | SOFT | consistency | The `assess` field marks the end-window collection days `end` only in unit 4 (93, 94); other units leave it blank. Days 93 and 94 also list a code they do not collect (MS-LS1-6 on 93, MS-LS2-3 on 94). The notes say plainly what is collected once. | Accepted; a later structure pass can make the marking uniform. |
| days.csv day 139 | SOFT | kind | Fluency is the first day coded MS-ESS3-4 (sequence.py note). The fluency is percent change taught in math 7. | Accepted. |
| scope-and-sequence.md:25, 107, 116 | SOFT | precision | Teaching-day lists do not exactly match the codes field. MS-ETS1-4 is listed as "26, 31 to 40" but is coded on 25, 26 and 30 to 40. MS-LS2-4 is listed as "97 to 106" but days 100 and 102 to 104 are not coded for it. | Accepted. |
| scope-and-sequence.md:173 | SOFT | wording | The tools section calls the CO2 indicator "optional pending its protocol", while day 75 plans it. The day 75 note does require the protocol before live use. | Accepted. |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none

For the layers below: The days' parts for days 72, 73, 86 and 87 (seed allergy plans), 8 and 10 (portioned ingredients, trays, splash goggles) and 59 (no burning) should be checked against the corrected scope rows when those days are written or re-read. The sNN.md unit plans were not opened.

Checked:
- Units 23+18+25+28+32+30 = 156; plus days 67, 68, 159, 160 = 160; 160 x 50 = 8,000 minutes; 5 a week x 32 weeks.
- Unit and section day ranges and week claims: unit 1 weeks 1 to 5, unit 2 weeks 5 to 9, unit 3 weeks 9 to 14, unit 4 weeks 14 to 20, unit 5 weeks 20 to 26, unit 6 weeks 26 to 32. Day 67 is in week 14, day 159 in week 32, day 94 in week 19. All match days.csv `stretch`/`unit`. school_day is blank throughout.
- Readiness on days 1, 41, 68, 96 and 128, last ten minutes, and responses inside days 7, 10, 43, 58, 70 and 143, as the frame places them. Full reteach periods on days 100 and 101. Hook days 1, 69, 97 and 129 carry no readiness except day 1's frame-set last ten minutes.
- Frame condensations are on the frame's days: 7.1 lesson 9 on day 16, 7.2 lesson 9 on days 39 to 40, 7.3 lessons 7 and 12, and 7.6 lesson 17 on days 154 to 156. The unit 4 research minutes (30 on day 90, 20 on day 94) and the unit 6 added geology day 145 are in place.
- All 18 owned rows and 19 PEs are placed, taught before they are assessed, and each has one end collection. Checks: 13 (partial, no code), 22, 41, 54, 65, 82, 95, 113, 127, 148, 157, plus collection days 20, 63, 64, 93, 94, 123 to 126, 155 and 156. Course checks claim only their two full codes. Grade 8 PEs (MS-LS1-8, -2, -5, MS-ETS1-2, -3) are named as contributions only.
- Each row's `assumes` lead appears in the earlier-row audit. That required the added s5-conserve-weight row.
- Budget arithmetic: unit outlays 173 + 175 + 63 + 35 + 25 + 35 = 506. One-child allowances 18 + 62 + 37 + 20 + 4 + 22 = 163. Each line's items sum to its stated totals.
- The shorter path has ten folds: 500 minutes saved, 150 x 50 = 7,500 minutes.
- Calendar: ELA checks on days 57 to 58, 109 to 110 and 157 to 158; math on 45, 119 and 158 to 159; social studies on 63 to 64 and 116 to 117; social studies unit 9 on days 101 to 115. ELA unit 6 (the Klamath river, days 135 to 156) holds a research write-up. Science day 67 clashes with none of these.
- Facts: the commercial meal heater gives off hydrogen. Calcium chloride dissolution warms and ammonium chloride dissolution cools. Human activity, chiefly fossil-fuel burning, is the main cause of recent warming.
- `sequence.py check science-grade-7`: 0 failures, 1 note (day 139). `frame.py check`: science-grade-7 has 0 failures and 2 notes (unit/day count; Seams does not name six env/ess hands_on rows).

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv days 8 and 10 safety/supplies, and scope line 17: bath-bomb mixing controls now match the frame and progression.
2. days.csv days 72, 73, 86 and 87 safety, and scope line 55: individual allergy plans for the seed activity.
3. days.csv day 59 note and scope line 41: the burning-food statement now matches the frame (no classroom burning).
4. days.csv day 88 note: s5-new-substances is retrieved after the day 41 recheck, the day 43 response and the unit 3 use, not from day 10.
5. days.csv day 123: codes and skills now name MS-LS2-2 / s7-interaction-patterns, the end evidence it collects.
6. scope earlier-row audit: added s5-conserve-weight.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (1 note, day 139); gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:science-grade-7": {"docs/courses/science-grade-7/scope-and-sequence.md": "10a0559dbb8a125b", "data/plans/science-grade-7/days.csv": "3f07cc20592934e9"}} -->
