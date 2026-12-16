STATUS: PASS
Line: ss science-grade-6 (trusted final read)

I read docs/courses/science-grade-6/scope-and-sequence.md and the scope columns of data/plans/science-grade-6/days.csv (all 160 rows) in full. I judged them against the frame, the course's rows in frames.csv and course-list.csv, the 14 grade 6 rows of data/progressions/science.csv, DEFAULTS.md, the science lens and ngss-pes.txt. The scope agrees with the frame on unit count, order, names, day spans, sections, check and respond days, minutes and weeks. Every owned row is placed, taught and assessed, and `~` codes are never counted as complete. The arithmetic holds throughout. Safety controls match the frame and the progression rows. The read found one FIRM, a ladder gap. The living, formerly living and never-living distinction (MS-LS1-1, frame unit 6, progression row s6-cells-body-systems) is assessed on days 148, 155 and 159, but no earlier day teaches it. Day 147 compares only three sample classes. I fixed it in the scope's home, and the read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 147 goal; scope-and-sequence.md:125 | FIRM | ladder gap | Days 148, 155 and 159 assess sorting samples as living, formerly living or never living, but no earlier day teaches it. Day 147 compares unicellular, multicellular and nonliving samples only. | Day 147 goal now ends "...and nonliving samples and sort each as living formerly living or never living." Line 125 now reads "...and nonliving samples, sorting each as living, formerly living or never living, occurs on day 147" |
| days.csv `retrieves` on days 56, 94, 96, 103, 111, 116, 128, 136, 141, 144 | SOFT | data completeness | These retrievals appear in the day notes and the scope ledger, but the `retrieves` cell is blank. Days 2, 18, 52 and 84 fill it. | Fill each cell with the row ids its note names (for example day 94: s4-weathering-erosion;s4-earth-feature-maps) |
| days.csv days 111 to 113, 134, 147 | SOFT | data convention | Each of these days collects a scored or observed end-of-unit product once, but `assess` is blank. Comparable days (43, 48, 88) carry `observe`. | Mark them `observe` |
| days.csv day 14 | SOFT | precision | The goal says "bending at a transparent-material boundary" but does not name the row's contrast: oblique entry bends, perpendicular entry continues straight. | Name the oblique versus perpendicular contrast in the goal |
| scope-and-sequence.md:67 | SOFT | wording | "an energy argument from pouch and cart records": no pouch appears anywhere else in the scope or days.csv | Say "thermal and cart records" |
| scope-and-sequence.md:24, 77, 197, 216 | SOFT | stale history | The text carries drafting history that no longer matches the files: "former days 72 to 84 move to days 71 to 83", "the former folds 54 into 53", and "the frame's older shorthand", although the frame now places the same readiness checks. The s3-weather-data ledger cell also cites grade 5 climate comparison, which reads against its own readiness verdict. | Drop the history sentences, and keep the ledger cell to grades 3 and 4 |

Counts: 1 FIRM, 6 SOFT.

For the layer above:
- frame.py prints a note, not a failure: the frame's Seams section does not name the ess-* high school rows that grade 6 rows hand on to (ess-atmosphere-moisture, ess-cascadia-hazard, ess-groundwater, ess-ocean-circulation, ess-plate-motion-gps, ess-relative-dating, ess-rocks-minerals, ess-streams-floods, ess-topographic-maps, ess-weather-maps-forecast). This belongs to the frame's owner; it does not affect the scope.

