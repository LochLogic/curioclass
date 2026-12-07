STATUS: PASS
Line: unit science-grade-1 01 (trusted final read)

Read cold: docs/courses/science-grade-1/s01.md in full (with its stored facts via plan_facts.py), against the frame's unit 1 row, seams, models, safety and cross-subject lines, the scope and sequence's unit 1 section and course-level checks, days.csv days 1 to 9, progression row s1-sky-patterns (one hop to sk-weather-watch and kindergarten day 64), the rubric and science lens. As found, the unit plan agrees with the layers above: days 1 to 8 and sections 1.1 and 1.2, kinds, goals, codes, the day 1 retrieval of sk-weather-watch, the day 7 observation window and day 8 response, the day 9 handoff to unit 8, and the course check on day 35. The storyline runs from the shadow-stick anchor through repeated marks, moon paths and star visibility to a day 6 test elsewhere. The day 7 items cover all three parts of 1-ESS1-1 on new schematic cases. The sun and moon positions and clock times are plausible (a moon high near 11 p.m. or 8 a.m. matches a rise some hours before the first look). The minutes add up: day 7 is 3 + 6 + 18 + 3 = 30, each item 2 + 6 = 8, and day 8 is 5 + 10 + 10 + 5 = 30. The sun, outdoor, clay and chalk controls match the frame and days.csv. No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-1/s01.md:53 | SOFT | item | Item T puts three asks in one prompt (mark the pattern, predict the next night, interpret the blank day picture) | Split into the three scored components as separate read-aloud asks |
| docs/courses/science-grade-1/s01.md:59 | SOFT | wording | "All nine points ... exceeding 80 percent" does not state the meets threshold plainly | State "meets at 8 of 9 points" or the intended cut |
| docs/courses/science-grade-1/s01.md:109 | SOFT | storyline | Until a dated packet is verified, day 6's "does it hold elsewhere" test runs on invented diagrams, which is weak evidence for a claim about another place | Prioritize collecting the second-school packet before day 6; name the invented stand-in as weaker in teacher copy |
| docs/courses/science-grade-1/s01.md:109 | SOFT | source | The never-look-at-the-sun rule is still "from memory" | Cite a federal or national astronomy society solar-viewing safety page |
| docs/courses/science-grade-1/s01.md:5 | SOFT | mechanical | "The course meets about 2 a week" is generated from 8 days over 4 weeks; frames.csv per_week is 3 (three slots in weeks 3 and 4) | None in the plan; the skeleton phrase is an average |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: day 4 exit in days.csv (moon strip and next dot) differs from the plan-stage exit text, and the plan already says the written day governs. The section plans must supply the held-back masters for the day 4, day 7 T and day 8 cases.

Checked:
- Day span, sections, kinds, goals, codes, assess day and respond day against days.csv; school days and weeks against the scope
- Retrieval (sk-weather-watch day 1); no readiness check, as the scope and frame say
- Day 9 handoff to unit 8 and day 35 course check
- Storyline, question board, limits (no rotation, orbit or phases), the claim that stars are still present by day, and error register sources
- Day 7 items: one goal each, new cases, the evidence pointed to, and the plausibility of sun and moon positions and times
- Minutes for day 2 looks, day 7 and day 8; marking time
- Safety: the sun, a screened daytime moon look, outdoor supervision, clay and chalk, handwashing
- unitplan.py check: PASS on s01.md

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-1:1": {"docs/courses/science-grade-1/s01.md": "0c94eac21bd9496b"}} -->
