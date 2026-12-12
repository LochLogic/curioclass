STATUS: PASS
Line: unit english-language-development-grades-9-to-12 30

Read cold: docs/courses/english-language-development-grades-9-to-12/s30.md in full with its data facts (plan_facts.py), against the frame row for unit 30 and every frame line naming it (models carried, progression handoff, cross-subject rows 499 to 501, grade 12 mid-year check), the scope section for unit 30 and the grade 12 course-level checks, days.csv days 514 to 529 (and 536, 558 to 560, 565 for the seams the plan names), progression rows g12-sc-explain, g11-sc-explain and g11-si-inform, the ELD approach, lens, defaults and UNIT-PLAN fields. The plan agrees with the layers above: 16 days (understanding 4, fluency 2, application 7, check 2, respond 1), one section, retrieval only on 515, 518 and 521 as days.csv names them, end-of-unit assessment on 527 and 528 covering every interpretive and expressive part, respond on 529, frames withdrawn on the days the frame and days.csv set. The end test fits its minutes (527: 4 + 9 + 5 x 6 + 2 = 45; 528: 1 + 5 x 6 + 13 + 1 = 45; 10 triads for 30 students), the respond day fits (5 + 4 x 8 + 8 = 45), and the item keys are right. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s30.md:25 | SOFT | wording | The host-teacher note reads "then that system", which a host teacher will not follow. | "We used Environmental Science 3 water quality with everyone, then each student's own system: Earth and Space Science 3 Cascadia motion, or Physics 3 orbits for students without grade 12 science." |
| s30.md:51 | SOFT | error letter | I1's miss "Water goes places" is filed under A (the listener is assumed to see the diagram); it is a missing-roles error more than a missing-subject one. | Keep A but make the miss "It goes from there to the tap." or add a note that A covers unnamed parts. |
| s30.md:146-148, 152 | SOFT | exit variety | Exits 516, 517 and 521 are the same move ("X is driven by Y", change first) on three near-identical machine cases; 517's exit adds nothing to 516's. | Make 517's exit a weighing case with two candidate drivers, so it needs the driver chosen, not only placed. |
| s30.md:179 | SOFT | time | On 515 two read-alouds of the Toledo pages fit in five minutes only if the excerpt is about 300 words or fewer; the plan does not cap it (host pages unseen). | Add "excerpt of at most 300 words" to the 515 timing sentence. |
| s30.md:11 | SOFT | model text | The Language Dive sentences on 516 and 519 are Curio Class lines "alongside the host passage", where days.csv has the form "found in the host text"; reasonable while the host pages are unseen. | When the host pages are seen, swap in a host sentence carrying each form. |
| s30.md:47 (account) | SOFT | item | "No one sampled a tap" in the account points straight at I3's gap and prompt 4's limit; still a reading move, but an easy one. | Optionally move the sampling facts into a list of tests so the gap must be inferred. |

Counts: 0 FIRM, 6 SOFT.

For the layer above:
- data/progressions/eld.csv g12-sc-explain notes give levels 3 and 4 the frame "___ is driven by ___, which contributes to ___. This may ___.", off before the end-of-unit writing task, while the frame row for unit 30 and days.csv 514 say levels 3 and 4 write from the cause chain alone, with no sentence frame. The unit plan follows the frame (the progression sentence shown only as a completed example on 519). Suggested: the owner settles one; if the frame holds, the progression note reads "3 and 4 with the cause chain alone (owner year), the frame's sentence shown only in a completed model".
- days.csv day 515 note says "levels 3 and 4: the frames", against day 514's "no sentence frame" for the owner year. Suggested: "levels 3 and 4: the cause chain's boxes as a reading guide".

For the layers below: none (no section plan files for unit 30 exist; unitplan.py prints no u30 lines).

Checked:
- Header counts, day span, school days, weeks, section and kinds against days.csv.
- Day list matches days.csv (unitplan.py check PASS).
- Codes per day, SI Inform review on 518, retrieval rows and days (515 g11-sc-explain plus Physics host retrieval; 518 g11-si-inform; 521 g12-ss-explain).
- Supports withdrawn by plan: levels 1 and 2 cloze off from 526, bank kept through 528; levels 5 and 6 frame off after 518; word cards withdrawn after 519.
- End-of-unit items I1 to I3, T1 to T4, W1 to W4: one ask each, new account, look-fors, meets and miss per route and per level band; science keys (phosphorus driver, Cascadia locking and shortening, orbital curvature) right.
- Minutes on 515, 520, 523, 527, 528, 529; marking time stated (60 minutes outside class).
- Error register A to E with reason and repair; Spanish notes (se debe a, actual false friend, movimiento, sistema) right.
- Approach fields: host unit, both modes, forms and words, limits, carried and withdrawn, host-teacher note, change of audience (525), talk about language (526), family note in English and Spanish, sources with logic model line and no effect claimed, sensitive ground (no home water, no tasting, disclosure steps, language need vs disability).
- 2014 Toledo event (Lake Erie bloom, microcystin, agricultural phosphorus) as a fact: right.
- Codes exist in wida-2020-words.txt.

Late leans:
- g12-sc-explain leans on science:ess-plate-motion-gps (Earth and Space Science unit 3, week 8; unit first used week 7): (c), already done. U5 carries a "Just in time:" teach on 514 (station dots, a locked boundary, shortening crust) that needs no prior station reading. It stands.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s30.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:30": {"docs/courses/english-language-development-grades-9-to-12/s30.md": "e465c663b3fbfc78"}} -->
