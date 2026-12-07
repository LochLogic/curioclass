STATUS: PASS
Line: unit science-grade-3 03 (trusted final read)

Read docs/courses/science-grade-3/s03.md in full, cold, against the frame's unit 3 row (cases, safety, sensitivity, end tasks), the planting-day lines, course-level checks 1 and 2, the scope's unit 3 section, days.csv rows 36 to 59 and 80, the progression rows s3-life-cycles, s3-inherited-traits, s3-environment-traits, s1-like-parents, s2-seed-pollinator-model and s2-plant-needs-test, and the context files. Span, sections, kinds, codes, assessed days 55 to 57, readiness on day 36, support on day 38, retrievals on days 37, 43 and 47, the day 42 candidate, and the weather and care days all match. The minutes for days 53 to 57 add to 45, the 12 points are right, and the keys check: the bar heights, the 5-day and 4-day intervals, and the egg-to-larva and queen-bee timings. Three FIRMs were found: day 58 could not run in its minutes, the plan contradicted the frame and scope on where the flamingo case is taught, and the day 37 anchor misstated the plants' stage.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-3/s03.md:145 | FIRM | cannot run in its minutes; contradicts days.csv and scope | Day 58's response used 5+24+8+4+2+2 = 45 minutes. Days.csv, the scope and the frame require the response in the first 35 minutes and unit 4 readiness in the last ten, so the day needed 55 minutes. | Fixed: first 35 minutes = 3 return + 20 (four five-minute groups) + 7 transfer + 2 model update with the late stages actually seen + 2 care + 1 cleanup; the last ten minutes are unit 4 readiness. |
| docs/courses/science-grade-3/s03.md:167, :121 | FIRM | contradicts the layers above | The frame's unit 3 row teaches "flamingos fed less shrimp turning paler". The scope and days.csv day 80 build course check 2 on "unit 3 day 50 flamingos". The plan used the flamingo source only "on days 79 and 80", so check 2 would test a case that was never taught. | Fixed: the source line now says the flamingo case is taught on day 50 and reused on days 79 and 80. The goal-map day 50 practice now reads the four cases and the flamingo diet case. |
| docs/courses/science-grade-3/s03.md:18 | FIRM | wrong fact | The day 37 anchor said "compare the labeled class seedlings". Plants sown on day 18 are about five calendar weeks old by day 37, and the frame puts seed ripening at days 41 to 45, so they are grown plants, not seedlings. | Fixed: "compare the labeled class plants, now grown, and their dated unit 2 seedling records with a same-kind adult picture". |
| docs/courses/science-grade-3/s03.md:98 | SOFT | content | The day 52 exit uses mint cuttings as "offspring" for inherited likeness. Cuttings are pieces of one plant, not offspring from reproduction. The source is days.csv day 52's exit. | See "For the layer above". In the plan: "seedlings grown from parent M's seeds". |
| docs/courses/science-grade-3/s03.md:84 | SOFT | timing | Day 53's goal is to revise the consensus models, but only 5 of its minutes go to consensus work; 30 go to the portfolio records. | Name the three portfolio records as the consensus revision, or move 5 minutes from cleanup to the consensus model. |
| docs/courses/science-grade-3/s03.md:100 | SOFT | exit load | The day 58 transfer asks for two cycle models, inheritance, variation and a watering effect in about 7 minutes. | Ask for one model and one trait claim; keep the rest for day 59 notebooks. |
| docs/courses/science-grade-3/s03.md:88 | SOFT | plausibility | Portfolio item 2: a seed from a pod opened on day 49 "begins growing that day". Fresh pea seeds usually need to mature first. | "one begins growing on day 56 and is a seedling on day 63". |
| docs/courses/science-grade-3/s03.md:149 | SOFT | cost | The $25 total, including a $5 contingency, is above the scope's unit 3 allocation (up to 20) but within the frame ceiling. | "$20 seeds, soil, mealworms and feed; no contingency beyond the ceiling." |

Counts: 3 FIRM, 5 SOFT.

For the layer above:
- data/plans/science-grade-3/days.csv day 50 note: add the frame's flamingo case so day 80's "unit 3 day 50 flamingos" has a home. Change "Cases: water-stunted plant, dog diet and exercise, arctic fox fur color and season, and a dog learning a response to a new cue from its surroundings." to "Cases: water-stunted plant, dog diet and exercise, flamingos fed less shrimp turning paler, arctic fox fur color and season, and a dog learning a response to a new cue from its surroundings."
- data/plans/science-grade-3/days.csv day 52 exit (optional, SOFT): "s03-X52: mint seedlings grown from parent M's seeds, an environmental effect and an inherited likeness".
For the layers below: u03-3.md (day 50) must teach the flamingo diet case; the day 58 section plan must fit its response into 35 minutes before the 10-minute unit 4 readiness.

Checked:
- Header facts, sections, kinds (7/2/9/3/1); readiness items, keys and minutes (4+4+2); support on day 38; retrieval rows on days 37, 43 and 47.
- Items for days 55 to 57: cases new, keys, wrong answers, minutes against check_min; portfolio items and samples on day 53 and the day 54 revision minutes.
- Section exits for days 41, 46, 52 and 58, the day 42 timing card, and the goal map against the days.csv exits.
- Frame cases (hydrangea, puppies and rabbits, documented parent plant, crowding test, water, dog, flamingos), boundaries (no genes, no human examples, flowering plants only) and safety (closed habitat, never release, allergy checks).
- Life-stage facts: lady beetle, honeybee queen, lacewing, zinnia; supplies and weather days against days.csv.
- unitplan.py check: PASS on s03.md.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:145: day 58 response fitted into 35 minutes, with the last ten minutes for unit 4 readiness.
2. s03.md:167 and :121: the flamingo diet case is placed on day 50 and reused on days 79 and 80.
3. s03.md:18: the day 37 anchor compares the grown class plants and their dated seedling records, not "seedlings".
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.
Lead addendum: the Day list row 58 note was stale against days.csv (it still said "No readiness check today" after the day 58 readiness fix); the lead restored it word for word from days.csv. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:science-grade-3:3": {"docs/courses/science-grade-3/s03.md": "d714599b1e53628d"}} -->