For the layers below:
- Day 147 and day 148 plans and items: carry the new sorting of samples as living, formerly living or never living, using specimen history and signs of life processes (the frame's wording).
- Days 48 and 49 plans: the frame's design assessment tests the cup against an unmodified cup with the same water amount, starting temperature and interval. It also marks build-and-test evidence as still due when only records are available. The days should say both.
- Day 14 plan: teach the perpendicular-entry case beside the oblique one.

Checked:
- Days 1 to 160 with no gaps. Stretch and section values match the scope's section lists for all 35 sections, and the four C days are 90, 91, 159 and 160. Kinds and assess values are within sequence.py's sets. school_day is blank, as the scope says.
- Weeks: unit 1 is weeks 1 to 4 (day 17 falls in week 4). Unit 2 is weeks 4 to 11, unit 3 weeks 11 to 18, unit 4 weeks 19 to 23, unit 5 weeks 24 to 27 and unit 6 weeks 28 to 32. Day 90 falls in week 18, day 91 in week 19 and day 159 in week 32. These use the formula week = ceil(day/5).
- Minutes: base minutes are 18, 37, 42, 26, 21 and 25 days times 45, which gives 810, 1665, 1890, 1170, 945 and 1125, or 7605 in all. Local minutes are 850, 1700, 1900, 1200, 1000 and 1150, or 7800. Retained plus added minutes equal local minutes in every unit: 7015 + 785 = 7800, and 785 - 590 = 195. The margins per unit are 40, 35, 10, 30, 55 and 25, as the frame says. Unit 6's added 125 minutes = 10 + 50 + 15 + 10 + 20 + 20. The 200 course-check minutes make the year 8000. Ten folds of 50 minutes save 500, leaving 7500 minutes or 150 meetings, and all ten fold days have a blank assess cell.
- Splits within days: 74 is 8 + 30 + 12; 83 is 3 + 35 + 12; 87 + 88 is 50 + 25 = 75; 88 is 25 + 25. Days 51 and 115 are 30 + 10 + 10, and day 115 is also 15 + 15 + 10 + 10. Day 156 is 20 + 25 + 5, and days 17, 44, 75, 89, 135 and 148 each total 50. Check 1 is 10 + 15 + 10 + 15, check 2 is 5 x 10, and day 91 is 40 + 10. The 40-minute variants each total 40.
- Source map: 86 base lessons (8 + 18 + 22 + 14 + 10 + 14) plus 10 rows of our own, 96 rows in all. The lesson order holds in every unit. Days 54, 93, 117, 147, 89 and the four C days carry no base label.
- Owned PEs: all 14 are taught before they are assessed. Their first teaching days and assessment days are PS3-3 (18; 51), PS3-4 (18; 44, 51, 90), PS3-5 (34; 44, 51, 90), PS1-4 (52; 75, 89, 90), ESS2-4 (52; 75, 89), ESS2-5 (52; 89), ESS2-6 (84; 89), ESS2-1, ESS2-2, ESS2-3 and ESS1-4 (92; 115, with 159 for ESS2-3 and ESS1-4), ESS3-2 (116; 135, 159), PS4-3 (127; 135, 159) and LS1-1 (136; 148, 155, 159). ~MS-PS4-2 is assessed on days 17 and 90, as a ray contribution only. The ETS1 and LS1-2, -3 and -8 codes and day 37's PS1-4 carry `~` as starts. Every code exists in ngss-pes.txt.
- Readiness and retrieval match the frame and the progression handoffs. Readiness falls on day 1 (s4-senses-brain), day 51 (s3-weather-data), day 91 (rock layers, stability-change, tectonic maps) and day 115 (waves, message codes). The matching responses are days 13, 54, 93 and 117. Retrieval falls on days 2, 18, 52, 84, 94, 116, 128 and 136.
- Safety: the frame's per-unit controls appear in the scope prose and in the safety cells of days.csv. They cover flashlights with beams below eye level and no lasers; water at 40 °C or below dispensed by the teacher, splash goggles, and no glass in student designs; the dry ice protocol and never sealing it; supervised weather stations, staying indoors in storms and never viewing the sun; no acid, flame or molten material; a shallow tray with spills wiped; and prepared slides held by the edges, with no body fluids, cheek swabs or cultures.
- Facts: the Earth is 4.6 billion years old; the 2011 Japan earthquake and tsunami; the Galveston 1900 hurricane; earthquakes cannot be predicted in time and place; temperature is average particle kinetic energy; temperature does not decrease at every height.
- The scope has no em dashes, UK spellings, product names or bare "Curio".
- sequence.py check science-grade-6: 0 failures. frame.py check: science-grade-6 has 0 failures and one note (above).

Not checked: unit plans, section plans, days, items. Not checked either: the written-day columns of days.csv, which the lead's brief leaves to the day layer, and the scope's claim of zero shared eight-word runs with the base storylines (the sources are not in this checkout).

The read found 1 FIRM. Fixed in the scope and re-checked:
1. data/plans/science-grade-6/days.csv, day 147: the goal now adds sorting each sample as living, formerly living or never living. I edited it with Python's csv module, and only that row changed.
2. docs/courses/science-grade-6/scope-and-sequence.md:125: the unit 6 storyline sentence now names the same sorting on day 147.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:science-grade-6": {"data/plans/science-grade-6/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "f68391f672527fd5", "docs/courses/science-grade-6/scope-and-sequence.md": "796ff9a885e2f0d1"}} -->
