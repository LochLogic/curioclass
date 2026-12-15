STATUS: PASS
Line: section science-grade-3 1.1

Read cold: docs/courses/science-grade-3/u01-1.md in full and its ten pieces (opener, cards-arrows, cards-practice-day5, cards-exits-1-5, plan-table, box-test-record, readiness, record, weather-and-sky-pictures, family), against s01.md, days.csv rows 1 to 5, items.csv s01-R1..R3, X1..X5, P1-1..P5-3, handbacks.csv, DEFAULTS.md, ENGINES.md, `dayshape.py shape`, UNIT-PLAN.md section fields and AGENTS.md read rules. The plan's `## Day 1` to `## Day 5` blocks match the days part for part, minute for minute, with `Show:` lines and teacher moves; the run d001 to d005 (investigation, day 5 explicit as the explain day) meets its floors (On your own 56 of 225 minutes, 25%). Readiness, exits, keys, hand-backs and weather arithmetic agree with the unit plan and data. Verdict as found: no FIRM; a few SOFT wording points.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-3/u01-1.md:36 | SOFT | content | E4b asks "Why does the book stay still?" but its wrong answer "No, it is not moving" (A) answers an old yes/no stem | Wrong: "Nothing pushes it, it is still" (A) |
| docs/courses/science-grade-3/u01-1.md:137 | SOFT | other | Day 5 On your own: "chooses two to record"; the day and cards-practice-day5.md say "record card 4 and one other" | "records card 4 and one other" |
| docs/courses/science-grade-3/u01-1.md:91 | SOFT | engine | Day 2's only `Show:` (fingers) checks a count of three sunny pictures, below grade 3; it does not check the prediction the exit asks | Show the sunny count, then show with a thumb whether sunny is expected tomorrow and why (two earlier sunny days) |
| courses/science-grade-3/u01-1/cards-exits-1-5.md (Day 3, Day 4 show-together cards) | SOFT | one-adult | The "why" half of X3b and X4b is only whispered; the gesture shows yes/no and push directions, not the reason; items.csv answers still say "ask 3 to 4 children" | Data fix below; the gesture already meets I4 as a move every child shows |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s01-X3b and s01-X4b, answer: delete "Teacher note: ask 3 to 4 children." (the days have every child show at once; a heard few never meets I4).
- items.csv s01-P5-1, skill: s3-balanced-forces is wrong for a weather row; use sk-weather-watch if days.csv day 5 skills allow it, else leave and note.
- days.csv day 1, by_hand: "three readiness items" against the unit plan's two (s01-R1, s01-R2); s01-R3 is in items.csv but printed nowhere. Change by_hand to "two readiness items" or retire s01-R3.
For the layer above: none
For the layers below: Day 1 Launch scan; Day 2 thin work for ready children; Day 3 Teach reteach move off-target (all SOFT, in the days report).
Checked / not checked:
- Checked: every field against UNIT-PLAN.md; every Day block against its day (parts, minutes, Show:, Run/Phase); E1 to E5 against items.csv and unit field 5 exit list; error slots against handbacks.csv; equipment arithmetic (day 3 pushes 5 x 3 x 20 s = 5 min; day 4 six tries a minute; day 5 three waves of five pairs); readiness 1 + 4 + 4 + 1 = 10 min; day 5 practice-card key (8 cards, all right); safety (trays, gentle pushes, eye protection only for the pendulum, no sun viewing); plan word count well under the cap.
- Not checked: the Front Office rendering; Spanish family note beyond a skim; sources linked in the unit plan.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (dayshape report and --plans name no day 1 to 5; lesson.py: 0 failures on every u01-1 file).

<!-- read-hashes {"section:science-grade-3:1.1": {"courses/science-grade-3/u01-1/box-test-record.md": "74b4fdc0a02dde4b", "courses/science-grade-3/u01-1/cards-arrows.md": "af2c0331ccc6b73c", "courses/science-grade-3/u01-1/cards-exits-1-5.md": "afa8568a42aeca3a", "courses/science-grade-3/u01-1/cards-practice-day5.md": "3f633d6571d387ef", "courses/science-grade-3/u01-1/family.md": "c74d95c666f2fcbd", "courses/science-grade-3/u01-1/opener.md": "673398d2fcdeebe3", "courses/science-grade-3/u01-1/plan-table.md": "8ffe9acf5a2ffc12", "courses/science-grade-3/u01-1/readiness.md": "40ebfab2341b8f53", "courses/science-grade-3/u01-1/record.md": "0c9fb23495b707c7", "courses/science-grade-3/u01-1/weather-and-sky-pictures.md": "c6977c256e94d040", "docs/courses/science-grade-3/u01-1.md": "be4138f9ce79da8b"}} -->
