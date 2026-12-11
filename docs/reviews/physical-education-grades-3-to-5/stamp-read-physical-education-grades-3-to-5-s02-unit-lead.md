STATUS: PASS
Line: unit physical-education-grades-3-to-5 2

Lead read of Unit 2, "Throw, roll, catch" (days 12 to 22), with its facts from data, against the frame row and every frame line naming the unit, the scope section, course-level checks and shorter path, the 11 days.csv rows, the owned progression rows (g3-throw-roll-catch, g3-key-parts) one hop along assumes and hands_on, the six named indicators, and the PE APPROACH, lens, UNIT-PLAN and AGENTS rules. I first reviewed the two contributor reports (6 FIRM and 5 FIRM). Every FIRM they fixed in the plan still holds: the catch key, the day 12 words, the sock-only bounce route, the form-on-misses scoring, the conduct watch during practice, the short-period check and teaching schedules, and the header. The one FIRM they left open, the generated field 2 label that called ~SHAPE.S3.5.4 "begun here", is gone: the facts view now renders it as "carried here; owned and assessed in unit 1". As found, the plan has no FIRM. The day list matches days.csv word for word, the timings fit 30 children in 35 and 25 minutes, and the checker passes. The verdict as found is PASS, with SOFTs only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:64 | SOFT | Tight timing | Day 20 visit: 2 minutes for 25 overhand throws, less two group fetches (about 40 s), leaves about 80 s / 25 = 3.2 s per throw to watch the throw and record a hit plus any missing cue initials. It is possible but tight. | Add: "If marking falls behind, record the cue initials after each child's fifth throw and use the 30-second changeover." |
| s02.md:60 | SOFT | Item key | Item 6's Meets sample needs the left-hand transposition ("step with your right foot"). The key does not say whether "step with the opposite foot" also meets, and that answer names the part the goal asks for. | Add "or 'step with the opposite foot'" to the Meets sample. |
| s02.md:44 | SOFT | Setting | "Two large steps" (roughly 1.5 to 2 m) is very short for a grade 3 overhand throw at a set distance. | Use the middle spot the class practiced on day 19, adjusted for access. |
| s02.md:58 | SOFT | Sample answer | Item 5's look-for names the opposite-foot step, but the Meets sample describes only the flight of the bag. | "Steps with the left foot, swings the bag forward with the right hand and it lands in the hoop." |
| s02.md:19 | SOFT | Shorter path | On the 64-session path, days 15, 17 and 18 all fold into day 19's opener. The scope's rule names "the next practice day", so day 15's one-cue feedback could open day 16 and lighten day 19. | Fold day 15 into day 16's opener and days 17 and 18 into day 19's. |
| s02.md:12 | SOFT | APPROACH field 2 | Field 2 names the checks but does not state the grade 3 outcome for each standard in one line, as APPROACH field 2 asks. | Add one sentence per standard: the grade 3 outcome and the item that checks it. |
| s02.md:25 | SOFT | Where it sits | The later returns leave out unit 4's day 35 circuit, which retrieves g3-throw-roll-catch. | Add "Unit 4's day 35 fitness circuit retrieves throws." |
| s02.md:113 | SOFT | Wording | "Partners face the same end in offset positions" is unclear when one partner tosses to the other. | "Pairs line up so every toss travels the same direction, receivers offset from the next pair." |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none. Generator notes (scripts/unit_skeleton.py, not faults of the unit): the facts view prints the field 5 "Time" block twice ("3 rows" and "4 rows"). The ~SHAPE.S3.5.4 ownership label that the contributor reads flagged is now correct.
For the layers below: none.

Checked:
- All 11 day-list rows against days.csv, compared programmatically: no differences. Section 2.1, kinds (4/3/1/2/1), codes per day, assessed days 20 and 21, respond day 22, retrievals on days 12 and 16 (no readiness check placed).
- The frame "Ends" text against items 1 to 7 (three of five throws with cues, three of five catches at middle and high, roll, underhand, knowledge, conduct as S3.5.4 review); the scope's shorter path (drops 15, 17, 18; fold-in 17 into 19) and shorter-period rule; course checks on days 43, 44 and 63; handoffs on days 55, 91, 93, 113 and 147, which match days.csv.
- The skill arc: teacher-watched first tries on days 12 to 14, changing conditions on days 15 to 18, the two-person target game on day 18, and the cue card withdrawn on day 19 before the check.
- Each exit and item: one ask, a new case, look-fors, and Meets and Miss samples.
- Timing arithmetic: days 20 and 21 in 35 minutes (5+20+4+3+3 and 5+2+18+4+3+3) and 25 minutes (0.5+2+20+2+0.5); visits of 40+5x20+40=180 s; the group-six visit of 5x30+30=180 s; teaching days 35 and 25; respond 5+22+3+5.
- Safety: one direction, fetch on signal, no human targets, wet, heat and no-equipment routes, injury roles, private marks. The safety-read sources are named as still to check, and the cues not from the row are marked from memory. Indicator wording is in our own words. `unitplan.py check`: PASS.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none (the contributor reads' in-plan fixes were confirmed to stand; their open generator FIRM is now resolved in the facts view).
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:2": {"docs/courses/physical-education-grades-3-to-5/s02.md": "e95c4d04c1aae294"}} -->
