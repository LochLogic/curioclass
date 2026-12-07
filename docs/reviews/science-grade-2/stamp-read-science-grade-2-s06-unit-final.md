STATUS: PASS
Line: unit science-grade-2 06 (trusted final read)

Read docs/courses/science-grade-2/s06.md in full, cold. Checked it against the frame's unit 6 row, seams, models carried and course checks, the scope and sequence's unit 6 section, the days.csv rows for days 60 to 65 (and 75 and 76, which carry its record), progression row s2-seed-pollinator-model with its s1-parts-mimic and s3-life-cycles hops, and the 2-LS2-2 dimension rows. Span, the single section 6.1, kinds, code, assessed days 63/64, retrieval on days 60 and 61, and every 35-minute budget agree. The burr-and-flower anchor, the sock model with whole-centimeter travel, the smooth-seed limit test and the jay transfer with day 63 pollen retrieval are a sound modeling storyline. The facts hold: jays carry and cache acorns, and a nectar-feeding bat carries pollen on its head. As found, the read had two FIRMs. The generated day list did not match days.csv for the day 60 goal and the day 62 and 63 notes. The safety controls fell short of the frame: the hook sock carried unenclosed burrs, each group received an enclosed seed head (the frame says only the adult handles it), and handwashing was named only on day 60. Both are fixed. PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-2/s06.md:134,136,137 | FIRM | mechanical field vs days.csv | The day list row 60 goal read "Observe stored a picture of burrs caught on a sock..."; the day 62 note lacked "Children first try carrying paper pollen ... (first pollen teaching, unscored)"; the day 63 note read "teach/revise the class pollinator" in place of the data's "revise the class pollinator first tried on day 62, scoring only the familiar pollen arrow on the retrieval card" | Rows 60, 62 and 63 corrected by hand to the days.csv text (plan.py tables would touch other units) (done) |
| docs/courses/science-grade-2/s06.md:11,109,113 | FIRM | safety vs frame | The hook used "a fuzzy sock bearing stored burrs", not enclosed; day 60 gave each group "one enclosed seed head" though the frame says only the adult handles the enclosed specimen; handwashing appeared only on day 60 though the frame says everyone washes hands afterward | Line 11: an adult shows the burr sock enclosed in a clear sealed bag. Line 109: adults alone handle seed heads; children handle only stand-ins and card pieces; everyone washes hands after each session. Line 113: the group gets a hook-and-loop stand-in while the adult holds the enclosed seed head (done) |
| docs/courses/science-grade-2/s06.md:105 | SOFT | wording, unsupported | "the day record's chalk allowance is not used": days.csv has no chalk allowance (it says "no chalk, dust or blowing") | Delete the clause |
| docs/courses/science-grade-2/s06.md:49,65 | SOFT | evidence | days.csv marks 63/64 as observed (assess observe), but the plan makes live observations unscored corroboration and scores only the revised artifacts | Name which look-fors (trial, revision) the observation confirms in the score |
| docs/courses/science-grade-2/s06.md:96 | SOFT | teacher time | 60 minutes of scoring on day 65 before class is heavy for a teacher with no prep time | Move scoring to after day 64 alongside feedback, or cut to the ten-component checklist at about one minute a child |
| docs/courses/science-grade-2/s06.md:140-190 | SOFT | layer | Fields U3 to U11 (section-plan content: exits, days, talk) sit inside the unit plan and duplicate the section layer | Leave to section 6.1 or mark as notes for it |
| docs/courses/science-grade-2/s06.md:147 | SOFT | exit case | The day 60 exit's "seed head stays inside a closed cage" is an odd, hard-to-picture case | Use an animal passing a seed head without touching it, as plainly drawn |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the teaching-day exits differ from the days.csv exit column. Day 60: the plan uses a caged seed head and an insect; days.csv uses a fly with powder. Day 61: the plan has a felt patch slip at 4 centimeters; days.csv has a smooth mitten, a paper bird and a ruler read. Day 65: the plan has a seed and nectar model; days.csv has a moth patch. Section 6.1 and items should settle on one.

Checked:
- Days 60 to 65, school days 113 to 123, weeks 23 to 25; one section 6.1; kinds 1/2/2/1; code 2-LS2-2; assessed 63/64 observe; respond 65; unit 7 has no readiness check
- Generated day list matches days.csv after the fix (script compare)
- Budgets: 60 (5+4+8+13+3+2), 61 (3+4+8+9+4+3+4), 62 (6+5+10+7+3+4), 63 (10+10+12+3), 64 (20+12+3), 65 (5+12+9+4+3+2), each 35
- Both animal jobs are taught (seed days 61/62, pollen day 62) before the 63/64 assessment; pollen first teaching unscored; jay seed job modeled by every child; 9 of 10 points on a new case
- Model represents the animal, plant parts, material and route; limits stated; pollen kept distinct from seed; food-seeking, not helping
- Facts: burr hooks on fibers; jays carry acorns in the beak and cache them; a nectar bat carries pollen on its head; sources named
- $6 allocation matches the scope; no live bees, no chalk or dust, impact eye protection
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s06.md lines 134, 136 and 137: day list rows 60, 62 and 63 corrected to the days.csv goal and notes.
2. s06.md lines 11, 109 and 113: burr sock enclosed and shown by the adult; adults alone handle seed heads; children handle only stand-ins and card pieces; handwashing after each session.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-2:6": {"docs/courses/science-grade-2/s06.md": "3092c4ff9b2e7f63"}} -->
