STATUS: PASS
Line: section science-grade-4 6.1

Read cold: the section plan docs/courses/science-grade-4/u06-1.md in full, all eight pieces in courses/science-grade-4/u06-1/ (cat-sequence.md and .svg, family, light-record, mirror-segments, opener, readiness, readiness-key, record), and the five days where the plan and pieces meet them, against s06.md, the days, items, wrongs, handbacks, errors and materials rows of days 94 to 98, the section's CSV rows, DEFAULTS, ENGINES and UNIT-PLAN. The plan agrees with the unit plan and data on days, kinds, goals, exits, items, hand-backs, minutes and safety. Visit arithmetic checks (day 95: 5 children x 2 x 10 s + 20 s = 120 s, six visits = 12 min; day 96: 5 x 15 s + 45 s = 120 s, six visits = 12 min). One FIRM in a piece (a giveaway) and one FIRM-level unclear warm-up prompt in the plan were found and fixed; the rest is SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-4/u06-1/mirror-segments.md:16-18 | FIRM | key | The printed "Given segment" column ("Flashlight to mirror", "Mirror toward a blank wall", "Lit toy toward mirror") states each arrow's direction in words, so the blank "Arrow direction" column beside it is a giveaway (P96, error A cannot show). | Reworded to direction-free pairs: "Flashlight and mirror", "Mirror and blank wall", "Lit toy and mirror". Done. |
| docs/courses/science-grade-4/u06-1.md:91 | FIRM | engine | Day 95 Warm-up (I1): "marks the lamp setting for illumination" names no question; a child cannot tell what to mark. | Now: "Each child marks on the condition sheet which lamp setting, on or off, lets them see a dull toy with a clear view." Done (day 95 matches). |
| docs/courses/science-grade-4/u06-1.md:130 | SOFT | one-adult | "Check each child's classification one at a time by row" can be read as hearing 30 children three times in 5 minutes. | Now "Check every child's classification, one row at a time." Done. |
| docs/courses/science-grade-4/u06-1.md:116 | SOFT | other | Day 96 has no Tool line (rule 8: a day with no tool says None); the light-path box is spec only. | Added "Tool: None; the light-path box is spec only." Done. |
| u06-1.md Days 95 and 96 (viewing and visit parts) | SOFT | one-adult | In six 2-minute turns only 5 children look at a time; the other 25 have no named work for up to 10 minutes. The engine allows views in turns, so not FIRM. | Name a job for waiting children (for example, write a predicted visible/unseen for their own look). Not applied. |
| u06-1.md Day 95 "Together: box demonstration" | SOFT | timing | Three minutes hold: blocked-view demo, teaching illumination and reflection, drawing the wall arrow, scanning 30 pointers, joining movable cards. Tight but possible. | Optionally trim movable-card join to day 96. Not applied. |
| u06-1.md Day 96 "Together: first segments" | SOFT | timing | One minute holds staging six turns plus a 30-card M1 show and a retrace. Which card each visit shows is unstated. | Name card per visit (M1, M2, M3 twice). Not applied. |

Counts: 2 FIRM (both fixed), 5 SOFT (2 fixed).
Items whose printed task or key changed: none
Data fixes for the lead:
- days.csv row 98: supplies and safety are empty, but the day uses a wooden block and flashlight (materials.csv has them). Set supplies "wooden block; flashlight" and safety "flashlights: aim below eye level, away from eyes; no sun or lasers; room: keep walking space lit and clear".
- items.csv s06-P97 `steps`: "no raccoon account" is a stale case. Change to "no two-source account".
- items.csv s06-X97-dark stem (printed on the child's page): "when no light reaches it" has no clear "it". Suggest: "Predict whether the eyes in this scene could see if no light reached them." (SOFT.)
For the layer above:
- s06.md field 8 table has no day 98 row though day 98 uses a shared flashlight and wooden block (materials.csv, days). Add: "98 | One shared flashlight and wooden block; adult aims below eye level, aisles lit, no sun, lasers or beams toward eyes; no splash hazard; eye protection unnecessary. | Adult stores the flashlight in Partners; no separate clean-up."
- s06.md field 10 says "Day 97 teaching: Curio Class original deer illustration." No deer piece exists; day 97 and materials.csv use the cat sequence, and the deer appears only in the 6.2 exit E102. Change to "Day 97 teaching: the original cat sequence (cat-sequence.svg)."
For the layers below: none beyond the days report (day 95 Warm-up reworded to match).
Checked / not checked:
- Checked: plan against unit plan, days.csv, items, wrongs, handbacks, errors, materials; every piece's content and child-page giveaways; cat-sequence.svg rendered (three panels, flash line to eye, head turn at rustle, matches alt text); family note English and Spanish match; units of time; US spelling, no em dashes, no company names.
- Not checked: keys of every item solved cold (only those that looked wrong; none did); grade 1 and grade 3 pages beyond confirming the quoted routines exist; sources.csv URLs.
The read found 2 FIRM. Fixed and re-checked:
1. mirror-segments.md given-segment labels made direction-free.
2. u06-1.md day 95 Warm-up now states the question; also day 97 "one row at a time" and day 96 Tool line.
Checks after fixes: clean (daycheck 0 FAIL; lesson.py check and dayshape clean for u06-1).

<!-- read-hashes {"section:science-grade-4:6.1": {"courses/science-grade-4/u06-1/cat-sequence.md": "fc83b724ff32964b", "courses/science-grade-4/u06-1/family.md": "f6ed4e77e47eab71", "courses/science-grade-4/u06-1/light-record.md": "f080e46378486b64", "courses/science-grade-4/u06-1/mirror-segments.md": "2be1807bd370ee98", "courses/science-grade-4/u06-1/opener.md": "79dc53886dcb2477", "courses/science-grade-4/u06-1/readiness-key.md": "041136697a4b9d65", "courses/science-grade-4/u06-1/readiness.md": "fa8207b2ad39e819", "courses/science-grade-4/u06-1/record.md": "1e9a76d2e40ea74f", "docs/courses/science-grade-4/u06-1.md": "29055185ef797ed1"}} -->
