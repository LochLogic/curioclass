STATUS: PASS
Line: unit earth-and-space-science 03

I did a cold read of docs/courses/earth-and-space-science/s03.md in full, using its plan_facts output, against: frame.md (the unit 3 row, sensitivity and safety lines, check rows and seams); scope-and-sequence.md (the unit 3 section and the course-level checks); days.csv days 33 to 51 plus 104, 110 and 158; DEFAULTS.md; UNIT-PLAN.md fields; APPROACH-SCIENCE.md (what science adds to the fields); and AGENTS.md "What a read fails on". As found, the plan agrees with the layers above on every count I checked: the day span and sections, the kinds (8/1/6/1/2), tools, supplies, safety, the readiness on day 33 with its reteach on day 35, the end product scored after revision on day 49, the sitting on day 50, check 2 on day 104 and check 3 on day 158. All the minute sums total 50. The worked keys are right. One attribution fault was found in the day 42 sources line: Ludwin story 15 was credited as Makah or Quileute, but its part 15b is a Hoh version. That is now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:246 | FIRM | attribution | "Makah and Quileute: ... Ludwin stories 10, 14 and 15." Ludwin and others (2005) list story 15b as "A Hoh version of the Thunderbird myth" (Reagan 1934). The Hoh are a separate nation, so taking story 15 whole under Makah and Quileute would credit a Hoh account to the wrong nation and break the rule to credit each nation by name. | "Ludwin stories 10, 14 and 15a (15b is Hoh)." The line already says "Quote with teller, nation and source." (done) |
| s03.md:208 (goal map, day 44) | SOFT | wording | The goal verb cell says "interpret", but the days.csv goal's verbs are "read ... to state". | Optional: "read and state". |
| s03.md (goal map, day 47) | SOFT | wording | The cell says "critique"; the days.csv verbs are "finish" and "peer-read". | Optional: "peer-read". |
| s03.md field 8 | SOFT | completeness | No link to the course's TOOL-ASKS.md (UNIT-PLAN.md field 8). | Optional: add the link when next edited (no room under the 1,600-word cap now). |
| s03.md:246 | SOFT | sensitivity | Ludwin's stories 14 and 15a come from collections that name both the Hoh and the Quileute, and the paper does not say which nation each comes from. | The selector credits each as the cited collection does; already implied by "Quote with teller, nation and source." |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none. A Hoh account used on day 42 is covered by the widened frame wording ("coastal First Nations' and tribes' ... among them"), so no frame change is needed.
For the layers below: the section 3.4 day 42 plan must credit any Ludwin 15b passage to the Hoh, and 14 and 15a as Reagan's collections name them. No uNN lines appeared in unitplan.py output.

Checked:
- Day list matches days.csv word for word (unitplan.py PASS), including the new day 42 row. Header kind counts are right.
- Readiness: given on day 33 (assess=readiness), with items on s6-hazard-forecast and chem-resources-hazards-climate-human. The day 35 reteach is 4+10+10+18+5+3=50. Retrieval prompts land on the days the frame and days.csv name (36, 37, 38, 39, 43, 46), and their keys are right (7 x 3 = 21 m; 35/7 = 5 mm a year; 1 - 0.63 = 0.37).
- End of unit. Day 49 is 4+6+20+16+2+2=50 with parts 13+7+8+8. Day 50 is 5+20+20+5=50 with parts 13+7 and 12+8. Day 45 is 20 and 30 as days.csv requires.
- Keys recomputed:
  - The intervals 300, 650, 400 and 649 (no year 0) give T = 499.75, 1 - exp(-0.10005) = 9.5% and a spread of 350.
  - The location record gives lags of 10, 6 and 8 s for 80, 48 and 64 km. The point (48, 64) fits all three stations, the arrival times are consistent with an origin at 20.0 s, and the radii are 5, 3 and 4 cm.
  - The least-squares slopes are 6 and 8 mm a year, for 10 mm a year at 53 degrees north of east. The coast moves 15 mm a year more to the east. The town station's 11 mm a year is right.
- Spot-checked against the sources: Ludwin, Dennis, Carver, McMillan, Losey, Clague, Jonientz-Trisler, Bowechop, Wray and James (2005), Seismological Research Letters 76(2), 140-148; story 7 is Chief Louis Nookmis, Pachena Bay, recorded 1964, and story 10 is Swan 1870, Cape Flattery. USGS PP 1707 printed page 12 gives Billy Balch's account to Swan, and page 18 gives the evening of January 26, 1700. Huu-ay-aht Uyaqhmis issue 11, June 2009, page 3 has the Anacla article.
- USGS facts checked: Rainier's "few hundred" quakes a year, its eruption about 7,300 years ago with ash and the Reflection Lakes lahar, and its layer C about 2,200 years ago with lahars. Baker's 45 events from 1980 to 2012, 34 of them glacier quakes. The Copalis trees died in the winter of 1699-1700.
- Sensitivity holds:
  - Copalis people and the Quinault and Chehalis credits on day 34.
  - Day 42 accounts are quoted and credited, never rewritten, never called myths, and undated accounts are not dated.
  - The Mount St. Helens toll of 57 is stated once.
  - Worry guidance covers days 34, 42, 44 and 46.
  - The 2011 Japan earthquake is not reused.
- Safety: the spring-toy demo matches the frame's days.csv words (5+10+30+5=50), and all other days are seated with no hazard.
- The APPROACH-SCIENCE fields are present: anchor, question board, three dimensions, class model and revision day 48, unseen end items, supplies, cost ($25), no-kit and simulation paths, and safety.
- unitplan.py check: PASS on s03.md.

Not checked: section plans, days, items. Also not checked: tree id CP-GF2 in USGS OFR 97-467 (the PDF text was not reachable), and Circular 1383-F page 27.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:246 (field 10, day 42 sources): "Ludwin stories 10, 14 and 15" became "Ludwin stories 10, 14 and 15a (15b is Hoh)". The first wording ran 1 word over the 1,600-word cap, so it was shortened; the re-run passes.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:earth-and-space-science:3": {"docs/courses/earth-and-space-science/s03.md": "06288bc34b3241ad"}} -->
